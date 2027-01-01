---
title: "asmc(4)"
name: "asmc"
section: "4"
letter: "a"
url: "/docs/linux/man/4-asmc/"
description: "asmc – device driver for the Apple System Management Controller (SMC)"
---

<p><code>asmc</code> – device driver for the Apple System Management Controller (SMC)</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device asmc</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>asmc_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>asmc</code> driver controls the Apple System Management Controller (SMC for short) found on Intel Apple systems.</p>
<p>The SMC is known to be found on the following systems:</p>

<ul> <li>MacBook</li> <li>MacBook Pro</li> <li>Intel MacMini</li> <li>Mac Pro</li> <li>MacBook Air</li> <li>Intel iMac</li>
</ul>
<p>With this driver, you can configure your keyboard backlight brightness, check temperatures of several sensors, check the speed of the internal fans and check the status of the Sudden Motion Sensor.</p>
<p>Variables related to the SMC control and inspection are exported via sysctl(3) under the device tree <var>dev.asmc</var>.</p> <h2>KEYBOARD BACKLIGHT</h2>
<p>On MacBook Pro systems, you can control the keyboard brightness by writing a value to the <var>dev.asmc.%d.light.control</var> sysctl MIB.</p>
<p>The following sysctl MIBs contains the raw value returned by the left and right light sensors: <var>dev.asmc.%d.light.left</var> or <var>dev.asmc.%d.light.right</var>.</p> <h2>TEMPERATURES</h2>
<p>The number of temperature sensors and their description varies among systems. You can inspect the temperature sensors on your system by traversing the <var>dev.asmc.temp</var> sysctl MIB.</p>
<p>All values are in degrees celsius.</p> <h2>SYSTEM FANS</h2>
<p>The <var>dev.asmc.fan.%d</var> sysctl tree contains the leaf nodes <var>speed</var>, <var>safespeed</var>, <var>minspeed</var>, <var>maxspeed</var> and <var>targetspeed</var>. Each of these leaf nodes represent the current fan speed, the safest minimum fan speed, the minimum speed and the maximum speed respectively.</p>
<p>All values are in RPM.</p> <h2>SUDDEN MOTION SENSOR</h2>
<p>The Sudden Motion Sensor (SMS for short) is a device that detects laptop movement and notifies the operating system via an interrupt. The sysctl MIBs present under <var>dev.asmc.sms</var> all relate to the SMS.</p>
<p>The most interesting usage of this device is to park the disk heads when the laptop is moved harshly. First, you need to install ataidle(8) (ports/sysutils/ataidle) and then configure devd(8) the following way:</p> <pre>notify 0 {
	match &quot;system&quot;		&quot;ACPI&quot;;
	match &quot;subsystem&quot;	&quot;asmc&quot;;
	action			&quot;/usr/local/sbin/ataidle -s X Y&quot;;
};</pre> <p>Do not forget to change the <var>X</var> and <var>Y</var> values in the command above.</p>
<p>Also, please note that parking the disk heads too many times can dramatically reduce your hard drive's life span. Do not rely solely on the SMS to protect your hard drive: good care and common sense can increase your hard drive's life.</p> <h2>SEE ALSO</h2>
<p>ataidle(8) (ports/sysutils/ataidle), devd(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>asmc</code> driver first appeared in FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>Rui Paulo &lt;<a href="mailto:rpaulo@FreeBSD.org">rpaulo@FreeBSD.org</a>&gt; (Google Summer of Code project)</p> <h2>BUGS</h2>
<p>Support for the latest models was never tested and is most likely not fully working.</p>
