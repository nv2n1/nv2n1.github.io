---
title: "mitsub_vfd(1)"
name: "mitsub_vfd"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mitsub_vfd/"
description: "mitsub_vfd – HAL non-realtime component for Mitsubishi A500 F500 E500 A500 D700 E700 F700-series VFDs (others may work) This uses the COMPUTER LINK protocol _not_ MODBUS. The connection is made through the PU connector."
---

<p>mitsub_vfd – HAL non-realtime component for Mitsubishi A500 F500 E500 A500 D700 E700 F700-series VFDs (others may work) This uses the COMPUTER LINK protocol _not_ MODBUS. The connection is made through the PU connector.</p>
 <h2>SYNOPSIS</h2>
<p>loadrt mitsub_vfd [--baud 4800] [--port /dev/ttyUSB0] name1=number1[,name2=numer2...] name1 is user selectable (usually a description of the controlled device). number1 is the slave number that was set on the VFD. Must be two digits (Parameter 117). name=number can be repeated for multiple VFD's connected together. --baud is optional as it defaults to 9600, all networked vfds must be set to the same baudrate. --port is optional as it defaults to ttyS0.</p><h2>DESCRIPTION</h2>
<p>The mitsub_vfd component interfaces a Mitsubishi VFD to LinuxCNC. The VFD is connected via RS-485 serial to the computer's USB or serial port using a RS-232/RS-485 converter.</p>
 <h2>HARDWARE SETUP</h2>
<p>reference manual 'communication option reference manual' and A500 technical manual for 500 series. Fr-A700 F700 E700 D700 technical manual for the 700 series. <br/> The inverter must be set manually for communication (you may have to set PR 77 to 1 to unlock PR modification). <br/> You must power cycle the inverter for some of these, e.g. 79.</p>

