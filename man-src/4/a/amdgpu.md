---
title: "amdgpu(4)"
name: "amdgpu"
section: "4"
letter: "a"
url: "/docs/linux/man/4-amdgpu/"
description: "amdgpu – AMD RADEON GPU video driver"
---

<p>amdgpu – AMD RADEON GPU video driver</p> <h2>SYNOPSIS</h2>
<pre><code>Section "Device"
  Identifier "devname"
  Driver "amdgpu"
  ...
EndSection</code></pre><h2>DESCRIPTION</h2>
<p><b>amdgpu</b> is an Xorg driver for AMD RADEON-based video cards with the following features:</p>

<dl> 
<dt>•</dt> 
<dd>Support for 8-, 15-, 16-, 24- and 30-bit pixel depths;</dd> 
<dt>•</dt> 
<dd>RandR support up to version 1.4;</dd> 
<dt>•</dt> 
<dd>3D acceleration;</dd>
</dl> <h2>SUPPORTED HARDWARE</h2>
<p>The <b>amdgpu</b> driver supports SI and newer families' video cards.</p> <h2>CONFIGURATION DETAILS</h2>
<p>Please refer to <b><a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a></b>(5) for general configuration details. This section only covers configuration details specific to this driver.</p>
<p>The following driver <b>Options</b> are supported:</p>
<dl> 
<dt><b>Option &quot;SWcursor&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Selects software cursor. <br/> The default is <b>off</b>.</dd> 
<dt><b>Option &quot;Accel&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enables or disables all hardware acceleration. <br/> The default is <b>on</b>.</dd> 
<dt><b>Option &quot;ZaphodHeads&quot; &quot;</b><i>string</i><b>&quot;</b></dt> 
<dd>Specify the RandR output(s) to use with zaphod mode for a particular driver instance. If you use this option you must use this option for all instances of the driver. <br/> For example: <b>Option &quot;ZaphodHeads&quot; &quot;LVDS,VGA-0&quot;</b> will assign xrandr outputs LVDS and VGA-0 to this instance of the driver.</dd> 
<dt><b>Option &quot;DRI&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Define the maximum level of DRI to enable. Valid values are 2 for DRI2 or 3 for DRI3. The default is <b>3 for DRI3</b> if the Xorg version is &gt;= 1.18.3, otherwise <b>2 for DRI2.</b></dd> 
<dt><b>Option &quot;EnablePageFlip&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable DRI2 page flipping. <br/> The default is <b>on.</b></dd> 
<dt><b>Option &quot;TearFree&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Set the default value of the per-output 'TearFree' property, which controls tearing prevention using the hardware page flipping mechanism. TearFree is on for any CRTC associated with one or more outputs with TearFree on. Two separate scanout buffers need to be allocated for each CRTC with TearFree on. If this option is set, the default value of the property is 'on' or 'off' accordingly. If this option isn't set, the default value of the property is <b>auto,</b> which means that TearFree is on for rotated outputs, outputs with RandR transforms applied, for RandR 1.4 secondary outputs, and if 'VariableRefresh' is enabled, otherwise it's off.</dd> 
<dt><b>Option &quot;VariableRefresh&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enables support for enabling variable refresh on the Screen's CRTCs when an suitable application is flipping via the Present extension. <br/> The default is <b>off</b>.</dd> 
<dt><b>Option &quot;AsyncFlipSecondaries&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Use async flips for secondary video outputs on multi-display setups. If a screen has multiple displays attached and DRI3 page flipping is used, then only one of the displays will have its page flip synchronized to vblank for tear-free presentation. This is the display that is used for presentation timing and timestamping, usually the one covering the biggest pixel area of the screen. All other displays (&quot;Secondaries&quot;) will not synchronize their flips. This may cause some tearing on these displays, but it prevents a permanent or periodic slowdown or irritating judder of animations if not all video outputs are running synchronized with each other and with the same refresh rate. There is no perfect solution apart from perfectly synchronized outputs, but this option may give preferrable results if the displays in a multi-display setup mirror or clone each other. <br/> The default is <b>off</b>.</dd> 
<dt><b>Option &quot;AccelMethod&quot; &quot;</b><i>string</i><b>&quot;</b></dt> 
<dd>Setting this option to <b>none</b> disables use of the glamor acceleration architecture. In that case, all 2D rendering is done by the CPU, but 3D and video hardware acceleration can still work. This is mainly useful for OpenGL driver bring-up. <br/> The default is to use glamor.</dd>
</dl>
<p>The following driver <b>Option</b> is supported for <b>glamor</b>:</p>
<dl> 
<dt><b>Option &quot;ShadowPrimary&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>This option enables a so-called &quot;shadow primary&quot; buffer for fast CPU access to pixel data, and separate scanout buffers for each display controller (CRTC). This may improve performance for some 2D workloads, potentially at the expense of other (e.g. 3D, video) workloads. Note in particular that enabling this option currently disables page flipping. <br/> The default is <b>off</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xorg/">Xorg</a></b>(1), <b><a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a></b>(5), <b><a href="/docs/linux/man/1-xserver/">Xserver</a></b>(1), <b><a href="/docs/linux/man/7-x/">X</a></b>(7)</p>
<dl> 
<dt> 1.</dt> 
<dd>Wiki page:</dd>
</dl>
<p>https://www.x.org/wiki/radeon</p>
<dl> 
<dt> 2.</dt> 
<dd>Overview about amdgpu development code:</dd>
</dl>
<p>https://gitlab.freedesktop.org/xorg/driver/xf86-video-amdgpu</p>
<dl> 
<dt> 3.</dt> 
<dd>Mailing list:</dd>
</dl>
<p>https://lists.freedesktop.org/mailman/listinfo/amd-gfx</p>
<dl> 
<dt> 4.</dt> 
<dd>IRC channel:</dd>
</dl>
<p>#radeon on irc.freenode.net</p>
<dl> 
<dt> 5.</dt> 
<dd>The bugtracker for amdgpu bugs:</dd>
</dl>
<p>https://gitlab.freedesktop.org/xorg/driver/xf86-video-amdgpu/-/issues</p>
<dl> 
<dt> 6.</dt> 
<dd>Submit merge requests:</dd>
</dl>
<p>https://gitlab.freedesktop.org/xorg/driver/xf86-video-amdgpu/-/merge_requests</p> <h2>AUTHORS</h2>
<pre>Authors include:
Michel Dänzer            <i>michel@daenzer.net</i>
Alex Deucher             <i>alexdeucher@gmail.com</i></pre>
