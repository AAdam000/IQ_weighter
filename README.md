This is intended to be used as a VHDL function generator
to get the value of a function named A_4 specified in the paper

"Blind Carrier Frequency Offset Estimation for QAM Signals Based on
Weighted 4th Power of Signal Samples" by Alexander B. Sergienko & Alexander V. Petrov

Currently calculates the values of qam sizes 16, 64, 256
and would reaquire further modification to allow non-perfect square numbers

The script can be modified to achieve desired function of the VHDL code
VHDL code that will be generated works as a lookup-table for a input radius
A_4(r) -> y

R_step is the stepsize of the inputs and MAX_RADIUS is the total ammount of radiuses that will be included
SNR can also be modified if desired

originally this was intended to be used as a function to place in "black box"
block in vitis model composer.
