---
title: "ati(4)"
name: "ati"
section: "4"
letter: "a"
url: "/docs/linux/man/4-ati/"
description: "ati – ATI video driver"
---

<p>ati – ATI video driver</p> <h2>SYNOPSIS</h2>
<pre><code>Section "Device"
  Identifier "devname"
  Driver "ati"
  ...
EndSection</code></pre><h2>DESCRIPTION</h2>
<p><b>ati</b> is an Xorg wrapper driver for ATI video cards. It autodetects whether your hardware has a Radeon, Rage 128, or Mach64 or earlier class of chipset, and loads the <a href="/docs/linux/man/4-radeon/">radeon</a>(4), <a href="/docs/linux/man/4-r128/">r128</a>(4), or mach64 driver as appropriate.</p> <h2>SUPPORTED HARDWARE</h2>
<p>The <b>ati</b> driver supports Radeon, Rage 128, and Mach64 and earlier chipsets by loading those drivers. See those manpages for specific cards supported.</p> <h2>CONFIGURATION DETAILS</h2>
<p>Please refer to <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5) for general configuration details, and the specific card driver for driver configuration details.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xorg/">Xorg</a>(1), <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5), <a href="/docs/linux/man/1-xserver/">Xserver</a>(1), <a href="/docs/linux/man/7-x/">X</a>(7), <a href="/docs/linux/man/4-r128/">r128</a>(4), <a href="/docs/linux/man/4-radeon/">radeon</a>(4)</p> <h2>AUTHORS</h2>
<p>See the individual driver pages for authors.</p>
