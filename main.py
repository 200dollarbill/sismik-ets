import serial as sr
import csv
import matplotlib.pyplot as plt

# port
espport = "/dev/ttyUSB0"
baud = 9600

#plot
fig= plt.figure()
ax = fig.add_subplot(111)
ax.set_ylim(0,100)
ax.set_title("plot")
currentdata = []

# var
def isnan(input):
    try:
        float(input)
        return True
    except:
        return False

serialread = sr.Serial(port=espport,baudrate=baud,bytesize=8)
print("port opened\n")
i = 0
l=0
while True:
    line = serialread.readline().decode('utf-8').strip()
    
    amp = line.split(',')

    # amp[0] = amplitude, amp[1] = index 

    print("data : ", amp)
    print("amplitude:",amp[0])

    if isnan(amp[0]):
        currentdata.append(int(amp[0]))
        currentdata  = currentdata[-50:]
        ax.clear() 
        ax.plot(currentdata) 
        ax.set_ylim(0, 4097)
        ax.set_title("plot (delay +- 7s)")
        plt.pause(0.01)
    
# plotting
