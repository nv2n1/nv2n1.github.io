---
title: "screensaver(4)"
name: "screensaver"
section: "4"
letter: "s"
url: "/docs/linux/man/4-screensaver/"
description: "splash – splash screen / screen saver interface"
---

<p><code>splash</code> – splash screen / screen saver interface</p> <h2>SYNOPSIS</h2>
<pre><code>device splash</code></pre><h2>DESCRIPTION</h2>
<p>The <code>splash</code> pseudo device driver adds support for the splash screen and screen savers to the kernel. This driver is required if the splash bitmap image is to be loaded or any screen saver is to be used.</p> <h3>Splash screen</h3>
<p>You can load and display an arbitrary bitmap image file as a welcome banner on the screen when the system is about to start. This image will remain on the screen during kernel initialization process until the login prompt appears on the screen or until a screen saver is loaded and initialized. The image will also disappear if you hit any key, although this may not work immediately if the kernel is still probing devices.</p>
<p>If you specify the <code>-c</code> or <code>-v</code> boot option when loading the kernel, the splash image will not appear. However, it is still loaded and can be used as a screen saver later: see below.</p>
<p>In order to display the bitmap, the bitmap file itself and the matching splash image decoder module must be loaded by the boot loader. Currently the following decoder modules are available:</p>

<dl> 
<dt>splash_bmp.ko</dt> 
<dd>Windows BMP file decoder. While the BMP file format allows images of various color depths, this decoder currently only handles 256 color bitmaps. Bitmaps of other color depths will not be displayed.</dd> 
<dt>splash_pcx.ko</dt> 
<dd>ZSoft PCX decoder. This decoder currently only supports version 5 8-bpp single-plane images.</dd> 
<dt>splash_txt.ko</dt> 
<dd>TheDraw binary ASCII drawing file decoder. Displays a text-mode 80x25 ASCII drawing, such as that produced by the Binary save format in TheDraw. This format consists of a sequence of two byte pairs representing the 80x25 display, where the first byte is the ASCII character to draw and the second byte indicates the colors/attributes to use when drawing the character.</dd>
</dl>
<p>The EXAMPLES section illustrates how to set up the splash screen.</p>
<p>If the standard VGA video mode is used, the size of the bitmap must be 320x200 or less. If you enable the VESA mode support in the kernel, either by statically linking the VESA module or by loading the VESA module (see vga(4)), you can load bitmaps up to a resolution of 1024x768, depending on the VESA BIOS and the amount of video memory on the video card.</p> <h3>Screen saver</h3>
<p>The screen saver will activate when the system is considered idle: i.e. when the user has not typed a key or moved the mouse for a specified period of time. As the screen saver is an optional module, it must be explicitly loaded into memory. Currently the following screen saver modules are available:</p>

<dl> 
<dt>blank_saver.ko</dt> 
<dd>This screen saver simply blanks the screen.</dd> 
<dt>beastie_saver.ko</dt> 
<dd>Animated graphical BSD Daemon.</dd> 
<dt>daemon_saver.ko</dt> 
<dd>Animated BSD Daemon screen saver.</dd> 
<dt>dragon_saver.ko</dt> 
<dd>Draws a random dragon curve.</dd> 
<dt>fade_saver.ko</dt> 
<dd>The screen will gradually fade away.</dd> 
<dt>fire_saver.ko</dt> 
<dd>A fire which becomes higher as load increases.</dd> 
<dt>green_saver.ko</dt> 
<dd>The screen will be blanked, similar to blank_saver.ko. If the monitor and the video card's BIOS support it the screen will also be powered off.</dd> 
<dt>logo_saver.ko</dt> 
<dd>Animated graphical FreeBSD logo.</dd> 
<dt>plasma_saver.ko</dt> 
<dd>Draws an animated interference pattern.</dd> 
<dt>rain_saver.ko</dt> 
<dd>Draws a shower on the screen.</dd> 
<dt>snake_saver.ko</dt> 
<dd>Draws a snake of string.</dd> 
<dt>star_saver.ko</dt> 
<dd>Twinkling stars.</dd> 
<dt>warp_saver.ko</dt> 
<dd>Streaking stars.</dd>
</dl>
<p>Screen saver modules can be loaded using kldload(8):</p>

<p><code>kldload logo_saver</code></p>
<p>The timeout value in seconds can be specified as follows:</p>

