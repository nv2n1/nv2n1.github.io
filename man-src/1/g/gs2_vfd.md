---
title: "gs2_vfd(1)"
name: "gs2_vfd"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gs2_vfd/"
description: "gs2_vfd – HAL non-realtime component for Automation Direct GS2 VFDs"
---

<p><b>gs2_vfd</b> - HAL non-realtime component for Automation Direct GS2 VFDs</p>
 <h2>SYNOPSIS</h2>
<pre><code>gs2_vfd [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page explains the <b>gs2_vfd</b> component. This component reads and writes to the GS2 via a modbus connection.</p>
<p><b>gs2_vfd</b> is for use with LinuxCNC</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-b, --bits &lt;n&gt;</dt> 
<dd>(default 8) Set number of data bits to &lt;n&gt;, where n must be from 5 to 8 inclusive</dd> 
<dt>-d, --device &lt;path&gt;</dt> 
<dd>(default /dev/ttyS0) Set the path to the file representing the serial device to use.</dd> 
<dt>-v, --verbose</dt> 
<dd>Turn on verbose mode.</dd> 
<dt>-g, --debug</dt> 
<dd>Turn on debug messages. Note that if there are serial errors, this may become annoying. Debug mode will cause all modbus messages to be printed in hex on the terminal.</dd> 
<dt>-n, --name &lt;string&gt;</dt> 
<dd>(default gs2_vfd) Set the name of the HAL module. The HAL comp name will be set to &lt;string&gt;, and all pin and parameter names will begin with &lt;string&gt;.</dd> 
<dt>-p, --parity [even,odd,none]</dt> 
<dd>(default odd) Set serial parity to even, odd, or none.</dd> 
<dt>-r, --rate &lt;n&gt;</dt> 
<dd>(default 38400) Set baud rate to &lt;n&gt;. It is an error if the rate is not one of the following: 110, 300, 600, 1200, 2400, 4800, 9600, 19200, 38400, 57600, 115200</dd> 
<dt>-s, --stopbits [1,2]</dt> 
<dd>(default 1) Set serial stop bits to 1 or 2</dd> 
<dt>-t, --target &lt;n&gt;</dt> 
<dd>(default 1) Set MODBUS target (slave) number. This must match the device number you set on the GS2.</dd> 
<dt>-A, --accel-seconds &lt;n&gt;</dt> 
<dd>(default 10.0) Seconds to accelerate the spindle from 0 to Max RPM.</dd> 
<dt>-D, --decel-seconds &lt;n&gt;</dt> 
<dd>(default 0.0) Seconds to decelerate the spindle from Max RPM to 0. If set to 0.0 the spindle will be allowed to coast to a stop without controlled deceleration.</dd> 
<dt>-R, --braking-resistor</dt> 
<dd>This argument should be used when a braking resistor is installed on the GS2 VFD (see Appendix A of the GS2 manual). It disables deceleration over-voltage stall prevention (see GS2 modbus Parameter 6.05), allowing the VFD to keep braking even in situations where the motor is regenerating high voltage. The regenerated voltage gets safely dumped into the braking resistor.</dd>
</dl> <h2>PINS</h2>
<dl> 
<dt>&lt;name&gt;.DC-bus-volts (float, out)</dt> 
<dd>from the VFD</dd> 
<dt>&lt;name&gt;.at-speed (bit, out)</dt> 
<dd>when drive is at commanded speed</dd> 
<dt>&lt;name&gt;.err-reset (bit, in)</dt> 
<dd>reset errors sent to VFD</dd> 
<dt>&lt;name&gt;.firmware-revision (s32, out)</dt> 
<dd>from the VFD</dd> 
<dt>&lt;name&gt;.frequency-command (float, out)</dt> 
<dd>from the VFD</dd> 
<dt>&lt;name&gt;.frequency-out (float, out)</dt> 
<dd>from the VFD</dd> 
<dt>&lt;name&gt;.is-stopped (bit, out)</dt> 
<dd>when the VFD reports 0 Hz output</dd> 
<dt>&lt;name&gt;.load-percentage (float, out)</dt> 
<dd>from the VFD</dd> 
<dt>&lt;name&gt;.motor-RPM (float, out)</dt> 
<dd>from the VFD</dd> 
<dt>&lt;name&gt;.output-current (float, out)</dt> 
<dd>from the VFD</dd> 
<dt>&lt;name&gt;.output-voltage (float, out)</dt> 
<dd>from the VFD</dd> 
<dt>&lt;name&gt;.power-factor (float, out)</dt> 
<dd>from the VFD</dd> 
<dt>&lt;name&gt;.scale-frequency (float, out)</dt> 
<dd>from the VFD</dd> 
<dt>&lt;name&gt;.speed-command (float, in)</dt> 
<dd>speed sent to VFD in RPM It is an error to send a speed faster than the Motor Max RPM as set in the VFD</dd> 
<dt>&lt;name&gt;.spindle-fwd (bit, in)</dt> 
<dd>1 for FWD and 0 for REV sent to VFD</dd> 
<dt>&lt;name&gt;.spindle-on (bit, in)</dt> 
<dd>1 for ON and 0 for OFF sent to VFD, only on when running</dd> 
<dt>&lt;name&gt;.spindle-rev (bit, in)</dt> 
<dd>1 for ON and 0 for OFF, only on when running</dd> 
<dt>&lt;name&gt;.status-1 (s32, out)</dt> 
<dd>Drive Status of the VFD (see the GS2 manual)</dd> 
<dt>&lt;name&gt;.status-2 (s32, out)</dt> 
<dd>Drive Status of the VFD (see the GS2 manual) Note that the value is a sum of all the bits that are on. So a 163 which means the drive is in the run mode is the sum of 3 (run) + 32 (freq set by serial) + 128 (operation set by serial).  </dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt>&lt;name&gt;.error-count (s32, RW)</dt> 
 
<dt>&lt;name&gt;.loop-time (float, RW)</dt> 
<dd>how often the modbus is polled (default 0.1)</dd> 
<dt>&lt;name&gt;.nameplate-HZ (float, RW)</dt> 
<dd>Nameplate Hz of motor (default 60)</dd> 
<dt>&lt;name&gt;.nameplate-RPM (float, RW)</dt> 
<dd>Nameplate RPM of motor (default 1730)</dd> 
<dt>&lt;name&gt;.retval (s32, RW)</dt> 
<dd>the return value of an error in HAL</dd> 
<dt>&lt;name&gt;.tolerance (float, RW)</dt> 
<dd>speed tolerance (default 0.01)</dd> 
<dt>&lt;name&gt;.ack-delay (s32, RW)</dt> 
<dd>number of read/write cycles before checking at-speed (default 2)  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i>GS2 Driver</i> in the LinuxCNC documentation for a full description of the <b>GS2</b> syntax</p>
<p><i>GS2 Examples</i> in the LinuxCNC documentation for examples using the <b>GS2</b> component</p>
  <h2>AUTHOR</h2>
<p>John Thornton</p>
 <h2>LICENSE</h2>
<p>GPL</p>
