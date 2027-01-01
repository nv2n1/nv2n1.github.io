---
title: "atp(4)"
name: "atp"
section: "4"
letter: "a"
url: "/docs/linux/man/4-atp/"
description: "atp – Apple touchpad driver"
---

<p><code>atp</code> – Apple touchpad driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines into your kernel configuration file:</p><p>device atp device usb</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>atp_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>atp</code> driver provides support for the Apple Internal Trackpad device found in many Apple laptops. Older (Fountain/Geyser) and the newer (Wellspring) trackpad families are all supported through a unified driver.</p>
<p>The driver simulates a three-button mouse using multi-finger tap detection. Single finger tap generates a left-button click; two-finger tap maps to the middle button; whereas a three-finger tap gets treated as a right button click.</p>
<p>There is support for 2-finger horizontal scrolling, which translates to page-back/forward events; vertical multi-finger scrolling emulates the mouse wheel.</p>
<p>A double-tap followed by a drag is treated as a selection gesture; a virtual left-button click is assumed for the lifespan of the drag.</p>
<p><code>atp</code> supports dynamic reconfiguration using <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8); through nodes under <code>hw.usb.atp</code>. Pointer sensitivity can be controlled using the sysctl tunable <code>hw.usb.atp.scale_factor</code>. Smaller values of <var>scale_factor</var> result in faster movement. A simple high-pass filter is used to reduce contributions from small movements; the threshold for this filter may be controlled by <code>hw.usb.atp.small_movement</code>. The maximum tolerable duration of a touch gesture is controlled by <code>hw.usb.atp.touch_timeout</code> (in microseconds); beyond this period, touches are considered to be slides. (This conversion also happens when a finger stroke accumulates at least <code>hw.usb.atp.slide_min_movement</code> movement (in mickeys). The maximum time (in microseconds) to allow an association between a double- tap and drag gesture may be controlled by <code>hw.usb.atp.double_tap_threshold</code>. Should one want to disable tap detection and rely only upon physical button presses, set the following sysctl to a value of 2 <code>hw.usb.atp.tap_minimum</code>.</p> <h2>HARDWARE</h2>
<p>The <code>atp</code> driver provides support for the following Product IDs:</p>

<ul> <li>PowerBooks, iBooks (IDs: 0x020e, 0x020f, 0x0210, 0x0214, 0x0215, 0x0216)</li> <li>Core Duo MacBook &amp; MacBook Pro (IDs: 0x0217, 0x0218, 0x0219)</li> <li>Core2 Duo MacBook &amp; MacBook Pro (IDs: 0x021a, 0x021b, 0x021c)</li> <li>Core2 Duo MacBook3,1 (IDs: 0x0229, 0x022a, 0x022b)</li> <li>12 inch PowerBook and iBook (IDs: 0x030a, 0x030b)</li> <li>15 inch PowerBook (IDs: 0x020e, 0x020f, 0x0215)</li> <li>17 inch PowerBook (ID: 0x020d)</li> <li>Almost all recent Macbook-Pros and Airs (IDs: 0x0223, 0x0223, 0x0224, 0x0224, 0x0225, 0x0225, 0x0230, 0x0230, 0x0231, 0x0231, 0x0232, 0x0232, 0x0236, 0x0236, 0x0237, 0x0237, 0x0238, 0x0238, 0x023f, 0x023f, 0x0240, 0x0241, 0x0242, 0x0243, 0x0244, 0x0245, 0x0246, 0x0247, 0x0249, 0x024a, 0x024b, 0x024c, 0x024d, 0x024e, 0x0252, 0x0252, 0x0253, 0x0253, 0x0254, 0x0254, 0x0259, 0x025a, 0x025b, 0x0262, 0x0262, 0x0263, 0x0264, 0x0290, 0x0291, 0x0292)</li>
</ul>
<p>To discover the product-id of a touchpad, search for 'Trackpad' in the output of <a href="/docs/linux/man/1-lshal/">lshal</a>(1) and look up the property <code>usb_device.product_id</code>.</p> <h2>FILES</h2>
<p><code>atp</code> creates a blocking pseudo-device file, /dev/atp0, which presents the mouse as a <var>sysmouse</var> or <var>mousesystems</var> type device--see moused(8) for an explanation of these mouse types.</p> <h2>SEE ALSO</h2>
<p>sysmouse(4), usb(4), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5), <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5) (ports/x11/xorg), moused(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>AUTHORS</h2>
<p>The <code>atp</code> driver was written by Rohit Grover &lt;<a href="mailto:rgrover1@gmail.com">rgrover1@gmail.com</a>&gt;.</p>
