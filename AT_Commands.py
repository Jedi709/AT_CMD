import serial
import time


#Inputing the serial port
port =input("Enter the serial port: ")
#Setting the baud rate
baudrate =int(input("Input the baud rate: "))




try:
    #Opening the serial port 
    modem =serial.Serial(port,baudrate,timeout= 3)
    time.sleep(1)
    while 1:
        #Inputing sending the command 
        usr_input = input("Input the command: ")
        cmd = f"{usr_input}\r\n"
        modem.write(cmd.encode('utf-8'))
        time.sleep(1)
        #Receiving modem response
        reply = modem.read_all().decode('utf-8')
        print("Modem response: " + reply)
    

    
except Exception as e:

    print(f"Error: {e}")

except KeyboardInterrupt:
    print("Program existing...")

finally: 
    #Closing the port
    if 'modem' in locals() and modem.is_open:
        modem.close()






