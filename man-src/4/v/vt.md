---
title: "vt(4)"
name: "vt"
section: "4"
letter: "v"
url: "/docs/linux/man/4-vt/"
description: "vt – virtual terminal console driver"
---

<p><code>vt</code> – virtual terminal console driver</p> <h2>SYNOPSIS</h2>
<p>options TERMINAL_KERN_ATTR=_attribute_ options TERMINAL_NORM_ATTR=_attribute_ options VT_MAXWINDOWS=N options VT_ALT_TO_ESC_HACK=1 options VT_TWOBUTTON_MOUSE options VT_FB_MAX_WIDTH=X options VT_FB_MAX_HEIGHT=Y options SC_NO_CUTPASTE device vt</p><p>In <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5): hw.vga.textmode=1 hw.vga.acpi_ignore_no_vga=1 kern.vty=vt kern.vt.color.&lt;colornum&gt;.rgb="&lt;colorspec&gt;" kern.vt.fb.default_mode="&lt;X&gt;x&lt;Y&gt;" kern.vt.fb.modes.&lt;connector&gt;="&lt;X&gt;x&lt;Y&gt;"</p><p>In <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) or <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5): kern.vt.kbd_halt=1 kern.vt.kbd_poweroff=1 kern.vt.kbd_reboot=1 kern.vt.kbd_debug=1 kern.vt.kbd_panic=0 kern.vt.enable_bell=1</p><h2>DESCRIPTION</h2>
<p>The <code>vt</code> device provides multiple virtual terminals with an extensive feature set:</p>
<ul> <li>Unicode UTF-8 text with double-width characters.</li> <li>Large font maps in graphics mode, including support for Asian character sets.</li> <li>Graphics-mode consoles.</li> <li>Integration with KMS (Kernel Mode Setting) video drivers for switching between the <i>X Window System</i> and virtual terminals.</li>
</ul> <h3>Virtual Terminals</h3>
<p>Multiple virtual terminals are provided on a single computer. Up to sixteen virtual terminals can be defined. A single virtual terminal is connected to the screen and keyboard at a time. Key combinations are used to select a virtual terminal. Alt-F1 through Alt-F12 correspond to the first twelve virtual terminals. If more than twelve virtual terminals are created, Shift-Alt-F1 through Shift-Alt-F4 are used to switch to the additional terminals.</p> <h3>Copying and Pasting Text with a Mouse</h3>
<p>Copying and pasting text from the screen with a mouse is supported. Press and hold down mouse button 1, usually the left button, while moving the mouse to select text. Selected text is highlighted with reversed foreground and background colors. To select more text after releasing mouse button 1, press mouse button 3, usually the right button. To paste text that has been selected, press mouse button 2, usually the middle button. The text is entered as if it were typed at the keyboard. The <code>VT_TWOBUTTON_MOUSE</code> kernel option can be used with mice that only have two buttons. Setting this option makes the second mouse button into the paste button. See moused(8) for more information.</p> <h3>Scrolling Back</h3>
<p>Output that has scrolled off the screen can be reviewed by pressing the Scroll Lock key, then scrolling up and down with the arrow keys. The Page Up and Page Down keys scroll up or down a full screen at a time. The Home and End keys jump to the beginning or end of the scrollback buffer. When finished reviewing, press the Scroll Lock key again to return to normal use.</p> <h2>DRIVER CONFIGURATION</h2> <h3>Kernel Configuration Options</h3>
<p>These kernel options control the <code>vt</code> driver.</p>
<dl> 
<dt><code>TERMINAL_NORM_ATTR=</code>attribute</dt> <dd style="width: auto;"> </dd> 
<dt><code>TERMINAL_KERN_ATTR=</code>attribute</dt> 
<dd>These options change the default colors used for normal and kernel text. Available colors are defined in <code>&lt;sys/terminal.h&gt;</code>. See EXAMPLES below.</dd> 
<dt><code>VT_MAXWINDOWS=N</code></dt> 
<dd>Set the number of virtual terminals to be created to <var>N</var>. The value defaults to 12.</dd> 
<dt><code>VT_ALT_TO_ESC_HACK=1</code></dt> 
<dd>When the Alt key is held down while pressing another key, send an ESC sequence instead of the Alt key.</dd> 
<dt><code>VT_TWOBUTTON_MOUSE</code></dt> 
<dd>If defined, swap the functions of mouse buttons 2 and 3. In effect, this makes the right-hand mouse button perform a paste. These options are checked in the order shown.</dd> 
<dt><code>SC_NO_CUTPASTE</code></dt> 
<dd>Disable mouse support.</dd> 
<dt>VT_FB_MAX_WIDTH=X</dt> 
<dd>Set the maximum width to <var>X</var>.</dd> 
<dt>VT_FB_MAX_HEIGHT=Y</dt> 
<dd>Set the maximum height to <var>Y</var>.</dd>
</dl> <h2>BACKWARDS COMPATIBILITY</h2>
<p>Several options are provided for compatibility with the previous console device, sc(4). These options will be removed in a future FreeBSD version.</p>
<table> <tr> <td><b>vt Option Name</b></td> <td><b>sc Option Name</b></td> </tr> <tr> <td><code>TERMINAL_KERN_ATTR</code></td> <td><code>SC_KERNEL_CONS_ATTR</code></td> </tr> <tr> <td><code>TERMINAL_NORM_ATTR</code></td> <td><code>SC_NORM_ATTR</code></td> </tr> <tr> <td><code>VT_TWOBUTTON_MOUSE</code></td> <td><code>SC_TWOBUTTON_MOUSE</code></td> </tr> <tr> <td><code>VT_MAXWINDOWS</code></td> <td><code>MAXCONS</code></td> </tr> <tr> <td>none</td> <td><code>SC_NO_CUTPASTE</code></td> </tr>
</table> <h2>START-UP OPERATION WITH X86 BIOS SYSTEMS</h2>
<p>The computer BIOS starts in text mode, and the FreeBSD loader(8) runs, loading the kernel. If <var>hw.vga.textmode</var> is set, the system remains in text mode. Otherwise, <code>vt</code> switches to 640x480x16 VGA mode using <code>vt_vga</code>. If a KMS (Kernel Mode Setting) video driver is available, the display is switched to high resolution and the KMS driver takes over. When a KMS driver is not available, <code>vt_vga</code> remains active.</p> <h2>LOADER TUNABLES</h2>
<p>These settings can be entered at the loader(8) prompt or in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.vga.textmode</var></dt> 
<dd>Set to 1 to use virtual terminals in text mode instead of graphics mode. Features that require graphics mode, like loadable fonts, will be disabled.</dd> 
<dt><var>hw.vga.acpi_ignore_no_vga</var></dt> 
<dd>Set to 1 to force the usage of the VGA driver regardless of whether ACPI IAPC_BOOT_ARCH signals no VGA support. Can be used to workaround firmware bugs in the ACPI tables.</dd> 
<dt><var>kern.vty</var></dt> 
<dd>Set this value to ‘<code>vt</code>’ or ‘<code>sc</code>’ to choose a specific system console, overriding the default. The GENERIC kernel uses <code>vt</code> when this value is not set.</dd> 
<dt><var>kern.vt.color.</var><var>colornum</var><var>.rgb</var></dt> 
<dd>Set this value to override default palette entry for color colornum which should be in a range from 0 to 15 inclusive. The value should be either a comma-separated triplet of red, green, and blue values in a range from 0 to 255 or HTML-like hex triplet. See EXAMPLES below.</dd> 
<dt><var>kern.vt.fb.default_mode</var></dt> 
<dd>Set this value to a graphic mode to override the default mode picked by the <code>vt</code> backend. The mode is applied to all output connectors. This is currently only supported by the <code>vt_fb</code> backend when it is paired with a KMS video driver.</dd> 
<dt><var>kern.vt.fb.modes.</var>connector_name</dt> 
<dd>Set this value to a graphic mode to override the default mode picked by the <code>vt</code> backend. This mode is applied to the output connector connector_name only. It has precedence over <var>kern.vt.fb.default_mode</var>. The names of available connector names can be found in dmesg(8) after loading the KMS driver. It will contain a list of connectors and their associated tunables. This is currently only supported by the <code>vt_fb</code> backend when it is paired with a KMS video driver.</dd>
</dl> <h2>KEYBOARD SYSCTL TUNABLES</h2>
<p>These settings control whether certain special key combinations are enabled or ignored. The specific key combinations can be configured by using a keymap(5) file.</p>
<p>These settings can be entered at the loader(8) prompt or in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) and can also be changed at runtime with the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) command.</p>
<dl> 
<dt><var>kern.vt.kbd_halt</var></dt> 
<dd>Enable halt keyboard combination.</dd> 
<dt><var>kern.vt.kbd_poweroff</var></dt> 
<dd>Enable power off key combination.</dd> 
<dt><var>kern.vt.kbd_reboot</var></dt> 
<dd>Enable reboot key combination, usually Ctrl+Alt+Del.</dd> 
<dt><var>kern.vt.kbd_debug</var></dt> 
<dd>Enable debug request key combination, usually Ctrl+Alt+Esc.</dd> 
<dt><var>kern.vt.kbd_panic</var></dt> 
<dd>Enable panic key combination.</dd>
</dl> <h2>OTHER SYSCTL TUNABLES</h2>
<p>These settings can be entered at the loader(8) prompt, set in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5), or changed at runtime with <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</p>
<dl> 
<dt><var>kern.vt.enable_bell</var></dt> 
<dd>Enable the terminal bell.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/console</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/consolectl</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/ttyv*</dt> 
<dd>virtual terminals</dd> 
<dt>/etc/ttys</dt> 
<dd>terminal initialization information</dd> 
<dt>/usr/share/vt/fonts/*.fnt</dt> 
<dd>console fonts</dd> 
<dt>/usr/share/vt/keymaps/*.kbd</dt> 
<dd>keyboard layouts</dd>
</dl> <h2>EXAMPLES</h2>
<p>This example changes the default color of normal text to green on a black background, or black on a green background when reversed. Note that white space cannot be used inside the attribute string because of the current implementation of config(8).</p>

<p><code>options TERMINAL_NORM_ATTR=(FG_GREEN|BG_BLACK)</code></p>
<p>This line changes the default color of kernel messages to be bright red on a black background, or black on a bright red background when reversed.</p>

<p><code>options TERMINAL_KERN_ATTR=(FG_LIGHTRED|BG_BLACK)</code></p>
<p>To set a 1024x768 mode on all output connectors, put the following line in /boot/loader.conf:</p>

<p><code>kern.vt.fb.default_mode=&quot;1024x768&quot;</code></p>
<p>To set a 800x600 only on a laptop builtin screen, use the following line instead:</p>

<p><code>kern.vt.fb.modes.LVDS-1=&quot;800x600&quot;</code></p>
<p>The connector name was found in dmesg(8):</p>

<p><code>info: [drm] Connector LVDS-1: get mode from tunables:</code></p>
<p><code>info: [drm] - kern.vt.fb.modes.LVDS-1</code></p>
<p><code>info: [drm] - kern.vt.fb.default_mode</code></p>
<p>To set black and white colors of console palette</p>

<p><code>kern.vt.color.0.rgb=&quot;10,10,10&quot;</code></p>
<p><code>kern.vt.color.15.rgb=&quot;#f0f0f0&quot;</code></p> <h2>SEE ALSO</h2>
<p>kbdcontrol(1), <a href="/docs/linux/man/1-login/">login</a>(1), vidcontrol(1), atkbd(4), atkbdc(4), kbdmux(4), keyboard(4), screen(4), splash(4), syscons(4), ukbd(4), kbdmap(5), rc.conf(5), ttys(5), config(8), <a href="/docs/linux/man/8-getty/">getty</a>(8), kldload(8), moused(8), vtfontcvt(8)</p> <h2>HISTORY</h2>
<p>The <code>vt</code> driver first appeared in FreeBSD 9.3.</p> <h2>AUTHORS</h2>
<p>The <code>vt</code> device driver was developed by Ed Schouten &lt;<a href="mailto:ed@FreeBSD.org">ed@FreeBSD.org</a>&gt;, Ed Maste &lt;<a href="mailto:emaste@FreeBSD.org">emaste@FreeBSD.org</a>&gt;, and Aleksandr Rybalko &lt;<a href="mailto:ray@FreeBSD.org">ray@FreeBSD.org</a>&gt;, with sponsorship provided by the FreeBSD Foundation. This manual page was written by Warren Block &lt;<a href="mailto:wblock@FreeBSD.org">wblock@FreeBSD.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>Paste buffer size is limited by the system value {<code>MAX_INPUT</code>}, the number of bytes that can be stored in the terminal input queue, usually 1024 bytes (see termios(4)).</p>