<dl> 
<dt><b>VFD INTERNAL PARAMETERS: </b></dt> 
<dd> <p><b>PARAMETER 79</b> - 1 or 0</p> <p><b>PARAMETER 117</b> station number - 1 <br/> (can be optionally set 0 - 31) if component is also set</p> <p><b>PARAMETER 118</b> communication speed 96 <br/> (can be optionally set 48,96,192 if component is also set)</p> <p><b>PARAMETER 119</b> stop bit/data length - 1 <br/> (8 bits, two stop - don't change)</p> <p><b>PARAMETER 120</b> parity - 0 <br/> (no parity - don't change)</p> <p><b>PARAMETER 121</b> COM tries - 10 <br/> (if maximum 10 COM errors then inverter faults- can change.)</p> <p><b>PARAMETER 122</b> COM check time interval 9999 <br/> (never check - if communication is lost inverter will not know (can change))</p> <p><b>PARAMETER 123</b> wait time - 9999 <br/> No wait time is added to the serial data frame (don't change).</p> <p><b>PARAMETER 124</b> CR selection - 0 <br/> don't change</p> <p><b>PARAMETER 549</b> communication protocol - 0 <br/> computer link protocol - don't change - (not all VFDs have this)</p>  </dd>
</dl> <h2>This driver assumes certain other VFD settings:</h2>
<p>-That the motor frequency status is set to show Hertz. <br/> -That the status bit 3 is up to speed <br/> -That the status bit 7 is alarm</p>
<p>some models (eg E500) cannot monitor status. <br/> You must set set the monitor pin to false. <br/> In this case pins such as up-to-speed, amps, alarm and status bits are not useful.</p>
 <h2>PINS</h2>
<p><b>[VFD NAME].fwd</b> (bit, in):: <br/> forward/reverse pin <br/> <b>[VFD NAME].run</b> (bit, in):: <br/> run/stop pin <br/> <b>[VFD NAME].debug</b> (bit, in):: <br/> set debug mode pin <br/> This will print many messages to the terminal <br/> <b>[VFD NAME].monitor</b> (bit, in):: <br/> set monitor mode pin <br/> If false request-status command will not be sent to VFD. Status, amps, power, motor-feedback, and alarm would then not be useful. <br/> <b>[VFD NAME].estop</b> (bit, in):: <br/> set E-stop mode pin <br/> This will stop the VFD. Restarting requires the run pin to cycle.</p>
<p><b>[VFD NAME].fwd</b> (bit, out):: <br/> up-to-speed status pin <br/> Motor is at requested speed within VFD's settings tolerance. <br/> <b>[VFD NAME].alarm</b> (bit, out):: <br/> alarm status pin</p>
<p><b>[VFD NAME].motor-cmd</b> (float, in):: <br/> The requested motor speed, is Hertz</p>
<p><b>[VFD NAME].motor-fb</b> (float, out):: <br/> The motor feedback speed (from VFD) in Hertz (Hz) <br/> <b>[VFD NAME].motor-amps</b> (float, out):: <br/> The motor current, in amps <br/> <b>[VFD NAME].motor-power</b> (float, out):: <br/> The motor power</p>
<p><b>[VFD NAME].scale-cmd</b> (float, in):: <br/> Motor command's scale setting defaults to 1 <br/> <b>[VFD NAME].scale-cmd</b> (float, in):: <br/> Motor command's scale setting defaults to 1 <br/> <b>[VFD NAME].scale-cmd</b> (float, in):: <br/> Motor command's scale setting defaults to 1</p>
<p><b>[VFD NAME].stat-bit-0</b> (bit, out):: <br/> raw status bit <br/> <b>[VFD NAME].stat-bit-1</b> (bit, out):: <br/> raw status bit <br/> <b>[VFD NAME].stat-bit-2</b> (bit, out):: <br/> raw status bit <br/> <b>[VFD NAME].stat-bit-3</b> (bit, out):: <br/> raw status bit <br/> set the VFD so this is motor-at-speed status <br/> <b>[VFD NAME].stat-bit-4</b> (bit, out):: <br/> raw status bit <br/> <b>[VFD NAME].stat-bit-5</b> (bit, out):: <br/> raw status bit <br/> <b>[VFD NAME].stat-bit-6</b> (bit, out):: <br/> raw status bit <br/> <b>[VFD NAME].stat-bit-7</b> (bit, out):: <br/> raw status bit <br/> Set the VFD so this in the alarm bit</p>
 <h2>SAMPLE HAL</h2>
<p>loadusr -Wn coolant mitsub_vfd --port /dev/ttyUSB0 spindle=02 coolant=01 <br/> # **************** Spindle VFD setup slave 2 **************** <br/> net spindle-vel-cmd spindle.motor-cmd <br/> net spindle-cw spindle.fwd <br/> net spindle-on spindle.run <br/> net spindle-at-speed spindle.up-to-speed <br/> net estop-out spindle.estop <br/> # cmd scaled to RPM (belt/gearbox driven) <br/> setp spindle.scale-cmd .135 <br/> # feedback is in rpm (recipicale of command) <br/> setp spindle.scale-fb 7.411 <br/> # turn on monitoring so feedback works <br/> setp spindle.monitor 1 <br/> net spindle-speed-indicator spindle.motor-fb <br/> # *************** Coolant VFD setup slave 1 ***************** <br/> net coolant-flood coolant.run <br/> net coolant-is-on coolant.up-to-speed <br/> # cmd and feedback scaled to hertz <br/> setp coolant.scale-cmd 1 <br/> setp coolant.scale-fb 1 <br/> # command full speed <br/> setp coolant.motor-cmd 60 <br/> # allows us to see status <br/> setp coolant.monitor 1 <br/> net estop-out coolant.estop</p>
 <h2>ISSUES</h2>
<p>Some models, e.g. E500, cannot monitor status, so set the monitor pin to false. In this case, pins such as up-to-speed, amps, alarm and status bits are not useful.</p>
