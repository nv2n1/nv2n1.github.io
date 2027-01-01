---
title: "vga(4)"
name: "vga"
section: "4"
letter: "v"
url: "/docs/linux/man/4-vga/"
description: "vga – generic video card interface"
---

<p><code>vga</code> – generic video card interface</p> <h2>SYNOPSIS</h2>
<p>options VESA options VESA_DEBUG=N options VGA_ALT_SEQACCESS options VGA_NO_FONT_LOADING options VGA_NO_MODE_CHANGE options VGA_SLOW_IOACCESS options VGA_WIDTH90 device vga</p><p>In /boot/device.hints: hint.vga.0.at="isa"</p><h2>DESCRIPTION</h2>
<p>The <code>vga</code> driver is a generic video card driver which provides access to video cards. This driver is required for the console driver syscons(4). The console driver will call the <code>vga</code> driver to manipulate video hardware (changing video modes, loading font, etc).</p>
<p>The <code>vga</code> driver supports the standard video cards: MDA, CGA, EGA and VGA. In addition, the driver can utilize VESA BIOS extensions if the video card supports them. VESA support can either be statically included in the kernel or can be loaded as a separate module.</p>
<p>In order to statically link the VESA support to the kernel, the <code>VESA</code> option (see below) must be defined in the kernel configuration file.</p>
<p>The <code>vesa</code> module can be dynamically loaded into the kernel using kldload(8).</p> <h2>DRIVER CONFIGURATION</h2> <h3>Kernel Configuration Options</h3>
<p>The following kernel configuration options (see config(8)) can be used to control the <code>vga</code> driver. These options provide compatibility with certain VGA cards.</p>
<dl> 
<dt><code>VGA_ALT_SEQACCESS</code></dt> 
<dd>You may want to try this option if the mouse pointer is not drawn correctly or the font does not seem to be loaded properly on the VGA card. However, it may cause flicker on some systems.</dd> 
<dt><code>VGA_SLOW_IOACCESS</code></dt> 
<dd>Older VGA cards may require this option for proper operation. It makes the driver perform byte-wide I/O to VGA registers and slow down a little.</dd> 
<dt><code>VGA_WIDTH90</code></dt> 
<dd>This option enables 90 column modes: 90x25, 90x30, 90x43, 90x50, 90x60. These modes are not always supported by the video card and the display. It is highly likely that LCD display cannot work with these modes.</dd>
</dl>
<p>The following options add optional features to the driver.</p>
<dl> 
<dt><code>VESA</code></dt> 
<dd>Add VESA BIOS support to the driver. If the VGA card has the VESA BIOS extension 1.2 or later, this option will utilize the VESA BIOS service to switch to high resolution modes.</dd> 
<dt><code>VESA_DEBUG=N</code></dt> 
<dd>Set the VESA support debug level to <var>N</var>. The default value is zero, which suppresses all debugging output.</dd>
</dl>
<p>The following options will remove some features from the <code>vga</code> driver and save kernel memory.</p>
<dl> 
<dt><code>VGA_NO_FONT_LOADING</code></dt> 
<dd>The <code>vga</code> driver can load software font to EGA and VGA cards. This option removes this feature. Note that if you use this option and still wish to use the mouse on the console then you must also use the <code>SC_ALT_MOUSE_IMAGE</code> option. See syscons(4).</dd> 
<dt><code>VGA_NO_MODE_CHANGE</code></dt> 
<dd>This option prevents the driver from changing video modes.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Your kernel configuration should normally have:</p>

<p><code>device vga</code></p>
<p>And you need the following line in /boot/device.hints.</p>

<p><code>hint.vga.0.at=&quot;isa&quot;</code></p>
<p>The following lines should be included in the kernel configuration file in order to enable the VESA BIOS Extension support.</p>

<p><code>options VESA</code></p>
<p><code>device vga</code></p>
<p>If you do not want VESA support included in the kernel, but want to use occasionally, do not add the <code>VESA</code> option. And load the <code>vesa</code> module as desired:</p>

<p><code>kldload vesa</code></p> <h2>SEE ALSO</h2>
<p>vgl(3), syscons(4), config(8), kldload(8), kldunload(8)</p> <h2>STANDARDS</h2>
<p><cite>Video Electronics Standards Association, VESA BIOS Extension (VBE).</cite></p> <h2>HISTORY</h2>
<p>The <code>vga</code> driver first appeared in FreeBSD 3.1.</p> <h2>AUTHORS</h2>
<p>The <code>vga</code> driver was written by Søren Schmidt &lt;<a href="mailto:sos@FreeBSD.org">sos@FreeBSD.org</a>&gt; and Kazutaka Yokota &lt;<a href="mailto:yokota@FreeBSD.org">yokota@FreeBSD.org</a>&gt;. This manual page was written by Kazutaka Yokota.</p>
