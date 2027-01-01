---
title: "wmt(4)"
name: "wmt"
section: "4"
letter: "w"
url: "/docs/linux/man/4-wmt/"
description: "wmt – MS Windows 7/8/10 - compatible USB HID multi-touch device driver"
---

<p><code>wmt</code> – MS Windows 7/8/10 - compatible USB HID multi-touch device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines into your kernel configuration file:</p><p>device wmt device usb device evdev</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>wmt_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>wmt</code> driver provides support for the MS Windows 7/8/10 - compatible USB HID multi-touch devices found in many laptops.</p>
<p>To get multi-touch device working in <a href="/docs/linux/man/7-x/">X</a>(7), install ports/x11-drivers/xf86-input-evdev.</p> <h2>FILES</h2>
<p><code>wmt</code> creates a pseudo-device file, /dev/input/eventX which presents the multi-touch device as an input event device.</p> <h2>SEE ALSO</h2>
<p>usb(4), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5), <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5) (ports/x11/xorg), <a href="/docs/linux/man/4-evdev/">evdev</a>(4) (ports/x11-drivers/xf86-input-evdev).</p> <h2>AUTHORS</h2>
<p>The <code>wmt</code> driver was written by Vladimir Kondratyev &lt;<a href="mailto:wulf@FreeBSD.org">wulf@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p><code>wmt</code> works only with touchscreens now. Neither pens nor touchpads are supported.</p>
<p><code>wmt</code> cannot act like sysmouse(4), as sysmouse(4) does not support absolute motion events.</p>
