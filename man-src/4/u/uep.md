---
title: "uep(4)"
name: "uep"
section: "4"
letter: "u"
url: "/docs/linux/man/4-uep/"
description: "uep – eGalax touchscreen driver"
---

<p><code>uep</code> – eGalax touchscreen driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines into your kernel configuration file:</p><p>device uep device usb</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>uep_load="YES"</code></pre><p>To compile this driver with evdev support enabled, place the following lines into the kernel configuration file:</p><p>options EVDEV_SUPPORT device evdev</p><h2>DESCRIPTION</h2>
<p>The <code>uep</code> driver provides support for the eGalax onscreen touch panels.</p>
<p>The driver is a stub. It just probes and attaches to USB device, creates a device entry and feeds reassembled packets from the hardware to it. Depending on compile-time kernel options it supports either native or evdev operation modes.</p>
<p>To get the mouse working in <a href="/docs/linux/man/7-x/">X</a>(7) in native mode, install ports/x11-drivers/xf86-input-egalax.</p>
<p>To get the mouse working in <a href="/docs/linux/man/7-x/">X</a>(7) in evdev mode, install ports/x11-drivers/xf86-input-evdev.</p> <h2>FILES</h2>
<p><code>uep</code> creates a blocking pseudo-device file, /dev/uep0 in native mode or /dev/input/eventN in evdev mode.</p> <h2>SEE ALSO</h2>
<p>usb(4), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5), <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5) (ports/x11/xorg), egalax(4) (ports/x11-drivers/xf86-input-egalax), <a href="/docs/linux/man/4-evdev/">evdev</a>(4) (ports/x11-drivers/xf86-input-evdev).</p> <h2>AUTHORS</h2>
<p>The <code>uep</code> driver was written by Gleb Smirnoff &lt;<a href="mailto:glebius@FreeBSD.org">glebius@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p><code>uep</code> cannot act like sysmouse(4), as sysmouse(4) does not support absolute motion events.</p>
