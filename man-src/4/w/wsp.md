---
title: "wsp(4)"
name: "wsp"
section: "4"
letter: "w"
url: "/docs/linux/man/4-wsp/"
description: "wsp – Wellspring touchpad driver"
---

<p><code>wsp</code> – Wellspring touchpad driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines into your kernel configuration file:</p><p>device wsp device usb</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>wsp_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>wsp</code> driver provides support for the Apple Internal Trackpad device found in many Apple laptops.</p>
<p>The driver simulates a three-button mouse using multi-finger tap detection. A single-finger press generates a left button click. A two-finger tap maps to the right button; whereas a three-finger tap gets treated as a middle button click.</p>
<p><code>wsp</code> supports dynamic reconfiguration using <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) through nodes under <code>hw.usb.wsp</code>. Pointer sensitivity can be controlled using the sysctl tunable <code>hw.usb.wsp.scale_factor</code>. Tap to left-click can be controlled using the sysctl tunable <code>hw.usb.wsp.enable_single_tap_clicks</code>, set to 0 to disable single tap clicks or 1 to enable them (default).</p> <h2>FILES</h2>
<p><code>wsp</code> creates a blocking pseudo-device file, /dev/wsp0, which presents the mouse as a <i>sysmouse</i> or <i>mousesystems</i> type device--see moused(8) for an explanation of these mouse types.</p> <h2>SEE ALSO</h2>
<p>sysmouse(4), usb(4), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5), <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5) (ports/x11/xorg), moused(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>AUTHORS</h2>
<p>The <code>wsp</code> driver was written by Huang Wen Hui &lt;<a href="mailto:huanghwh@gmail.com">huanghwh@gmail.com</a>&gt;.</p>
