---
title: "glxiic(4)"
name: "glxiic"
section: "4"
letter: "g"
url: "/docs/linux/man/4-glxiic/"
description: "glxiic – Geode LX CS5536 I2C controller driver"
---

<p><code>glxiic</code> – Geode LX CS5536 I2C controller driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device isa device glxiic device iicbus</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>glxiic_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>glxiic</code> driver supports the System Management Bus controller of the Geode LX series CS5536 Companion Device. The Geode LX is a member of the AMD Geode family of integrated x86 system chips.</p>
<p>Although AMD refers to this device as a System Management Bus (SMBus) controller, it is really an I2C controller (it lacks SMBus ALERT# and Alert Response support).</p>
<p>The <code>glxiic</code> driver supports both I2C master and slave mode.</p> <h2>SYSCTL VARIABLE</h2>
<p>The <code>glxiic</code> driver supports the following variable as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) and loader(8) tunable:</p>
<dl> 
<dt><var>dev.glxiic.0.timeout</var></dt> 
<dd>This variable controls the I2C bus timeout in milliseconds. The default timeout is 35 milliseconds. A value of zero disables the timeout.</dd>
</dl> <h2>CAVEAT</h2>
<p>The <code>glxiic</code> driver uses the interrupt line number configured by the board firmware by default. If no interrupt line number has been configured by the board firmware (or to override the interrupt line number configured by board firmware), place the following line in device.hints(5):</p>
<p>hint.glxiic.0.irq=&quot;10&quot;</p>
<p>The interrupt line number must be between 1 and 15.</p> <h2>SEE ALSO</h2>
<p>iicbus(4), device.hints(5), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5), loader(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>glxiic</code> device driver and manual page first appeared in FreeBSD 9.0.</p> <h2>AUTHORS</h2>
<p>The <code>glxiic</code> device driver and manual page were written by Henrik Brix Andersen &lt;<a href="mailto:brix@FreeBSD.org">brix@FreeBSD.org</a>&gt;.</p>
