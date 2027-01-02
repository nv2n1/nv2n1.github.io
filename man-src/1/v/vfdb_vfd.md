---
title: "vfdb_vfd(1)"
name: "vfdb_vfd"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfdb_vfd/"
description: "vfdb_vfd – HAL non-realtime component for Delta VFD-B Variable Frequency Drives"
---

<p><b>vfdb_vfd</b> - HAL non-realtime component for Delta VFD-B Variable Frequency Drives</p>
 <h2>SYNOPSIS</h2>
<pre><code>vfdb_vfd [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page explains the <b>vfdb_vfd</b> component. This component reads and writes to the VFD-B device via a Modbus connection.</p>
<p><b>vfdb_vfd</b> is for use with LinuxCNC.</p>
 <h2>QUICK START</h2>
<p>The VFD-B ships in a configuration that can not talk to this driver. The VFD-B must be reconfigured via the face plate by the integrator before it will work. This section gives a brief description of what changes need to be made, consult your Delta VFD-B manual for more details.</p> <dl> 
<dt>Switch the VFD-B to Modbus RTU frame format:</dt> 
<dd>Switch parameter 09-04 from the factory default of 0 (Ascii framing) to 3, 4, or 5 (RTU framing). The setting you choose will determine several serial parameters in addition to the Modbus framing protocol.</dd> 
<dt>Set the frequency control source to be Modbus, not the keypad:</dt> 
<dd>Switch parameter 02-00 from factory default of 00 (keypad control) to 5 (control from RS-485).</dd> 
<dt>Set the run/stop control source to be Modbus, not the keypad:</dt> 
<dd>Switch parameter 02-01 from the factory default of 0 (control from keypad) to 3 (control from Modbus, with Stop enabled on the keypad).</dd>
</dl>  <h2>OPTIONS</h2>
<dl> 
<dt>-n --name &lt;halname&gt;</dt> 
<dd>set the HAL component name</dd> 
<dt>-d --debug</dt> 
<dd>Turn on debugging messages. Also toggled by sending a USR1 signal to the vfdb_vfd process.</dd> 
<dt>-m --modbus-debug</dt> 
<dd>Turn on Modbus debugging messages. This will cause all Modbus messages to be printed in hex on the terminal. Also toggled by sending a USR2 signal to the vfdb_vfd process.</dd> 
<dt>-I --ini &lt;INI file&gt;</dt> 
<dd>take configuration from this <i>INI file</i>. Defaults to environment variable INI_FILE_NAME. Most vfdb_vfd configuration comes from the INI file, not from command-line arguments.</dd> 
<dt>-S --section &lt;section name&gt;</dt> 
<dd>take configuration from this section in the INI file. Defaults to 'VFD-B'.</dd> 
<dt>-r --report-device</dt> 
<dd>report device propertiers on console at startup  </dd>
</dl> <h2>INI CONFIG VARIABLES</h2>
<dl> 
<dt>DEBUG</dt> 
<dd>Set to a non-zero value to enable general debug output from the VFD-B driver. Optional.</dd> 
<dt>MODBUS_DEBUG</dt> 
<dd>Set to a non-zero value to enable modbus debug output from the VFD-B driver. Optional.</dd> 
<dt>DEVICE</dt> 
<dd>Serial port device file to use for Modbus communication with the VFD-B. Defaults to '/dev/ttyS0'.</dd> 
<dt>BAUD</dt> 
<dd>Modbus baud rate. Defaults to 19200.</dd> 
<dt>BITS</dt> 
<dd>Modbus data bits. Defaults to 8.</dd> 
<dt>PARITY</dt> 
<dd>Modbus parity. Defaults to Even. Accepts 'Even', 'Odd', or 'None'.</dd> 
<dt>STOPBITS</dt> 
<dd>Modbus stop bits. Defaults to 1.</dd> 
<dt>TARGET</dt> 
<dd>Modbus target number of the VFD-B to speak to. Defaults to 1.</dd> 
<dt>POLLCYCLES</dt> 
<dd>Only read the less important variables from the VFD-B once in this many poll cycles. Defaults to 10.</dd> 
<dt>RECONNECT_DELAY</dt> 
<dd>If the connection to the VFD-B is broken, wait this many seconds before reconnecting. Defaults to 1.</dd> 
<dt>MOTOR_HZ, MOTOR_RPM</dt> 
<dd>The frequency of the motor (in Hz) and the corresponding speed of the motor (in RPM). This information is provided by the motor manufacturer, and is generally printed on the motor's name plate.  </dd>
</dl> <h2>PINS</h2>
<dl> 
<dt>&lt;name&gt;.at-speed (bit, out)</dt> 
<dd>True when drive is at commanded speed (see <i>speed-tolerance</i> below)</dd> 
<dt>&lt;name&gt;.enable (bit, in)</dt> 
<dd>Enable the VFD. If False, all operating parameters are still read but control is released and panel control is enabled (subject to VFD setup).</dd> 
<dt>&lt;name&gt;.frequency-command (float, out)</dt> 
<dd>Current target frequency in HZ as set through speed-command (which is in RPM), from the VFD.</dd> 
<dt>&lt;name&gt;.frequency-out (float, out)</dt> 
<dd>Current output frequency of the VFD.</dd> 
<dt>&lt;name&gt;.inverter-load-percentage (float, out)</dt> 
<dd>Current load report from VFD.</dd> 
<dt>&lt;name&gt;.is-e-stopped (bit, out)</dt> 
<dd>The VFD is in emergency stop status (blinking &quot;E&quot; on panel).</dd> 
<dt>&lt;name&gt;.is-stopped (bit, out)</dt> 
<dd>True when the VFD reports 0 Hz output.</dd> 
<dt>&lt;name&gt;.jog-mode (bit, in)</dt> 
<dd>1 for ON and 0 for OFF, enables the VFD-B 'jog mode'. Speed control is disabled. This might be useful for spindle orientation.</dd> 
<dt>&lt;name&gt;.max-rpm (float, out)</dt> 
<dd>Actual RPM limit based on maximum frequency the VFD may generate, and the motors nameplate values. For instance, if <i>nameplate-HZ</i> is 50, and <i>nameplate-RPM</i> is 1410, but the VFD may generate up to 80Hz, then <i>max-rpm</i> would read as 2256 (80*1410/50). The frequency limit is read from the VFD at startup. To increase the upper frequency limit, the UL and FH parameters must be changed on the panel. See the VFD-B manual for instructions how to set the maximum frequency.</dd> 
<dt>&lt;name&gt;.modbus-ok (bit, out)</dt> 
<dd>True when the Modbus session is successfully established and the last 10 transactions returned without error.</dd> 
<dt>&lt;name&gt;.motor-RPM (float, out)</dt> 
<dd>Estimated current RPM value, from the VFD.</dd> 
<dt>&lt;name&gt;.motor-RPS (float, out)</dt> 
<dd>Estimated current RPS value, from the VFD.</dd> 
<dt>&lt;name&gt;.output-voltage (float, out)</dt> 
<dd>From the VFD.</dd> 
<dt>&lt;name&gt;.output-current (float, out)</dt> 
<dd>From the VFD.</dd> 
<dt>&lt;name&gt;.speed-command (float, in)</dt> 
<dd>Speed sent to VFD in RPM. It is an error to send a speed faster than the Motor Max RPM as set in the VFD.</dd> 
<dt>&lt;name&gt;.spindle-on (bit, in)</dt> 
<dd>1 for ON and 0 for OFF sent to VFD, only on when running.</dd> 
<dt>&lt;name&gt;.max-speed (bit, in)</dt> 
<dd>Ignore the loop-time parameter and run Modbus at maximum speed, at the expense of higher CPU usage. Suggested use during spindle positioning.</dd> 
<dt>&lt;name&gt;.status (s32, out)</dt> 
<dd>Drive Status of the VFD (see the VFD manual). A bitmap.</dd> 
<dt>&lt;name&gt;.error-count (s32, out)</dt> 
<dd>Total number of transactions returning a Modbus error.</dd> 
<dt>&lt;name&gt;.error-code (s32, out)</dt> 
<dd>Most recent Error Code from VFD.</dd> 
<dt>&lt;name&gt;.frequency-limit (float, out)</dt> 
<dd>Upper limit read from VFD setup.</dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt>&lt;name&gt;.loop-time (float, RW)</dt> 
<dd>How often the Modbus is polled (default interval 0.1 seconds).</dd> 
<dt>&lt;name&gt;.nameplate-HZ (float, RW)</dt> 
<dd>Nameplate Hz of motor (default 50). Used to calculate target frequency (together with <i>nameplate-RPM</i> ) for a target RPM value as given by speed-command.</dd> 
<dt>&lt;name&gt;.nameplate-RPM (float, RW)</dt> 
<dd>Nameplate RPM of motor (default 1410)</dd> 
<dt>&lt;name&gt;.rpm-limit (float, RW)</dt> 
<dd>Do-not-exceed soft limit for motor RPM (defaults to <i>nameplate-RPM</i> ).</dd> 
<dt>&lt;name&gt;.tolerance (float, RW)</dt> 
<dd>Speed tolerance (default 0.01) for determining whether spindle is at speed (0.01 meaning: output frequency is within 1% of target frequency).  </dd>
</dl> <h2>USAGE</h2>
<p>The vfdb_vfd driver takes precedence over panel control while it is enabled (see <i>.enable</i> pin), effectively disabling the panel. Clearing the <i>.enable</i> pin re-enables the panel. Pins and parameters can still be set, but will not be written to the VFD untile the .enable pin is set. Operating parameters are still read while bus control is disabled.</p>
<p>Exiting the vfdb_vfd driver in a controlled way will release the VFD from the bus and restore panel control.</p>
<p>See the LinuxCNC Integrators Manual for more information. For a detailed register description of the Delta VFD-B, see the VFD manual.</p>

 <h2>AUTHOR</h2>
<p>Yishin Li; based on vfd11_vfd by Michael Haberler.</p> <h2>LICENSE</h2>
<p>GPL</p>
