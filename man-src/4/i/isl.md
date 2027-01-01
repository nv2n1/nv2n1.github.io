---
title: "isl(4)"
name: "isl"
section: "4"
letter: "i"
url: "/docs/linux/man/4-isl/"
description: "isl – Intersil(TM) I2C ISL29018 sensor driver"
---

<p><code>isl</code> – Intersil(TM) I2C ISL29018 sensor driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines into the kernel configuration file:</p><p>device isl device ig4 device iicbus</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>isl_load="YES"
ig4_load="YES"</code></pre><p>On many Chromebook models this driver can be automatically configured with the help of the chromebook_platform(4) driver. Alternatively, the</p><table> <tr> <td><code>isl</code></td> <td>driver can be manually configured in /boot/device.hints: <br/> <code>hint.isl.0.at=&quot;iicbus0&quot;</code> <br/> <code>hint.isl.0.addr=&quot;0x88&quot;</code> <br/> <code>hint.isl.1.at=&quot;iicbus1&quot;</code> <br/> <code>hint.isl.1.addr=&quot;0x88&quot;</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>isl</code> driver provides access to sensor data provided by the Intersil(TM) I2C ISL29018 Digital Ambient Light Sensor and Proximity Sensor with Interrupt Function. Functionality is basic and provided through the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) interface.</p>
<p>On a system using device.hints(5), these values are configurable for <code>isl</code>:</p>
<dl> 
<dt><var>hint.isl.%d.at</var></dt> 
<dd>target iicbus(4).</dd> 
<dt><var>hint.isl.%d.addr</var></dt> 
<dd><code>isl</code> i2c address on the iicbus(4).</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables are available:</p>
<dl> 
<dt><var>dev.isl.X.als</var></dt> 
<dd>Current ALS (Ambient Light Sensor) readout.</dd> 
<dt><var>dev.isl.X.ir</var></dt> 
<dd>Current IR (InfraRed) sensor readout.</dd> 
<dt><var>dev.isl.X.prox</var></dt> 
<dd>Current proximity sensor readout.</dd> 
<dt><var>dev.isl.X.resolution</var></dt> 
<dd>Current sensor resolution.</dd> 
<dt><var>dev.isl.X.range</var></dt> 
<dd>Current sensor range.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Ambient light sensor read out</h3> <pre>$ sysctl dev.isl.0.als
dev.isl.0.als: 64</pre> <h3>Automatically adjust brightness</h3>
<p>This requires the port graphics/intel-backlight and only works with laptops using a supported Intel(R) GPU.</p> <pre>$ pkg install intel-backlight
$ sh /usr/local/share/examples/intel-backlight/isl_backlight.sh</pre> <h2>SEE ALSO</h2>
<p>chromebook_platform(4), ig4(4), iicbus(4)</p> <h2>AUTHORS</h2>
<p>The <code>isl</code> driver was written by Michael Gmelin &lt;<a href="mailto:freebsd@grem.de">freebsd@grem.de</a>&gt;.</p>
<p>This manual page was written by Michael Gmelin &lt;<a href="mailto:freebsd@grem.de">freebsd@grem.de</a>&gt;.</p> <h2>BUGS</h2>
<p>The <code>isl</code> driver detects the device based from the I2C address. This might have unforeseen consequences if the initialization sequence is sent to an unknown device at that address.</p>
