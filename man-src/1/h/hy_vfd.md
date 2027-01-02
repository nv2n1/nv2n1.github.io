---
title: "hy_vfd(1)"
name: "hy_vfd"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hy_vfd/"
description: "hy_vfd – HAL non-realtime component for Huanyang VFDs"
---

<p><b>hy_vfd</b> - HAL non-realtime component for Huanyang VFDs</p>
 <h2>SYNOPSIS</h2>
<pre><code>hy_vfd [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This component connects the Huanyang VFD to the LinuxCNC HAL via a serial (RS-485) connection.</p>
<p>The Huanyang VFD must be configured via the face plate user interface to accept serial communications:</p>
<dl> 
<dt>PD001 = 2</dt> 
<dd>Set register PD001 (source of run commands) to 2 (communication port).</dd> 
<dt>PD002 = 2</dt> 
<dd>Set register PD002 (source of operating frequency) to 2 (communication port).</dd> 
<dt>PD004</dt> 
<dd>Set register PD004 (Base Frequency) according to motor specs. This is the rated frequency of the motor from the motor's name plate, in Hz.</dd> 
<dt>PD005</dt> 
<dd>Set register PD005 (max frequency) according to motor specs. This is the maximum frequency of the motor's power supply, in Hz.</dd> 
<dt>PD011</dt> 
<dd>Set register PD011 (min frequency) according to motor specs. This is the minimum frequency of the motor's power supply, in Hz.</dd> 
<dt>PD141</dt> 
<dd>Set register PD141 (rated motor voltage) according to motor name plate. This is the motor's maximum voltage, in Volts.</dd> 
<dt>PD142</dt> 
<dd>Set register PD142 (rated motor current) according to motor name plate. This is the motor's maximum current, in Ampere.</dd> 
<dt>PD143</dt> 
<dd>Set register PD143 (Number of Motor Poles) according to motor name plate.</dd> 
<dt>PD144</dt> 
<dd>Set register PD144 (rated motor revolutions) according to motor name plate. This is the motor's speed in RPM at 50 Hz. Note: This is not the motor's max speed (unless the max motor frequency happens to be 50 Hz)!</dd> 
<dt>PD163 = 1</dt> 
<dd>Set register PD163 (communication address) to 1. This matches the default in the hy_vfd driver, change this if your setup has special needs.</dd> 
<dt>PD164 = 2</dt> 
<dd>Set register PD164 (baud rate) to 2 (19200 bps). This matches the default in the hy_vfd driver, change this if your setup has special needs.</dd> 
<dt>PD165 = 3</dt> 
<dd>Set register PD165 (communication data method) to 3 (8n1 RTU). This matches the default in the hy_vfd driver, change this if your setup has special needs. Note that the hy_vfd driver only supports RTU communication, not ASCII.</dd>
</dl>
<p>Consult the Huanyang instruction manual for details on using the face plate to program the VFDs registers, and alternative values for the above registers.</p>
<p>Access to devices such as /dev/ttyUSB0 is restricted to members of the &quot;dialout&quot; group. If you see error messages such as <br/> <b>open: Permission denied</b> <br/> <b>ERROR Can't open the device /dev/ttyUSB0 (errno 13)</b> <br/> Check your groups membership with the command <br/> <b>groups</b> <br/> Then add your user to the dialout group with <br/> <b>sudo addgroup your-username dialout</b> <br/> You will need to log out and back in again for this to take effect.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d, --device &lt;path&gt;</dt> 
<dd>(default /dev/ttyS0) Set the name of the serial device node to use.</dd> 
<dt>-g, --debug</dt> 
<dd>Turn on debug messages. Note that if there are serial errors, this may become annoying. Debug mode will cause all serial communication messages to be printed in hex on the terminal. <b></b></dd> 
<dt>-y, --regdump</dt> 
<dd>Print the current value of all registers as soon as the VFD is enabled.</dd> 
<dt>-n, --name &lt;string&gt;</dt> 
<dd>(default hy_vfd) Set the name of the HAL module. The HAL comp name will be set to &lt;string&gt;, and all pin and parameter names will begin with &lt;string&gt;.</dd> 
<dt>-b, --bits &lt;n&gt;</dt> 
<dd>(default 8) Set number of data bits to &lt;n&gt;, where n must be from 5 to 8 inclusive. This must match the setting in register PD165 of the Huanyang VFD.</dd> 
<dt>-p, --parity [even,odd,none]</dt> 
<dd>(default odd) Set serial parity to even, odd, or none. This must match the setting in register PD165 of the Huanyang VFD.</dd> 
<dt>-r, --rate &lt;n&gt;</dt> 
<dd>(default 38400) Set baud rate to &lt;n&gt;. It is an error if the rate is not one of the following: 110, 300, 600, 1200, 2400, 4800, 9600, 19200, 38400, 57600, 115200. This must match the setting in register PD164 of the Huanyang VFD.</dd> 
<dt>-s, --stopbits [1,2]</dt> 
<dd>(default 1) Set serial stop bits to 1 or 2. This must match the setting in register PD165 of the HuanyangVFD.</dd> 
<dt>-t, --target &lt;n&gt;</dt> 
<dd>(default 1) Set HYCOMM target (slave) number. This must match the device number you set on the Hyanyang VFD in register PD163.</dd> 
<dt>-F, --max-frequency &lt;n&gt;</dt> 
<dd>(default: read from VFD) If specified, program register PD005 of the VFD with the specified max frequency of &lt;n&gt; Hz (and use the same max frequency in the hy_vfd driver). If not specified, read the max frequency to use from register PD005 of the VFD.</dd> 
<dt>-f, --min-frequency &lt;n&gt;</dt> 
<dd>(default: read from VFD) If specified, program register PD011 of the VFD with the specified minimum frequency of &lt;n&gt; Hz (and use the same minimum frequency in the hy_vfd driver). If not specified, read the minimum frequency to use from register PD011 of the VFD.</dd> 
<dt>-V, --motor-voltage &lt;n&gt;</dt> 
<dd>(default: read from VFD) If specified, program register PD141 of the VFD with the specified max motor voltage of &lt;n&gt; Volts. If not specified, read the max motor voltage from register PD141 of the VFD.</dd> 
<dt>-I, --motor-current &lt;n&gt;</dt> 
<dd>(default: read from VFD) If specified, program register PD142 of the VFD with the specified max motor current of &lt;n&gt; Amps. If not specified, read the max motor current from register PD142 of the VFD.</dd> 
<dt>-S, --motor-speed &lt;n&gt;</dt> 
<dd>(default: compute from value read from VFD P144) This command-line argument is the motor's max speed. If specified, compute the motor's speed at 50 Hz from this argument and from the motor's max frequency (from the --max-frequency argument or from P011 if --max-frequency is not specified) and program register PD144 of the VFD. If not specified, read the motor's speed at 50 Hz from register P144 of the VFD, and use that and the max frequency to compute the motor's max speed.</dd> 
<dt>-P, --motor-poles &lt;n&gt;</dt> 
<dd>(default: read value from VFD P143) This command-line argument is the number of poles in the motor. If specified, this value is sent to the VFD's register PD143. If not specified, the value is read from PD143 and reported on the corresponding HAL pin.</dd> 
<dt>-x, --register PDnnn=mmm &lt;n&gt;</dt> 
<dd>Set a specific register to a new value. Can be used to set up to 10 registers. Parameters will &quot;stick&quot; (but only after hy_vfd.enable has been set true) so to set more than ten parameters it is possible to repeatedly load the driver with a set of registers to set then enable (setp hy_vfd.enable 1) and unload (unload hy_vfd) the driver at a halrun(1) prompt. For example: <br/> <b>loadusr -W hy_vfd -d /ttyUSB0 --register PD014=30 --register PD015=30 </b> <br/> Will set both ramp1 times to 3 seconds. The values should be scaled according to the manual data. The example above uses values with a resolution of 0.1 seconds, so the numbers are 10x larger than the required value.</dd>
</dl> <h2>PINS</h2>
<dl> 
<dt>&lt;name&gt;.enable</dt> 
<dd>(bit, in) Enable communication from the hy_vfd driver to the VFD.</dd> 
<dt>&lt;name&gt;.SetF</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.OutF</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.OutA</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.Rott</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.DCV</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.ACV</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.Cont</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.Tmp</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.spindle-forward</dt> 
<dd>(bit, in)</dd> 
<dt>&lt;name&gt;.spindle-reverse</dt> 
<dd>(bin, in)</dd> 
<dt>&lt;name&gt;.spindle-on</dt> 
<dd>(bin, in)</dd> 
<dt>&lt;name&gt;.CNTR</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.CNST</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.CNST-run</dt> 
<dd>(bit, out)</dd> 
<dt>&lt;name&gt;.CNST-jog</dt> 
<dd>(bit, out)</dd> 
<dt>&lt;name&gt;.CNST-command-rf</dt> 
<dd>(bit, out)</dd> 
<dt>&lt;name&gt;.CNST-running</dt> 
<dd>(bit, out)</dd> 
<dt>&lt;name&gt;.CNST-jogging</dt> 
<dd>(bit, out)</dd> 
<dt>&lt;name&gt;.CNST-running-rf</dt> 
<dd>(bit, out)</dd> 
<dt>&lt;name&gt;.CNST-bracking</dt> 
<dd>(bit, out)</dd> 
<dt>&lt;name&gt;.CNST-track-start</dt> 
<dd>(bit, out)</dd> 
<dt>&lt;name&gt;.speed-command</dt> 
<dd>(float, in)</dd> 
<dt>&lt;name&gt;.spindle-speed-fb</dt> 
<dd>(float, out) Current spindle speed as reported by Huanyang VFD.</dd> 
<dt>&lt;name&gt;.spindle-at-speed-tolerance</dt> 
<dd>(float, in) Spindle speed error tolerance. If the actual spindle speed is within .spindle-at-speed-tolerance of the commanded speed, then the .spindle-at-speed pin will go True. The default .spindle-at-speed-tolerance is 0.02, which means the actual speed must be within 2% of the commanded spindle speed.</dd> 
<dt>&lt;name&gt;.spindle-at-speed</dt> 
<dd>(bit, out) True when the current spindle speed is within .spindle-at-speed-tolerance of the commanded speed.</dd> 
<dt>&lt;name&gt;.frequency-command</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.max-freq</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.base-freq</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.freq-lower-limit</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.rated-motor-voltage</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.rated-motor-current</dt> 
<dd>(float, out)</dd> 
<dt>&lt;name&gt;.rated-motor-rev</dt> 
<dd>(float, out) <b></b></dd> 
<dt>&lt;name&gt;.motor-poles</dt> 
<dd>(u32, out)</dd> 
<dt>&lt;name&gt;.hycomm-ok</dt> 
<dd>(bit, out)  </dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt>&lt;name&gt;.error-count</dt> 
<dd>(s32, RW)</dd> 
<dt>&lt;name&gt;.retval</dt> 
<dd>(float, RW)  </dd>
</dl> <h2>AUTHOR</h2>
<p>Sebastian Kuzminsky</p>
 <h2>LICENSE</h2>
<p>GPL</p>
