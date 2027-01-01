---
title: "amdtemp(4)"
name: "amdtemp"
section: "4"
letter: "a"
url: "/docs/linux/man/4-amdtemp/"
description: "amdtemp – device driver for AMD processor on-die digital thermal sensor"
---

<p><code>amdtemp</code> – device driver for AMD processor on-die digital thermal sensor</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device amdtemp</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>amdtemp_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>amdtemp</code> driver provides support for the on-die digital thermal sensor present in AMD Family 0Fh, 10h, 11h, 12h, 14h, 15h, 16h, and 17h processors.</p>
<p>For Family 0Fh processors, the <code>amdtemp</code> driver reports each core's temperature through sysctl nodes, named <var>dev.amdtemp.%d.core{0,1}.sensor{0,1}</var>. The driver also creates <var>dev.cpu.%d.temperature</var> in the corresponding CPU device's sysctl tree, displaying the maximum temperature of the two sensors located in each CPU core.</p>
<p>For Family 10h, 11h, 12h, 14h, 15h, 16h, and 17h processors, the driver reports each package's temperature through a sysctl node, named <var>dev.amdtemp.%d.core0.sensor0</var>. The driver also creates <var>dev.cpu.%d.temperature</var> in the corresponding CPU device's sysctl tree, displaying the temperature of the shared sensor located in each CPU package.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following variable is available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable and loader(8) tunable:</p>
<dl> 
<dt><var>dev.amdtemp.%d.sensor_offset</var></dt> <dd style="width: auto;"> </dd>
</dl><p>Add the given offset to the temperature of the sensor. Default is 0.</p><h2>SEE ALSO</h2>
<p>loader(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>amdtemp</code> driver first appeared in FreeBSD 7.1.</p> <h2>AUTHORS</h2>
<p>Rui Paulo &lt;<a href="mailto:rpaulo@FreeBSD.org">rpaulo@FreeBSD.org</a>&gt; <br/> Norikatsu Shigemura &lt;<a href="mailto:nork@FreeBSD.org">nork@FreeBSD.org</a>&gt; <br/> Jung-uk Kim &lt;<a href="mailto:jkim@FreeBSD.org">jkim@FreeBSD.org</a>&gt;</p> <h2>CAVEATS</h2>
<p>For Family 10h and later processors, “(the reported temperature) is a non-physical temperature measured on an arbitrary scale and it does not represent an actual physical temperature like die or case temperature. Instead, it specifies the processor temperature relative to the point at which the system must supply the maximum cooling for the processor's specified maximum case temperature and maximum thermal power dissipation” according to <cite>BIOS and Kernel Developer's Guide (BKDG) for AMD Processors, <a href="http://developer.amd.com/resources/developer-guides-manuals/">http://developer.amd.com/resources/developer-guides-manuals/</a>.</cite></p>
