---
title: "vfs11_vfd(1)"
name: "vfs11_vfd"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfs11_vfd/"
description: "vfs11_vfd – HAL non-realtime component for Toshiba-Schneider VF-S11 Variable Frequency Drives"
---

<p><b>vfs11_vfd</b> - HAL non-realtime component for Toshiba-Schneider VF-S11 Variable Frequency Drives</p>
 <h2>SYNOPSIS</h2>
<pre><code>vfs11_vfd [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page explains the <b>vfs11_vfd</b> component. This component reads and writes to the vfs11 via a Modbus connection.</p>
<p><b>vfs11_vfd</b> is for use with LinuxCNC.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-n --name &lt;halname&gt;</dt> 
<dd>set the HAL component name</dd> 
<dt>-d --debug</dt> 
<dd>Turn on debugging messages. Also toggled by sending a USR1 signal to the vfs11_vfd process.</dd> 
<dt>-m --modbus-debug</dt> 
<dd>Turn on Modbus debugging messages. This will cause all Modbus messages to be printed in hex on the terminal. Also toggled by sending a USR2 signal to the vfs11_vfd process.</dd> 
<dt>-I --ini &lt;INI file&gt;</dt> 
<dd>takes configuration from this INI file. Defaults to environment variable INI_FILE_NAME.</dd> 
<dt>-S --section &lt;section name&gt;</dt> 
<dd>take configuration from this section in the INI file. Defaults to 'VFS11'.</dd> 
<dt>-r --report-device</dt> 
<dd>report device propertiers on console at startup  </dd>
</dl> <h2>PINS</h2>
<dl> 
<dt>&lt;name&gt;.acceleration-pattern (bit, in)</dt> 
<dd>when true, set acceleration and deceleration times as defined in registers F500 and F501 respectively. Used in PID loops to choose shorter ramp times to avoid oscillation.</dd> 
<dt>&lt;name&gt;.alarm-code (s32, out)</dt> 
<dd>non-zero if drive is in alarmed state. Bitmap describing alarm information (see register FC91 description). Use <i>err-reset</i> (see below) to clear the alarm.</dd> 
<dt>&lt;name&gt;.at-speed (bit, out)</dt> 
<dd>when drive is at commanded speed (see <i>speed-tolerance</i> below)</dd> 
<dt>&lt;name&gt;.current-load-percentage (float, out)</dt> 
<dd>reported from the VFD</dd> 
<dt>&lt;name&gt;.dc-brake  (bit, in)</dt> 
<dd>engage the DC brake. Also turns off spindle-on.</dd> 
<dt>&lt;name&gt;.enable (bit, in)</dt> 
<dd>enable the VFD. If false, all operating parameters are still read but control is released and panel control is enabled (subject to VFD setup).</dd> 
<dt>&lt;name&gt;.err-reset (bit, in)</dt> 
<dd>reset errors (alarms a.k.a Trip and e-stop status). Resetting the VFD may cause a 2-second delay until it's rebooted and Modbus is up again.</dd> 
<dt>&lt;name&gt;.estop (bit, in)</dt> 
<dd>put the VFD into emergency-stopped status. No operation possible until cleared with <i>err-reset</i> or powercycling.</dd> 
<dt>&lt;name&gt;.frequency-command (float, out)</dt> 
<dd>current target frequency in Hz as set through speed-command (which is in RPM), from the VFD</dd> 
<dt>&lt;name&gt;.frequency-out (float, out)</dt> 
<dd>current output frequency of the VFD</dd> 
<dt>&lt;name&gt;.inverter-load-percentage (float, out)</dt> 
<dd>current load report from VFD</dd> 
<dt>&lt;name&gt;.is-e-stopped (bit, out)</dt> 
<dd>the VFD is in emergency stop status (blinking &quot;E&quot; on panel). Use <i>err-reset</i> to reboot the VFD and clear the e-stop status.</dd> 
<dt>&lt;name&gt;.is-stopped (bit, out)</dt> 
<dd>true when the VFD reports 0 Hz output</dd> 
<dt>&lt;name&gt;.jog-mode (bit, in)</dt> 
<dd>1 for ON and 0 for OFF, enables the VF-S11 'jog mode'. Speed control is disabled, and the output frequency is determined by register F262 (preset to 5 Hz). This might be useful for spindle orientation.</dd> 
<dt>&lt;name&gt;.max-rpm (float, R)</dt> 
<dd>actual RPM limit based on maximum frequency the VFD may generate, and the motors nameplate values. For instance, if <i>nameplate-HZ</i> is 50, and <i>nameplate-RPM_</i> is 1410, but the VFD may generate up to 80Hz, then <i>max-rpm</i> would read as 2256 (80*1410/50). The frequency limit is read from the VFD at startup. To increase the upper frequency limit, the UL and FH parameters must be changed on the panel. See the VF-S11 manual for instructions how to set the maximum frequency.</dd> 
<dt>&lt;name&gt;.modbus-ok (bit, out)</dt> 
<dd>true when the Modbus session is successfully established and the last 10 transactions returned without error.</dd> 
<dt>&lt;name&gt;.motor-RPM (float, out)</dt> 
<dd>estimated current RPM value, from the VFD</dd> 
<dt>&lt;name&gt;.output-current-percentage (float, out)</dt> 
<dd>from the VFD</dd> 
<dt>&lt;name&gt;.output-voltage-percentage (float, out)</dt> 
<dd>from the VFD</dd> 
<dt>&lt;name&gt;.output-voltage (float, out)</dt> 
<dd>from the VFD</dd> 
<dt>&lt;name&gt;.speed-command (float, in)</dt> 
<dd>speed sent to VFD in RPM. It is an error to send a speed faster than the Motor Max RPM as set in the VFD</dd> 
<dt>&lt;name&gt;.spindle-fwd (bit, in)</dt> 
<dd>1 for FWD and 0 for REV, sent to VFD</dd> 
<dt>&lt;name&gt;.spindle-on (bit, in)</dt> 
<dd>1 for ON and 0 for OFF sent to VFD, only on when running</dd> 
<dt>&lt;name&gt;.spindle-rev (bit, in)</dt> 
<dd>1 for ON and 0 for OFF, only on when running</dd> 
<dt>&lt;name&gt;.max-speed (bit, in)</dt> 
<dd>ignore the loop-time parameter and run Modbus at maximum speed, at the expense of higher CPU usage. Suggested use during spindle positioning.</dd> 
<dt>&lt;name&gt;.status (s32, out)</dt> 
<dd>Drive Status of the VFD (see the TOSVERT VF-S11 Communications Function Instruction Manual, register FD01). A bitmap.</dd> 
<dt>&lt;name&gt;.trip-code (s32, out)</dt> 
<dd>trip code if VF-S11 is in tripped state.</dd> 
<dt>&lt;name&gt;.error-count (s32, RW)</dt> 
<dd>total number of transactions returning a Modbus error</dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt>&lt;name&gt;.frequency-limit (float, RO)</dt> 
<dd>upper limit read from VFD setup.</dd> 
<dt>&lt;name&gt;.loop-time (float, RW)</dt> 
<dd>how often the Modbus is polled (default interval 0.1 seconds)</dd> 
<dt>&lt;name&gt;.nameplate-HZ (float, RW)</dt> 
<dd>Nameplate Hz of motor (default 50). Used to calculate target frequency (together with <i>nameplate-RPM</i> ) for a target RPM value as given by speed-command.</dd> 
<dt>&lt;name&gt;.nameplate-RPM (float, RW)</dt> 
<dd>Nameplate RPM of motor (default 1410)</dd> 
<dt>&lt;name&gt;.rpm-limit (float, RW)</dt> 
<dd>do-not-exceed soft limit for motor RPM (defaults to <i>nameplate-RPM</i> ).</dd> 
<dt>&lt;name&gt;.tolerance (float, RW)</dt> 
<dd>speed tolerance (default 0.01) for determining whether spindle is at speed (0.01 meaning: output frequency is within 1% of target frequency)   </dd>
</dl> <h2>USAGE</h2>
<p>The vfs11_vfd driver takes precedence over panel control while it is enabled (see <i>.enable</i> pin), effectively disabling the panel. Clearing the <i>.enable</i> pin re-enableds the panel. Pins and parameters can still be set, but will not be written to the VFD untile the .enable pin is set. Operating parameters are still read while bus control is disabled.</p>
<p>Exiting the vfs11_vfd driver in a controlled will release the VFD from the bus and restore panel control.</p>
<p>See the LinuxCNC Integrators Manual for more information. For a detailed register description of the Toshiba VFD's, see the &quot;TOSVERT VF-S11 Communications Function Instruction Manual&quot; (Toshiba document number E6581222) and the &quot;TOSVERT VF-S11 Instruction manual&quot; (Toshiba document number E6581158).</p>

 <h2>AUTHOR</h2>
<p>Michael Haberler; based on gs2_vfd by Steve Padnos and John Thornton.</p> <h2>LICENSE</h2>
<p>GPL</p>
