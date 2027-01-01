---
title: "tdfx_linux(4)"
name: "tdfx_linux"
section: "4"
letter: "t"
url: "/docs/linux/man/4-tdfx_linux/"
description: "tdfx – Voodoo Graphics and VoodooII Memory Access GLIDE device driver"
---

<p><code>tdfx</code> – Voodoo Graphics and VoodooII Memory Access GLIDE device driver</p> <h2>SYNOPSIS</h2>
<pre><code>device tdfx
device tdfx_linux</code></pre><h2>DESCRIPTION</h2>
<p>This driver creates an entry in /dev that allows programs (mostly <i>GLIDE-based software</i>) to access the device memory of the Voodoo Graphics and VoodooII 3D accelerators created by <i>3Dfx, Inc</i>. This provides an interface for applications based on the <i>GLIDE API</i> or that simply use the API provided by the linux /dev/3dfx device to use the video device.</p>
<p>Supports all cards based on the following chipsets:</p>

<ul> <li><i>3Dfx Voodoo Graphics</i></li> <li><i>3Dfx Voodoo II</i></li>
</ul>
<p>Specifically, the following cards should work:</p>

<ul> <li><i>Diamond Multimedia Monster 3D</i></li> <li><i>Diamond Multimedia Monster 3D II</i></li>
</ul>
<p>Note that this driver does not currently have support for the Voodoo Banshee, Voodoo3, Voodoo5, or Voodoo6 based cards. It also does not currently support the Voodoo Rush. It also does not yet handle the SLI feature of the Voodoo II boards. You can only use each of them separately.</p>
<p>By including <code>tdfx_linux</code>, you can enable the linux ioctl code for this driver, where the only supported applications currently reside.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/3dfx</dt> 
<dd>Symlinked to default <i>3dfx</i> board</dd> 
<dt>/dev/3dfx*</dt> 
<dd><i>Character Device</i> programming interface  </dd> 
<dt>/dev/voodoo</dt> 
<dd>Mirrors of above interfaces</dd> 
<dt>/dev/voodoo*</dt> 
<dd>(Some apps use /dev/voodoo)</dd>
</dl> <h2>HISTORY</h2>
<p>The <code>tdfx</code> driver appeared in FreeBSD 5.0, and was originally developed for Linux kernel 2.0.x, later written for 2.2.x and 2.4.x.</p> <h2>AUTHORS</h2>
<p>The driver was developed by Coleman Kane &lt;<a href="mailto:cokane@micro.ti.com">cokane@micro.ti.com</a>&gt; after the linux version of this driver by Darryll Straus, John Taylor, Jens Axboe, Carlo Wood &lt;<a href="mailto:carlo@alinoe.com">carlo@alinoe.com</a>&gt; and Joseph Kain &lt;<a href="mailto:joseph@3dfx.com">joseph@3dfx.com</a>&gt; to be directly compatible with it and support the many GLIDE based games available for Linux and UNIX.</p>