<p><code>vidcontrol -t N</code></p>
<p>Alternatively, you can set the <var>saver</var> variable in the /etc/rc.conf to the screen saver of your choice and the timeout value to the <var>blanktime</var> variable so that the screen saver is automatically loaded and the timeout value is set when the system starts.</p>
<p>The screen saver may be instantly activated by hitting the <var>saver</var> key: the defaults are <i>Shift-Pause</i> on the AT enhanced keyboard and <i>Shift-Ctrl-NumLock/Pause</i> on the AT 84 keyboard. You can change the <var>saver</var> key by modifying the keymap (see kbdcontrol(1), keymap(5)), and assign the <var>saver</var> function to a key of your preference.</p>
<p>The screen saver will not run if the screen is not in text mode.</p> <h3>Splash screen as a screen saver</h3>
<p>If you load a splash image but do not load a screen saver, you can continue using the splash module as a screen saver. The screen blanking interval can be specified as described in the Screen saver section above.</p> <h2>FILES</h2>
<dl> 
<dt>/boot/defaults/loader.conf</dt> 
<dd>boot loader configuration defaults</dd> 
<dt>/etc/rc.conf</dt> 
<dd>system configuration information</dd> 
<dt>/boot/kernel/splash_*.ko</dt> 
<dd>splash image decoder modules</dd> 
<dt>/boot/kernel/*_saver.ko</dt> 
<dd>screen saver modules</dd> 
<dt>/boot/kernel/vesa.ko</dt> 
<dd>the VESA support module</dd>
</dl> <h2>EXAMPLES</h2>
<p>In order to load the splash screen or the screen saver, you must have the following line in the kernel configuration file.</p>

<p><code>device splash</code></p>
<p>Next, edit /boot/loader.conf (see <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5)) and include the following lines:</p> <pre>splash_bmp_load=&quot;YES&quot;
bitmap_load=&quot;YES&quot;
bitmap_name=&quot;/boot/chuck.bmp&quot;</pre> <p>In the above example, the file /boot/chuck.bmp is loaded. In the following example, the VESA module is loaded so that a bitmap file which cannot be displayed in standard VGA modes may be shown using one of the VESA video modes.</p> <pre>splash_pcx_load=&quot;YES&quot;
vesa_load=&quot;YES&quot;
bitmap_load=&quot;YES&quot;
bitmap_name=&quot;/boot/chuck.pcx&quot;</pre> <p>If the VESA support is statically linked to the kernel, it is not necessary to load the VESA module. Just load the bitmap file and the splash decoder module as in the first example above.</p>
<p>To load a binary ASCII drawing and display this while booting, include the following into your /boot/loader.conf:</p> <pre>splash_txt_load=&quot;YES&quot;
bitmap_load=&quot;YES&quot;
bitmap_name=&quot;/boot/splash.bin&quot;</pre> <h2>SEE ALSO</h2>
<p>vidcontrol(1), syscons(4), vga(4), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5), rc.conf(5), kldload(8), kldunload(8)</p> <h2>HISTORY</h2>
<p>The <code>splash</code> driver first appeared in FreeBSD 3.1.</p> <h2>AUTHORS</h2>
<p>The <code>splash</code> driver and this manual page were written by Kazutaka Yokota &lt;<a href="mailto:yokota@FreeBSD.org">yokota@FreeBSD.org</a>&gt;. The splash_bmp module was written by Michael Smith &lt;<a href="mailto:msmith@FreeBSD.org">msmith@FreeBSD.org</a>&gt; and Kazutaka Yokota. The splash_pcx module was written by Dag-Erling Smørgrav &lt;<a href="mailto:des@FreeBSD.org">des@FreeBSD.org</a>&gt; based on the splash_bmp code. The splash_txt module was written by Antony Mawer &lt;<a href="mailto:antony@mawer.org">antony@mawer.org</a>&gt; based on the splash_bmp code, with some additional inspiration from the daemon_saver code. The logo_saver, plasma_saver, rain_saver and warp_saver modules were written by Dag-Erling Smørgrav &lt;<a href="mailto:des@FreeBSD.org">des@FreeBSD.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>Both the splash screen and the screen saver work with syscons(4) only.</p> <h2>BUGS</h2>
<p>If you load a screen saver while another screen saver has already been loaded, the first screen saver will not be automatically unloaded and will remain in memory, wasting kernel memory space.</p>
