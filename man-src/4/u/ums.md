---
title: "ums(4)"
name: "ums"
section: "4"
letter: "u"
url: "/docs/linux/man/4-ums/"
description: "ums – USB mouse driver"
---

<p><code>ums</code> – USB mouse driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device ums device uhci device ohci device usb</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ums_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ums</code> driver provides support for mice that attach to the USB port. Supported are mice with any number of buttons and mice with a wheel.</p>
<p>The /dev/ums0 device presents the mouse as a <var>sysmouse</var> or <var>mousesystems</var> type device. See moused(8) for an explanation of these mouse types.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.usb.ums.debug</var></dt> 
<dd>Debug output level, where 0 is debugging disabled and larger values increase debug message verbosity. Default is 0.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/ums0</dt> 
<dd>blocking device node</dd>
</dl> <h2>EXAMPLES</h2>
<p>Use the first USB mouse on the system as your console mouse:</p>

<p><code>moused -p /dev/ums0 -t auto</code></p>
<p>To be able to use the USB mouse under X, change the &quot;Pointer&quot; section in <code>xorg.conf</code> to the following:</p>

<p><code>Device /dev/ums0</code></p>
<p><code>Protocol Auto</code></p>
<p>If you want to be able to use the mouse in both virtual consoles as well as in X change it to:</p>

<p><code>Device /dev/sysmouse</code></p>
<p><code>Protocol Auto</code></p> <h2>SEE ALSO</h2>
<p>ohci(4), sysmouse(4), uhci(4), usb(4), <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5) (ports/x11/xorg), moused(8)</p> <h2>AUTHORS</h2>
<p>The <code>ums</code> driver was written by Lennart Augustsson &lt;<a href="mailto:augustss@cs.chalmers.se">augustss@cs.chalmers.se</a>&gt; for NetBSD and was adopted for FreeBSD by MAEKAWA Masahide &lt;<a href="mailto:bishop@rr.iij4u.or.jp">bishop@rr.iij4u.or.jp</a>&gt;.</p>
<p>This manual page was written by Nick Hibma &lt;<a href="mailto:n_hibma@FreeBSD.org">n_hibma@FreeBSD.org</a>&gt; with input from Kazutaka YOKOTA &lt;<a href="mailto:yokota@zodiac.mech.utsunomiya-u.ac.jp">yokota@zodiac.mech.utsunomiya-u.ac.jp</a>&gt;.</p>
