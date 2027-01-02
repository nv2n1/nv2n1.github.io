---
title: "svd-ps_vfd(1)"
name: "svd-ps_vfd"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svd-ps_vfd/"
description: "svd-ps_vfd – HAL non-realtime component for SVD-P(S) VFDs"
---

<p>svd-ps_vfd – HAL non-realtime component for SVD-P(S) VFDs</p> <h2>SYNOPSIS</h2>
<pre><code>svd-ps_vfd [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The svd-ps_vfd component interfaces a Soyan Power SVD-P(S) VFD to the LinuxCNC HAL. The VFD is connected via RS-485 to the LinuxCNC computer.</p>
<p>The SVD-P(S) VFDs are also sold under the LAPOND brand.</p> <h2>HARDWARE SETUP</h2>
<p>The SVD-P(S) VFDs do not come with a Modbus daughterboard by default, it needs to be purchased separately.</p> <h2>FIRMWARE SETUP</h2>
<p>The sad-ps_vfd component uses standard Modbus protocol communication which requires that one parameter be changed from the default settings:</p>
<p>PD-05 = 1 (Standard Modbus protocol)</p>
<p>The following settings have been tested successfully and are the default per Soyans documentation:</p>
<p>PD-00 = 6005 (9600 baud)</p>
<p>PD-01 = 0 (8N2)</p>
<p>PD-02 = 1 (Slave address)</p>
<p>PD-03 = 2 (Response delay)</p>
<p>PD-04 = 0 (Communication timeout)</p>
<p>PD-06 = 0 (Current resolution)</p> <h2>OPTIONS</h2>
<p><b>-b</b>, <b>--bits</b> <i>N</i></p>
<p>(default 8) For Modbus communication. Set number of data bits to <i>N</i>. <i>N</i> must be between 5 and 8 inclusive.</p>
<p><b>-p</b>, <b>--parity</b> [Even,Odd,None]</p>
 <pre>(default None) For Modbus communication.  Set serial parity to Even,
Odd, or None.</pre> <p><b>-r</b>, <b>--rate</b> <i>N</i></p>
<p>(default 9600) For Modbus communication. Set baud rate to <i>N</i>. It is an error if the rate is not one of the following: 1200, 2400, 4800, 9600, 19200, 38400</p>
<p><b>-s</b>, <b>--stopbits</b> [1,2]</p>
<p>(default 2) For Modbus communication. Set serial stop bits to 1 or 2.</p>
<p><b>-t</b>, <b>--target</b> <i>N</i></p>
<p>(default 1) For Modbus communication. Set Modbus target (slave) number. This must match the device number you set on the Huanyang GT VFD.</p>
<p><b>-d</b>, <b>--device</b> <i>PATH</i></p>
<p>(default /dev/ttyS0) For Modbus communication. Set the name of the serial device node to use.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Turn on verbose mode.</p>
<p><b>-S</b>, <b>--motor-max-speed</b> <i>RPM</i></p>
<p>The motor’s max speed in RPM.</p>
<p><b>-F</b>, <b>--max-frequency</b> <i>HZ</i></p>
<p>This is the maximum output frequency of the VFD in Hz.</p>
<p><b>-f</b>, <b>--min-frequency</b> <i>HZ</i></p>
<p>This is the minimum output frequency of the VFD in Hz.</p> <h2>PINS</h2>
<p><b>svd-ps_vfd.period</b> (float, in)</p>
<p>The period for the driver’s update cycle, in seconds. This is how frequently the driver will wake up, check its HAL pins, and communicate with the VFD. Must be between 0.001 and 2.000 seconds. Default: 0.1 seconds.</p>
<p><b>svd-ps_vfd.speed-cmd</b> (float, in)</p>
<p>The requested motor speed, in RPM.</p>
<p><b>svd-ps_vfd.speed-fb</b> (float, out)</p>
<p>The motor’s current speed, in RPM, reported by the VFD.</p>
<p><b>svd-ps_vfd.at-speed</b> (bit, out)</p>
<p>True when the drive is on and at the commanded speed (within 2%), False otherwise.</p>
<p><b>svd-ps_vfd.freq-cmd</b> (float, out)</p>
<p>The requested output frequency, in Hz. This is set from the .speed-cmd value, and is just shown for debugging purposes.</p>
<p><b>svd-ps_vfd.freq-fb</b> (float, out)</p>
<p>The current output frequency of the VFD, in Hz. This is reported from the VFD to the driver.</p>
<p><b>svd-ps_vfd.spindle-on</b> (bit, in)</p>
<p>Set this pin True to command the spindle on, at the speed requested on the .speed-cmd pin. Set this pin False to command the spindle off.</p>
<p><b>svd-ps_vfd.output-voltage</b> (float, out)</p>
<p>The voltage that the VFD is current providing to the motor, in Volts.</p>
<p><b>svd-ps_vfd.output-current</b> (float, out)</p>
<p>The current that the motor is currently drawing from the VFD, in Amperes.</p>
<p><b>hsvd-ps_vfd.output-power</b> (float, out)</p>
<p>The power that the motor is currently drawing from the VFD, in Watts.</p>
<p><b>svd-ps_vfd.dc-bus-voltage</b> (float, out)</p>
<p>The current voltage of the VFD’s internal DC power supply, in Volts.</p>
<p><b>svd-ps_vfd.modbus-errors</b> (u32, out)</p>
<p>A count of the number of modbus communication errors between the driver and the VFD. The driver is resilient against communication errors, but a large or growing number here indicates a problem that should be investigated.</p>
<p><b>svd-ps_vfd.input-terminal</b> (float, out)</p>
<p>The VFD’s input terminal register.</p>
<p><b>svd-ps_vfd.AI1</b> (float, out)</p>
<p>The VFD’s AI1 register.</p>
<p><b>svd-ps_vfd.AI2</b> (float, out)</p>
<p>The VFD’s AI2 register.</p> <h2>AUTHOR</h2>
<p>Tinic Uro</p> <h2>LICENSE</h2>
<p>GPL-2.0+</p>
