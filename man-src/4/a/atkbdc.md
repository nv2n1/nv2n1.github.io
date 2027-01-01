---
title: "atkbdc(4)"
name: "atkbdc"
section: "4"
letter: "a"
url: "/docs/linux/man/4-atkbdc/"
description: "atkbdc – the AT keyboard controller interface"
---

<p><code>atkbdc</code> – the AT keyboard controller interface</p> <h2>SYNOPSIS</h2>
<p>options KBD_RESETDELAY=N options KBD_MAXWAIT=N options KBDIO_DEBUG=N device atkbdc</p><p>In /boot/device.hints: hint.atkbdc.0.at="isa" hint.atkbdc.0.port="0x060"</p><h2>DESCRIPTION</h2>
<p>The keyboard controller <code>atkbdc</code> provides I/O services for the AT keyboard and PS/2 mouse style pointing devices. This controller is required for the keyboard driver <code>atkbd</code> and the PS/2 pointing device driver <code>psm</code>.</p>
<p>There can be only one <code>atkbdc</code> device configured in the system.</p> <h2>DRIVER CONFIGURATION</h2> <h3>Kernel Configuration Options</h3>
<p>The following kernel configuration options can be used to control the <code>atkbdc</code> driver. They may be set in the kernel configuration file (see config(8)).</p>
<dl> 
<dt><i>KBD_RESETDELAY=X</i>, <i>KBD_MAXWAIT=Y</i></dt> 
<dd>The keyboard driver <code>atkbd</code> and the pointing device driver <code>psm</code> may ask the <code>atkbdc</code> driver to reset these devices during the boot process. It sometimes takes a long time before these devices respond to the reset command. These options control how long the <code>atkbdc</code> driver should wait before eventually giving up -- the driver will wait <var>X</var> * <var>Y</var> msecs at most. If the drivers seem unable to detect devices, you may want to increase these values. The default values are 200 msec for <var>X</var> and 5 for <var>Y</var>.</dd> 
<dt><i>KBDIO_DEBUG=N</i></dt> 
<dd>Sets the debug level to <var>N</var>. The default value is zero, which suppresses all debugging output.</dd>
</dl> <h2>SEE ALSO</h2>
<p>atkbd(4), psm(4), config(8)</p> <h2>HISTORY</h2>
<p>The <code>atkbdc</code> driver first appeared in FreeBSD 3.1. It is based on the kbdio module in FreeBSD 2.2.</p> <h2>AUTHORS</h2>
<p>The kbdio module, the <code>atkbdc</code> driver and this manual page were written by Kazutaka Yokota &lt;<a href="mailto:yokota@FreeBSD.org">yokota@FreeBSD.org</a>&gt;.</p>
