---
title: "modesetting(4)"
name: "modesetting"
section: "4"
letter: "m"
url: "/docs/linux/man/4-modesetting/"
description: "modesetting – video driver for framebuffer device"
---

<p>modesetting – video driver for framebuffer device</p> <h2>SYNOPSIS</h2>
<pre><code>Section "Device"
  Identifier "devname"
  Driver "modesetting"
  BusID  "pci:bus:dev:func"
  ...
EndSection</code></pre><h2>DESCRIPTION</h2>
<p><b>modesetting</b> is an Xorg driver for KMS devices. This driver supports TrueColor visuals at framebuffer depths of 15, 16, 24, and 30. RandR 1.2 is supported for multi-head configurations. Acceleration is available through glamor for devices supporting at least OpenGL ES 2.0 or OpenGL 2.1. If glamor is not enabled, a shadow framebuffer is configured based on the KMS drivers' preference (unless the framebuffer is 24 bits per pixel, in which case the shadow framebuffer is always used).</p> <h2>SUPPORTED HARDWARE</h2>
<p>The <b>modesetting</b> driver supports all hardware where a KMS driver is available. modesetting uses the Linux DRM KMS ioctls and dumb object create/map.</p> <h2>CONFIGURATION DETAILS</h2>
<p>Please refer to <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5) for general configuration details. This section only covers configuration details specific to this driver.</p>
<p>For this driver it is not required to specify modes in the screen section of the config file. The <b>modesetting</b> driver can pick up the currently used video mode from the kernel driver and will use it if there are no video modes configured.</p>
<p>For PCI boards you might have to add a BusID line to the Device section. See above for a sample line.</p>
<p>The following driver <b>Options</b> are supported:</p>
<dl> 
<dt><b>Option &quot;SWcursor&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Selects software cursor. The default is <b>off.</b></dd> 
<dt><b>Option &quot;kmsdev&quot; &quot;</b><i>string</i><b>&quot;</b></dt> 
<dd>The framebuffer device to use. Default: /dev/dri/card0.</dd> 
<dt><b>Option &quot;ShadowFB&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable or disable use of the shadow framebuffer layer. Default: on.</dd> 
<dt><b>Option &quot;DoubleShadow&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Double-buffer shadow updates. When enabled, the driver will keep two copies of the shadow framebuffer. When the shadow framebuffer is flushed, the old and new versions of the shadow are compared, and only tiles that have actually changed are uploaded to the device. This is an optimization for server-class GPUs with a remote display function (typically VNC), where remote updates are triggered by any framebuffer write, so minimizing the amount of data uploaded is crucial. This defaults to enabled for ASPEED and Matrox G200 devices, and disabled otherwise.</dd> 
<dt><b>Option &quot;AccelMethod&quot; &quot;</b><i>string</i><b>&quot;</b></dt> 
<dd>One of &quot;glamor&quot; or &quot;none&quot;. Default: glamor.</dd> 
<dt><b>Option &quot;PageFlip&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable DRI3 page flipping. The default is <b>on.</b></dd> 
<dt><b>Option &quot;VariableRefresh&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enables support for enabling variable refresh on the Screen's CRTCs when an suitable application is flipping via the Present extension. <br/> The default is <b>off.</b></dd> 
<dt><b>Option &quot;AsyncFlipSecondaries&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Use async flips for secondary video outputs on multi-display setups. If a screen has multiple displays attached and DRI3 page flipping is used, then only one of the displays will have its page flip synchronized to vblank for tear-free presentation. This is the display that is used for presentation timing and timestamping, usually the one covering the biggest pixel area of the screen. All other displays (&quot;Secondaries&quot;) will not synchronize their flips. This may cause some tearing on these displays, but it prevents a permanent or periodic slowdown or irritating judder of animations if not all video outputs are running synchronized with each other and with the same refresh rate. There is no perfect solution apart from perfectly synchronized outputs, but this option may give preferrable results if the displays in a multi-display setup mirror or clone each other. The default is <b>off.</b></dd> 
<dt><b>Option &quot;ZaphodHeads&quot; &quot;</b><i>string</i><b>&quot;</b></dt> 
<dd>Specify the RandR output(s) to use with zaphod mode for a particular driver instance. If you use this option you must use this option for all instances of the driver. <br/> For example: <b>Option &quot;ZaphodHeads&quot; &quot;LVDS,VGA-0&quot;</b> will assign xrandr outputs LVDS and VGA-0 to this instance of the driver.</dd> 
<dt><b>Option &quot;UseGammaLUT&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable or disable use of the GAMMA_LUT property, when available. When enabled, this option allows the driver to use gamma ramps with more entries, if supported by the kernel. By default, GAMMA_LUT will be used for kms drivers which are known to be safe for use of GAMMA_LUT.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xorg/">Xorg</a>(1), <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5), <a href="/docs/linux/man/1-xserver/">Xserver</a>(1), <a href="/docs/linux/man/7-x/">X</a>(7)</p> <h2>AUTHORS</h2>
<p>Authors include: Dave Airlie</p>
