---
title: "syscons(4)"
name: "syscons"
section: "4"
letter: "s"
url: "/docs/linux/man/4-syscons/"
description: "syscons, sc – the console driver"
---

<p><code>syscons</code>, <code>sc</code> – the console driver</p> <h2>SYNOPSIS</h2>
<p>options MAXCONS=N options SC_ALT_MOUSE_IMAGE options SC_CUT_SEPCHARS=_characters_ options SC_CUT_SPACES2TABS options SC_DISABLE_KDBKEY options SC_DISABLE_REBOOT options SC_HISTORY_SIZE=N options SC_MOUSE_CHAR=C options SC_NO_CUTPASTE options SC_NO_FONT_LOADING options SC_NO_HISTORY options SC_NO_PALETTE_LOADING options SC_NO_SUSPEND_VTYSWITCH options SC_NO_SYSMOUSE options SC_PIXEL_MODE options SC_TWOBUTTON_MOUSE options SC_NORM_ATTR=_attribute_ options SC_NORM_REV_ATTR=_attribute_ options SC_KERNEL_CONS_ATTR=_attribute_ options SC_KERNEL_CONS_ATTRS=_attributes_ options SC_KERNEL_CONS_REV_ATTR=_attribute_ options SC_DFLT_FONT makeoptions SC_DFLT_FONT=_font_name_ device sc</p><p>In /boot/device.hints: hint.sc.0.at="isa" hint.sc.0.vesa_mode=0x103</p><p>In /boot/loader.conf: kern.vty=sc</p><h2>DESCRIPTION</h2>
<p>The <code>syscons</code> driver provides multiple virtual terminals. It resembles the SCO color console driver.</p>
<p>The <code>syscons</code> driver is implemented on top of the keyboard driver (atkbd(4)) and the video card driver (vga(4)) and so requires both of them to be configured in the system.</p>
<p>There can be only one <code>syscons</code> device defined in the system.</p> <h3>Virtual Terminals</h3>
<p>The <code>syscons</code> driver provides multiple virtual terminals which appear as if they were separate terminals. One virtual terminal is considered current and exclusively occupies the screen and the keyboard; the other virtual terminals are placed in the background.</p>
<p>In order to use virtual terminals, they must be individually marked ``on'' in /etc/ttys so that <a href="/docs/linux/man/8-getty/">getty</a>(8) will recognize them to be active and run <a href="/docs/linux/man/1-login/">login</a>(1) to let the user log in to the system. By default, only the first eight virtual terminals are activated in /etc/ttys.</p>
<p>You press the <code>Alt</code> key and a switch key to switch between virtual terminals. The following table summarizes the correspondence between the switch key and the virtual terminal.</p> <pre>Alt-F1   ttyv0      Alt-F7   ttyv6      Shift-Alt-F1   ttyva
Alt-F2   ttyv1      Alt-F8   ttyv7      Shift-Alt-F2   ttyvb
Alt-F3   ttyv2      Alt-F9   ttyv8      Shift-Alt-F3   ttyvc
Alt-F4   ttyv3      Alt-F10  ttyv9      Shift-Alt-F4   ttyvd
Alt-F5   ttyv4      Alt-F11  ttyva      Shift-Alt-F5   ttyve
Alt-F6   ttyv5      Alt-F12  ttyvb      Shift-Alt-F6   ttyvf</pre> <p>You can also use the ``nscr'' key (usually the <code>PrintScreen</code> key on the AT Enhanced keyboard) to cycle available virtual terminals.</p>
<p>The default number of available virtual terminals is 16. This can be changed with the kernel configuration option <code>MAXCONS</code> (see below).</p>
<p>Note that the X server usually requires a virtual terminal for display purposes, so at least one terminal must be left unused by <a href="/docs/linux/man/8-getty/">getty</a>(8) so that it can be used by the X server.</p> <h3>Key Definitions and Function Key Strings</h3>
<p>The <code>syscons</code> driver, in conjunction with the keyboard driver, allows the user to change key definitions and function key strings. The kbdcontrol(1) command will load a key definition file (known as ``keymap'' file), dump the current keymap, and assign a string to a function key. See keyboard(4) and kbdmap(5) for the keymap file.</p>
<p>You may want to set the <var>keymap</var> variable in /etc/rc.conf.local to the desired keymap file so that it will be automatically loaded when the system starts up.</p> <h3>Software Font</h3>
<p>For most modern video cards, e.g., VGA, the <code>syscons</code> driver and the video card driver allow the user to change the font used on the screen. The vidcontrol(1) command can be used to load a font file from /usr/share/syscons/fonts.</p>
<p>The font comes in various sizes: 8x8, 8x14 and 8x16. The 8x16 font is typically used for the VGA card in the 80-column-by-25-line mode. Other video modes may require different font sizes. It is better to always load all three sizes of the same font.</p>
<p>You may set <var>font8x8</var>, <var>font8x14</var> and <var>font8x16</var> variables in /etc/rc.conf to the desired font files so that they will be automatically loaded when the system starts up.</p>
<p>Optionally you can specify a particular font file as the default. See the <code>SC_DFLT_FONT</code> option below.</p> <h3>Screen Map</h3>
<p>If your video card does not support software fonts, you may still be able to achieve a similar effect by re-mapping the font built into your video card. Use vidcontrol(1) to load a screen map file which defines the mapping between character codes.</p> <h3>Mouse Support and Copy-and-Paste</h3>
<p>You can use your mouse to copy text on the screen and paste it as if it was typed by hand. You must be running the mouse daemon moused(8) and enable the mouse cursor in the virtual terminal via vidcontrol(1).</p>
<p>Pressing mouse button 1 (usually the left button) will start selection. Releasing button 1 will end the selection process. The selected text will be marked by inverting foreground and background colors. You can press button 3 (usually the right button) to extend the selected region. The selected text is placed in the copy buffer and can be pasted at the cursor position by pressing button 2 (usually the middle button) as many times as you like.</p>
<p>If your mouse has only two buttons, you may want to use the <code>SC_TWOBUTTON_MOUSE</code> option below to make the right button to paste the text. Alternatively you can make the mouse daemon emulate the middle button. See the man page for moused(8) for more details.</p> <h3>Back Scrolling</h3>
<p>The <code>syscons</code> driver allows the user to browse the output which has ``scrolled off'' the top of the screen.</p>
<p>Press the ``slock'' key (usually <code>ScrllLock</code> / <code>Scroll Lock</code> or <code>Pause</code> on many keyboards) and the terminal is in the ``scrollback'' mode. It is indicated by the <code>Scroll Lock</code> LED. Use the arrow keys, the <code>Page Up/Down</code> keys and the <code>Home/End</code> keys to scroll buffered terminal output. Press the ``slock'' key again to get back to the normal terminal mode.</p>
<p>The size of the scrollback buffer can be set by the <code>SC_HISTORY_SIZE</code> option described below.</p> <h3>Screen Saver</h3>
<p>The <code>syscons</code> driver can be made to put up the screen saver if the current virtual terminal is idle, that is, the user is not typing on the keyboard nor moving the mouse. See splash(4) and vidcontrol(1) for more details.</p> <h2>DRIVER CONFIGURATION</h2> <h3>Kernel Configuration Options</h3>
<p>The following kernel configuration options control the <code>syscons</code> driver.</p>
<dl> 
<dt><code>MAXCONS=N</code></dt> 
<dd>This option sets the number of virtual terminals to <var>N</var>. The default value is 16.</dd> 
<dt><code>SC_ALT_MOUSE_IMAGE</code></dt> 
<dd>This option selects the alternative way of displaying the mouse cursor in the virtual terminal. It may be expensive for some video cards to draw the arrow-shaped cursor, and you may want to try this option. However, the appearance of the alternative mouse cursor may not be very appealing. Note that if you use the <code>SC_NO_FONT_LOADING</code> option then you must also use this option if you wish to be able to use the mouse.</dd> 
<dt><code>SC_CUT_SEPCHARS=_characters_</code></dt> 
<dd>This options specifies characters that will be looked for when the driver searches for words boundaries when doing cut operation. By default, its value is &quot;<code>\x20</code>&quot; — a space character.</dd> 
<dt><code>SC_CUT_SPACES2TABS</code></dt> 
<dd>This options instructs the driver to convert leading spaces into tabs when copying data into cut buffer. This might be useful to preserve indentation when copying tab-indented text.</dd> 
<dt><code>SC_DISABLE_KDBKEY</code></dt> 
<dd>This option disables the ``debug'' key combination (by default, it is <code>Alt-Esc</code>, or <code>Ctl-PrintScreen</code>). It will prevent users from entering the kernel debugger (KDB) by pressing the key combination. KDB will still be invoked when the kernel panics or hits a break point if it is included in the kernel. If this option is not defined, this behavior may be controlled at runtime by the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable <var>hw.syscons.kbd_debug</var>.</dd> 
<dt><code>SC_DISABLE_REBOOT</code></dt> 
<dd>This option disables the ``reboot'' key (by default, it is <code>Ctl-Alt-Del</code>), so that the casual user may not accidentally reboot the system. If this option is not defined, this behavior may be controlled at runtime by the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable <var>hw.syscons.kbd_reboot</var>.</dd> 
<dt><code>SC_HISTORY_SIZE=N</code></dt> 
<dd>Sets the size of back scroll buffer to <var>N</var> lines. The default value is 100.</dd> 
<dt><code>SC_MOUSE_CHAR=C</code></dt> 
<dd>Unless the <code>SC_ALT_MOUSE_IMAGE</code> option above is specified, the <code>syscons</code> driver reserves four consecutive character codes in order to display the mouse cursor in the virtual terminals in some systems. This option specifies the first character code to <var>C</var> to be used for this purpose. The default value is 0xd0. A good candidate is 0x03.</dd> 
<dt><code>SC_PIXEL_MODE</code></dt> 
<dd>Adds support for pixel (raster) mode console. This mode is useful on some laptop computers, but less so on most other systems, and it adds substantial amount of code to syscons. If this option is NOT defined, you can reduce the kernel size a lot. See the <code>VESAMODE</code> flag below.</dd> 
<dt><code>SC_TWOBUTTON_MOUSE</code></dt> 
<dd>If you have a two button mouse, you may want to add this option to use the right button of the mouse to paste text. See Mouse Support and Copy-and-Paste above.</dd> 
<dt><code>SC_NORM_ATTR=_attribute_</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>SC_NORM_REV_ATTR=_attribute_</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>SC_KERNEL_CONS_ATTR=_attribute_</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>SC_KERNEL_CONS_ATTRS=_attributes_</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>SC_KERNEL_CONS_REV_ATTR=_attribute_</code></dt> 
<dd>These options will set the default colors. Available colors are defined in <code>&lt;machine/pc/display.h&gt;</code>. See EXAMPLES below. <code>SC_KERNEL_CONS_ATTRS</code> is a character string giving a sequence of attributes in binary format. The sequence will be repeated up to the number of CPUs. Beware that the string must not be null, since the kernel divides by its length.</dd> 
<dt><code>SC_DFLT_FONT</code></dt> 
<dd>This option will specify the default font. Available fonts are: iso, iso2, koi8-r, koi8-u, cp437, cp850, cp865, cp866 and cp866u. 16-line, 14-line and 8-line font data will be compiled in. Without this option, the <code>syscons</code> driver will use whatever font is already loaded in the video card, unless you explicitly load a software font at startup. See EXAMPLES below.</dd> 
<dt><code>SC_NO_SUSPEND_VTYSWITCH</code></dt> 
<dd>This option, which is also available as loader(8) tunable and <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable <var>hw.syscons.sc_no_suspend_vtswitch</var>, disables switching between virtual terminals (graphics &lt;-&gt; text) during suspend/resume (ACPI and APM). Use this option if your system is freezing when you are running X and trying to suspend.</dd>
</dl>
<p>The following options will remove some features from the <code>syscons</code> driver and save kernel memory.</p>
<dl> 
<dt><code>SC_NO_CUTPASTE</code></dt> 
<dd>This option disables ``copy and paste'' operation in virtual terminals.</dd> 
<dt><code>SC_NO_FONT_LOADING</code></dt> 
<dd>The <code>syscons</code> driver can load software fonts on some video cards. This option removes this feature. Note that if you still wish to use the mouse with this option then you must also use the <code>SC_ALT_MOUSE_IMAGE</code> option.</dd> 
<dt><code>SC_NO_HISTORY</code></dt> 
<dd>This option disables back-scrolling in virtual terminals.</dd> 
<dt><code>SC_NO_SYSMOUSE</code></dt> 
<dd>This option removes mouse support in the <code>syscons</code> driver. The mouse daemon moused(8) will fail if this option is defined. This option implies the <code>SC_NO_CUTPASTE</code> option too.</dd>
</dl> <h3>Driver Flags</h3>
<p>The following driver flags can be used to control the <code>syscons</code> driver. Driver flags can be set with the <code>hint.sc.0.flags</code> tunable, either in /boot/device.hints, or else at the loader prompt (see loader(8)).</p>
<dl> 
<dt>0x0080 (VESAMODE)</dt> 
<dd>This option puts the video card in the VESA mode specified by /boot/device.hints variable <var>vesa_mode</var> during kernel initialization. Note that in order for this flag to work, the kernel must be compiled with the <code>SC_PIXEL_MODE</code> option explained above. A list of the available mode can be obtained via vidcontrol(1).</dd> 
<dt>0x0100 (AUTODETECT_KBD)</dt> 
<dd>This option instructs the syscons driver to periodically scan for a keyboard device if it is not currently attached to one. Otherwise, the driver only probes for a keyboard once during bootup.</dd>
</dl> <h3>Loader Tunables</h3>
<p>These settings can be entered at the loader(8) prompt or in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>kern.vty</var></dt> 
<dd>When both <code>syscons</code> and vt(4) have been compiled into the kernel, the one to use for the system console can be selected by setting this variable to ‘<code>sc</code>’ or ‘<code>vt</code>’. The GENERIC kernel uses vt(4) when this value is not set.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/console</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/consolectl</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/ttyv?</dt> 
<dd>virtual terminals</dd> 
<dt>/etc/ttys</dt> 
<dd>terminal initialization information</dd> 
<dt>/usr/share/syscons/fonts/*</dt> 
<dd>font files</dd> 
<dt>/usr/share/syscons/keymaps/*</dt> 
<dd>key map files</dd> 
<dt>/usr/share/syscons/scrmaps/*</dt> 
<dd>screen map files</dd>
</dl> <h2>EXAMPLES</h2>
<p>As the <code>syscons</code> driver requires the keyboard driver and the video card driver, the kernel configuration file should contain the following lines.</p> <pre>device atkbdc
device atkbd
device vga
device sc
device splash</pre> <p>You also need the following lines in /boot/device.hints for these drivers.</p> <pre>hint.atkbdc.0.at=&quot;isa&quot;
hint.atkbdc.0.port=&quot;0x060&quot;
hint.atkbd.0.at=&quot;atkbdc&quot;
hint.atkbd.0.irq=&quot;1&quot;
hint.vga.0.at=&quot;isa&quot;
hint.sc.0.at=&quot;isa&quot;</pre> <p>If you do not intend to load the splash image or use the screen saver, the last line is not necessary, and can be omitted.</p>
<p>Note that the keyboard controller driver <code>atkbdc</code> is required by the keyboard driver <code>atkbd</code>.</p>
<p>The following lines will set the default colors. The normal text will be green on black background. The reversed text will be yellow on green background. Note that you cannot put any white space inside the quoted string, because of the current implementation of config(8).</p>

<p><code>options SC_NORM_ATTR=(FG_GREEN|BG_BLACK)</code></p>
<p><code>options SC_NORM_REV_ATTR=(FG_YELLOW|BG_GREEN)</code></p>
<p>The following lines will set the default colors of the kernel message. The kernel message will be printed bright red on black background. The reversed message will be black on red background.</p>

<p><code>options SC_KERNEL_CONS_ATTR=(FG_LIGHTRED|BG_BLACK)</code></p>
<p><code>options SC_KERNEL_CONS_REV_ATTR=(FG_BLACK|BG_RED)</code></p>
<p>Provided <code>SC_KERNEL_CONS_ATTR</code> is not set, or is set to its default of bright white on black, the following line will set 4 red-ish colors for printing kernel messages in colors depending on the CPU.</p>

<p><code>options SC_KERNEL_CONS_ATTRS=\&quot;\x0c\x04\x40\x0e\&quot;</code></p>
<p>The default scheme is probably better for up to 8 CPUs. Use a long string to get unique colors for more than 8 CPUs.</p>
<p>To turn off all per-CPU coloring of kernel messages, set SC_KERNEL_CONS_ATTR to a non-default value, or use the default in a pattern of length 1.</p>

<p><code>options SC_KERNEL_CONS_ATTRS=\&quot;\x0f\&quot;</code></p>
<p>The following example adds the font files cp850-8x16.fnt, cp850-8x14.font and cp850-8x8.font to the kernel.</p>

<p><code>options SC_DFLT_FONT</code></p>
<p><code>makeoptions SC_DFLT_FONT=cp850</code></p>
<p><code>device sc</code></p> <h2>SEE ALSO</h2>
<p>kbdcontrol(1), <a href="/docs/linux/man/1-login/">login</a>(1), vidcontrol(1), atkbd(4), atkbdc(4), keyboard(4), screen(4), splash(4), ukbd(4), vga(4), vt(4), kbdmap(5), rc.conf(5), ttys(5), config(8), <a href="/docs/linux/man/8-getty/">getty</a>(8), kldload(8), moused(8)</p> <h2>HISTORY</h2>
<p>The <code>syscons</code> driver first appeared in FreeBSD 1.0.</p> <h2>AUTHORS</h2>
<p>The <code>syscons</code> driver was written by Søren Schmidt &lt;<a href="mailto:sos@FreeBSD.org">sos@FreeBSD.org</a>&gt;. This manual page was written by Kazutaka Yokota &lt;<a href="mailto:yokota@FreeBSD.org">yokota@FreeBSD.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>The amount of data that is possible to insert from the cut buffer is limited by the {<code>MAX_INPUT</code>}, a system limit on the number of bytes that may be stored in the terminal input queue - usually 1024 bytes (see termios(4)).</p> <h2>BUGS</h2>
<p>This manual page is incomplete and urgently needs revision.</p>
