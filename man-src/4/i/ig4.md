---
title: "ig4(4)"
name: "ig4"
section: "4"
letter: "i"
url: "/docs/linux/man/4-ig4/"
description: "ig4 – Synopsys DesignWare I2C Controller"
---

<p><code>ig4</code> – Synopsys DesignWare I2C Controller</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines into the kernel configuration file:</p><p>device ig4 device iicbus</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ig4_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ig4</code> driver provides access to peripherals attached to an I2C controller.</p> <h2>HARDWARE</h2>
<p><code>ig4</code> supports the I2C controllers based on Synopsys DesignWare IP that can be found in Intel(R) Core(TM) processors starting from the fourth generation, Intel(R) Bay Trail, Apollo Lake SoC families, and some AMD systems.</p> <h2>SYSCTL VARIABLES</h2>
<p>These <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables are available:</p>
<dl> 
<dt><var>debug.ig4_dump</var></dt> 
<dd>This sysctl is a zero-based bit mask. When any of the bits are set, a register dump is printed for every I2C transfer on an <code>ig4</code> device with the same unit number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>iic(4), iicbus(4)</p> <h2>AUTHORS</h2>
<p>The <code>ig4</code> driver was written for DragonFly BSD by Matthew Dillon and subsequently ported to FreeBSD by Michael Gmelin &lt;<a href="mailto:freebsd@grem.de">freebsd@grem.de</a>&gt;.</p>
<p>This manual page was written by Michael Gmelin &lt;<a href="mailto:freebsd@grem.de">freebsd@grem.de</a>&gt;.</p>
