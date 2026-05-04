import cmath
import math
import matplotlib.pyplot as plt
import numpy as np

MAX_RADIUS = 2.56
R_STEP = 0.01
PHI_STEP = 0.01
QAM_SIZE = [4, 8, 16]
QAM_P_NORM = [math.sqrt(10), math.sqrt(42), math.sqrt(170)]
SNR_dB = 15
SNR = 10**(SNR_dB/10)
SIGMA = math.sqrt(1/(2*SNR))
VARIANCE = 2*SIGMA**2
T_s = 2*10**(-9)
Fs = 10**6

def float_to_q6_26_decimal(x):
    # Function will convert a float value to FIX32_26
    scale = 1 << 26
    return str(int(round(x * (scale << 26))))

def std_logic_str(l, power=1):
    num = float_to_q6_26_decimal(float(l.split(": ")[1])**power)
    return f"std_logic_vector(to_signed({num}, 32)), "

def create_vhdl_weights(qam_size):
    qam = f"QAM_{qam_size}"
    weights = []
    with open(f"{qam}_weights.txt") as f:
        for l in f:
            weights.append(std_logic_str(l))

    weights[-1] = f"{weights[-1][:-2]});"

    with open(f"{qam}_logic_vec.txt", "w+") as f:
        for i in weights:
            f.write(f"{i}\n")

def ejkv(sample, k: int, v):
    return sample*cmath.exp(-1j*k*v)

def get_QAM(n: int):
    #n arg must be 4, 8, 16  == QAM-16/64/256
    #Creates a real and imaginary list for powerlevels
    #and constructs the matrix for QAM-16/64/256
    levels_real = (1+0j)*np.arange(-(n-1), n, 2)
    levels_imag = (0+1j)*(np.arange((n-1), -n, -2))
    qam = levels_imag[:, None] + levels_real

    #normalises the points and flatten the matrix to a 1d list
    #return qam.flatten()
    return (qam/np.sqrt(np.mean(np.abs(qam)**2))).flatten()

def write_results(weights: list, n: int):
    #Writes the weights to a file with each radius for each
    # 0.1 increment in radius (hardcoded)
    with open(f"QAM_{n**2}_weights.txt", "w") as f:
        for (i,j) in zip(range(len(weights)), weights):
            f.write(f"{round(i*R_STEP+R_STEP, int(-math.log(R_STEP)))}: {j}\n")

def write_results_arr():
    arr = []
    with open("weights.txt") as f:
        for line in f:
            arr.append(line.split(": ")[1])
    arr_s = ','.join(arr)
    with open("w_arr.txt", "w") as f:
        f.write(f"[\n{arr_s}]\n")

def a4():
    # Weights will be the function input for each r
    # with granularity of R_STEP (radius step)
    for q in QAM_SIZE:
        weights = []
        qam = get_QAM(q)
        radius = np.arange(0.0, MAX_RADIUS, R_STEP)
        for r in radius:
            tot = 0+0j
            for phi in np.arange(0.0, 2.0*math.pi, PHI_STEP*math.pi):
                # x = r*e^(j*phi)
                x = cmath.rect(r, phi)
                # Sum the distance from each point and take the logarithm
                llf = math.log(sum(math.exp((-(abs(x-c_m))**2/(VARIANCE))) for c_m in qam))
                #print(sum(math.exp((-(abs(x-c_m))**2/(VARIANCE))) for c_m in qam)) 
                # Do it for each PHI_STEP (increase in angle for radius r)
                tot += llf * cmath.exp(-4j*phi)
        
            # Integrate over the phi steps and take the real part
            # Not sure why *-1 is required but it makes it work
            weights.append(-(tot*PHI_STEP).real)
        write_results(weights, q)
        plt.plot(radius[:len(weights)], weights)
        plt.show()


def main():
    a4()
    create_vhdl_weights(16)

if __name__ == "__main__":
    main()
