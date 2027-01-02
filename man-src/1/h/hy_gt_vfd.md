---
title: "hy_gt_vfd(1)"
name: "hy_gt_vfd"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hy_gt_vfd/"
description: "hy_gt_vfd – HAL non-realtime component for Huanyang GT-series VFDs"
---

<p>hy_gt_vfd – HAL non-realtime component for Huanyang GT-series VFDs</p> <h2>SYNOPSIS</h2>
<pre><code>hy_gt_vfd [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The hy_gt_vfd component interfaces a Huanyang GT-series VFD to the LinuxCNC HAL. The VFD is connected via RS-485 serial to the LinuxCNC computer.</p> <h2>HARDWARE SETUP</h2>
<p>At least some Huanyang GT VFDs must be physically modified to enable Modbus communication.</p>
<p>The circuit board location marked &quot;SW1&quot; is identified in the manual as &quot;Switch of terminal resistor for RS485 communication&quot;. On the only VFD I have experience with, the circuit board contained no switch at that location, instead holding a pair of crossed jumper wires (top-left pad connected to bottom-right pad, top-right to bottom-left). In this configuration, no Modbus communication is possible. We had to desolder the two crossed jumper wires and re-solder them parallel to each other (top-left to bottom-left, top-right to bottom-right).</p> <h2>FIRMWARE SETUP</h2>
<p>The Huanyang GT VFD must be configure via the faceplate to talk Modbus with LinuxCNC. Consult the Operation section of the Huanyang GT-series Inverter Manual for details. Set the following parameters:</p>
<p>P0.01 = 2</p>
<p>Set Run Command Source to Modbus serial port.</p>
<p>P0.03</p>
<p>Set Maximum Frequency to the maximum frequency you want the VFD to output, in Hz.</p>
<p>P0.04</p>
<p>Set Upper Frequency Limit to the maximum frequency you want the VFD to output, in Hz. This should be the same as the value in P0.03.</p>
<p>P0.05</p>
<p>Set Lower Frequency Limit to the minimum frequency you want the VFD to output, in Hz.</p>
<p>P0.07 = 7</p>
<p>Set Frequency A Command Source to Modbus serial port.</p>
<p>P2.01 = ???</p>
<p>Set Motor Rated Power to the motor’s power rating in kW.</p>
<p>P2.02 = ???</p>
<p>Set Motor Rated Frequency to the motor’s max frequency in Hz.</p>
<p>P2.03 = ???</p>
<p>Set Motor Rated Speed to the motor’s speed in RPM at its rated maximum frequency.</p>
<p>P2.04 = ???</p>
<p>Set Motor Rated Voltage to the motor’s maximum voltage, in Volts.</p>
<p>P2.05 = ???</p>
<p>Set Motor Rated Current to the motor’s maximum current, in Amps.</p>
<p>PC.00 = 1</p>
<p>Set Local Address to 1. This matches the default in the hy_gt_vfd driver, change this if your setup has special needs.</p>
<p>PC.01 = 5</p>
<p>Set baud rate selection to 5 (38400 bps). This matches the default in the hy_gt_vfd driver, change this if your setup has special needs.</p> <pre>0 = 1200
1 = 2400
2 = 4800
3 = 9600
4 = 19200
5 = 38400</pre> <p>PC.02 = 0</p>
<p>Set Data Format (8n1 RTU). This matches the default in the hy_gt_vfd driver, change this if your setup has special needs.</p>
<p>PC.03 = 1</p>
<p>Set Communication Delay Time to 1 ms. This is expected by the hy_gt_vfd driver.</p> <h2>OPTIONS</h2>
<p><b>-b</b>, <b>--bits</b> <i>N</i></p>
<p>(default 8) For Modbus communication. Set number of data bits to <i>N</i>. <i>N</i> must be between 5 and 8 inclusive.</p>
<p><b>-p</b>, <b>--parity</b> [Even,Odd,None]</p>
 <pre>(default None) For Modbus communication.
Set serial parity to Even, Odd, or None.</pre> <p><b>-r</b>, <b>--rate</b> <i>N</i></p>
<p>(default 38400) For Modbus communication. Set baud rate to <i>N</i>. It is an error if the rate is not one of the following: 1200, 2400, 4800, 9600, 19200, 38400</p>
<p><b>-s</b>, <b>--stopbits</b> [1,2]</p>
<p>(default 1) For Modbus communication. Set serial stop bits to 1 or 2.</p>
<p><b>-t</b>, <b>--target</b> <i>N</i></p>
<p>(default 1) For Modbus communication. Set Modbus target (slave) number. This must match the device number you set on the Huanyang GT VFD.</p>
<p><b>-d</b>, <b>--device</b> <i>PATH</i></p>
<p>(default /dev/ttyS0) For Modbus communication. Set the name of the serial device node to use.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Turn on verbose mode.</p>
<p><b>-S</b>, <b>--motor-max-speed</b> <i>RPM</i></p>
<p>The motor’s max speed in RPM. This must match the motor speed value configured in VFD register P2.03.</p>
<p><b>-F</b>, <b>--max-frequency</b> <i>HZ</i></p>
<p>This is the maximum output frequency of the VFD in Hz. It should correspond to the motor’s rated max frequency, and to the maximum and upper limit output frequency configured in VFD register P0.03 and P0.04.</p>
<p><b>-f</b>, <b>--min-frequency</b> <i>HZ</i></p>
<p>This is the minimum output frequency of the VFD in Hz. It should correspond to the minimum output frequency configured in VFD register P0.05.</p> <h2>PINS</h2>
<p><b>hy_gt_vfd.period</b> (float, in)</p>
<p>The period for the driver’s update cycle, in seconds. This is how frequently the driver will wake up, check its HAL pins, and communicate with the VFD. Must be between 0.001 and 2.000 seconds. Default: 0.1 seconds.</p>
<p><b>hy_gt_vfd.speed-cmd</b> (float, in)</p>
<p>The requested motor speed, in RPM.</p>
<p><b>hy_gt_vfd.speed-fb</b> (float, out)</p>
<p>The motor’s current speed, in RPM, reported by the VFD.</p>
<p><b>hy_gt_vfd.at-speed</b> (bit, out)</p>
<p>True when the drive is on and at the commanded speed (within 2%), False otherwise.</p>
<p><b>hy_gt_vfd.freq-cmd</b> (float, out)</p>
<p>The requested output frequency, in Hz. This is set from the .speed-cmd value, and is just shown for debugging purposes.</p>
<p><b>hy_gt_vfd.freq-fb</b> (float, out)</p>
<p>The current output frequency of the VFD, in Hz. This is reported from the VFD to the driver.</p>
<p><b>hy_gt_vfd.spindle-on</b> (bit, in)</p>
<p>Set this pin True to command the spindle on, at the speed requested on the .speed-cmd pin. Set this pin False to command the spindle off.</p>
<p><b>hy_gt_vfd.output-voltage</b> (float, out)</p>
<p>The voltage that the VFD is current providing to the motor, in Volts.</p>
<p><b>hy_gt_vfd.output-current</b> (float, out)</p>
<p>The current that the motor is currently drawing from the VFD, in Ampères.</p>
<p><b>hy_gt_vfd.output-power</b> (float, out)</p>
<p>The power that the motor is currently drawing from the VFD, in Watts.</p>
<p><b>hy_gt_vfd.dc-bus-volts</b> (float, out)</p>
<p>The current voltage of the VFD’s internal DC power supply, in Volts.</p>
<p><b>hy_gt_vfd.modbus-errors</b> (u32, out)</p>
<p>A count of the number of modbus communication errors between the driver and the VFD. The driver is resilient against communication errors, but a large or growing number here indicates a problem that should be investigated.</p>
<p><b>hy_gt_vfd.input-terminal</b> (float, out)</p>
<p>The VFD’s input terminal register.</p>
<p><b>hy_gt_vfd.output-terminal</b> (float, out)</p>
<p>The VFD’s output terminal register.</p>
<p><b>hy_gt_vfd.AI1</b> (float, out)</p>
<p>The VFD’s AI1 register.</p>
<p><b>hy_gt_vfd.AI2</b> (float, out)</p>
<p>The VFD’s AI2 register.</p>
<p><b>hy_gt_vfd.HDI-frequency</b> (float, out)</p>
<p>The VFD’s HDI-frequency register.</p>
<p><b>hy_gt_vfd.external-counter</b> (float, out)</p>
<p>The VFD’s external counter register.</p>
<p><b>hy_gt_vfd.fault-info</b> (float, out)</p>
<p>The VFD’s fault info register.</p> <h2>ISSUES</h2>
<p>The VFD produces the output frequency that it sends to the motor by adding a manually specified offset to the frequency command it gets over modbus.</p>
<p>The manual offset is controlled by pressing the Up/Down arrows on the faceplate while the VFD is turning the motor.</p>
<p>If you command a speed on the .speed-cmd pin and get a different speed reported on the .speed-fb pin, first verify that the VFD registers listed in the FIRMWARE SETUP section above and the driver’s command-line arguments all agree with the info on the motor’s name plate. If you still aren’t getting the speed you expect, zero the VFD’s frequency offset by starting the motor running, then pressing the Up/Down buttons to zero the offset.</p> <h2>AUTHOR</h2>
<p>Sebastian Kuzminsky</p> <h2>LICENSE</h2>
<p>GPL-2.0+</p>
