---
title: "mga(4)"
name: "mga"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mga/"
description: "mga – Matrox video driver"
---

<p>mga – Matrox video driver</p> <h2>SYNOPSIS</h2>
<pre><code>Section "Device"
  Identifier "devname"
  Driver "mga"
  ...
EndSection</code></pre><h2>DESCRIPTION</h2>
<p><b>mga</b> is an Xorg driver for Matrox video cards. The driver is fully accelerated, and provides support for the following framebuffer depths: 8, 15, 16, 24, and an 8+24 overlay mode. All visual types are supported for depth 8, and both TrueColor and DirectColor visuals are supported for the other depths except 8+24 mode which supports PseudoColor, GrayScale and TrueColor. Multi-card configurations are supported. XVideo is supported on G200 and newer systems, with either <b>TexturedVideo</b> or video overlay. The second head of dual-head cards is supported for the G450 and G550.</p> <h2>SUPPORTED HARDWARE</h2>
<p>The <b>mga</b> driver supports PCI and AGP video cards based on the following Matrox chips. They are listed in approximate chronological order of production (with the most recent chipsets listed last), so consult this list when you are unsure whether your card is meant when references are made to ‘G200 and later’ chips, for example.</p>
<dl> 
<dt><b>MGA2064W</b></dt> 
 
<dt><b>MGA1064SG</b></dt> 
<dd>Mystique</dd> 
<dt><b>MGA2164W</b></dt> 
<dd>Millennium II</dd> 
<dt><b>G100</b></dt> 
<dd>Productiva G100</dd> 
<dt><b>G200</b></dt> 
<dd>Millennium G200 and Mystique G200</dd> 
<dt><b>G400</b></dt> 
<dd>Millennium G400, Millennium G400 MAX, Millennium G450, and Marvel G450 eTV</dd> 
<dt><b>G550</b></dt> 
<dd>Millennium G550 and Millennium G550 Dual DVI</dd>
</dl> <h2>CONFIGURATION DETAILS</h2>
<p>Please refer to <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5) for general configuration details. This section only covers configuration details specific to this driver.</p>
<p>The driver auto-detects the chipset type, but the following <b>ChipSet</b> names may optionally be specified in the config file <b>&quot;Device&quot;</b> section, and will override the auto-detection:</p>

<p>&quot;mga2064w&quot;, &quot;mga1064sg&quot;, &quot;mga2164w&quot;, &quot;mga2164w agp&quot;, &quot;mgag100&quot;, &quot;mgag200&quot;, &quot;mgag200 pci&quot;, &quot;mgag400&quot;, &quot;mgag550&quot;.</p>
<p>The G450 is Chipset &quot;mgag400&quot; with ChipRev 0x80.</p>
<p>The driver will auto-detect the amount of video memory present for all chips except the Millennium II. In the Millennium II case it defaults to 4096 kBytes. When using a Millennium II, the actual amount of video memory should be specified with a <b>VideoRam</b> entry in the config file <b>&quot;Device&quot;</b> section.</p>
<p>The following driver <b>Options</b> are supported:</p>
<dl> 
<dt><b>Option &quot;ColorKey&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Set the colormap index used for the transparency key for the depth 8 plane when operating in 8+24 overlay mode. The value must be in the range 2-255. Default: 255.</dd> 
<dt><b>Option &quot;HWCursor&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable or disable the HW cursor. Default: on.</dd> 
<dt><b>Option &quot;MGASDRAM&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Specify whether G100, G200 or G400 cards have SDRAM. The driver attempts to auto-detect this based on the card's PCI subsystem ID. This option may be used to override that auto-detection. The <b>mga</b> driver is not able to auto-detect the presence of of SDRAM on secondary heads in multihead configurations so this option will often need to be specified in multihead configurations. Default: auto-detected.</dd> 
<dt><b>Option &quot;NoAccel&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Disable or enable acceleration. Default: acceleration is enabled.</dd> 
<dt><b>Option &quot;AccelMethod&quot; &quot;</b><i>string</i><b>&quot;</b></dt> 
<dd>Chooses between available acceleration architectures. Valid options are <b>XAA</b> and <b>EXA.</b> XAA is the traditional acceleration architecture and support for it is very stable. EXA is a newer acceleration architecture with better performance for the Render and Composite extensions, but the rendering code for it is newer and possibly unstable. The default is <b>XAA.</b></dd> 
<dt><b>Option &quot;OverclockMem&quot;</b></dt> 
<dd>Set clocks to values used by some commercial X Servers (G100, G200 and G400 only). Default: off.</dd> 
<dt><b>Option &quot;PciRetry&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable or disable PCI retries. Default: off.</dd> 
<dt><b>Option &quot;Rotate&quot; &quot;CW&quot;</b></dt> 
 
<dt><b>Option &quot;Rotate&quot; &quot;CCW&quot;</b></dt> 
<dd>Rotate the display clockwise or counterclockwise. This mode is unaccelerated. Default: no rotation.</dd> 
<dt><b>Option &quot;ShadowFB&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable or disable use of the shadow framebuffer layer. Default: off.</dd> 
<dt><b>Option &quot;SyncOnGreen&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable or disable combining the sync signals with the green signal. Default: off.</dd> 
<dt><b>Option &quot;UseFBDev&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable or disable use of on OS-specific fb interface (and is not supported on all OSs). See <a href="/docs/linux/man/4-fbdevhw/">fbdevhw</a>(4) for further information. Default: off.</dd> 
<dt><b>Option &quot;VideoKey&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>This sets the default pixel value for the YUV video overlay key. Default: undefined.</dd> 
<dt><b>Option &quot;TexturedVideo&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>This has XvImage support use the texture engine rather than the video overlay. This option is only supported by G200 and later chips, and only at 16 and 32 bits per pixel. Default: off.</dd> 
<dt><b>Option &quot;OldDmaInit&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>This forces the driver to use the old DMA initialization path for DRI. Use this option only to support a older version of the DRI driver with a newer DRM (version 3.2 or later). This option also disables the use of direct rendering on PCI cards. Default: off.</dd> 
<dt><b>Option &quot;ForcePciDma&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>This forces the use of PCI DMA even if AGP DMA could be used. This option is primarily intended for testing purposes, but it could also be used on systems with a buggy or poorly function AGP implementation. Default: off.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xorg/">Xorg</a>(1), <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5), <a href="/docs/linux/man/1-xserver/">Xserver</a>(1), <a href="/docs/linux/man/7-x/">X</a>(7)</p> <h2>AUTHORS</h2>
<p>Authors include: Radoslaw Kapitan, Mark Vojkovich, and also David Dawes, Guy Desbief, Dirk Hohndel, Doug Merritt, Andrew E. Mileski, Andrew van der Stock, Leonard N. Zubkoff, Andrew C. Aitchison.</p>
