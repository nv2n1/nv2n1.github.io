---
title: "xiterm+thai(1)"
name: "xiterm-thai"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xiterm-thai/"
description: "xiterm+thai – VT102 emulator for the X window system with Thai support"
---

<p>xiterm+thai – VT102 emulator for the X window system with Thai support</p> <h2>SYNOPSIS</h2>
<pre><code>xiterm+thai [options] [-e command [args]]</code></pre><h2>DESCRIPTION</h2>
<p><b>xiterm+thai</b> — version <b>1.10</b> — is a color vt102 terminal emulator intended as an <i><a href="/docs/linux/man/1-xterm/">xterm</a></i>(1) replacement for users who do not require features such as Tektronix 4014 emulation and toolkit-style configurability. As a result, <b>xiterm+thai</b> uses much less swap space — a significant advantage on a machine serving many X sessions.</p> <h2>OPTIONS</h2>
<p>The <b>xiterm+thai</b> options (mostly a subset of <i>xterm</i>'s) are listed below. In keeping with the smaller-is-better philosophy, options may be eliminated or default values chosen at compile-time, so options and defaults listed may not accurately reflect the version installed on your system.</p>
<p>Note that <b>xiterm+thai</b> permits the resource name to be used as a long-option (--/++ option) so the potential command-line options are far greater than those listed. <br/> For example: `xiterm+thai --loginShell --color1 Orange'.</p>
<dl> 
<dt><b>-help</b>,<b>--help</b></dt> 
<dd>Print out a message describing available options.</dd> 
<dt><b>-display</b><i> displayname</i></dt> 
<dd>Attempt to open a window on the named X display (<b>-d</b> still respected). In the absence of this option, the display specified by the <b>DISPLAY</b> environment variable is used.</dd> 
<dt><b>-geometry</b><i> geom</i></dt> 
<dd>Window geometry (<b>-g</b> still respected); resource <b>geometry</b>.</dd> 
<dt><b>-rv</b>|+<b>rv</b></dt> 
<dd>Turn on/off simulated reverse video; resource <b>reverseVideo</b>.</dd> 
<dt><b>-bg</b><i> color</i></dt> 
<dd>Window background color; resource <b>background</b>.</dd> 
<dt><b>-fg</b><i> color</i></dt> 
<dd>Window foreground color; resource <b>foreground</b>.</dd> 
<dt><b>-pixmap:</b><i> file[;geom]</i></dt> 
<dd>Specify XPM file for the background and also optionally specify its scaling with a geometry string; resource <b>backgroundPixmap</b>.</dd> 
<dt><b>-cr</b><i> color</i></dt> 
<dd>The cursor color; resource <b>cursorColor</b>.</dd> 
<dt><b>-fn</b><i> fontname</i></dt> 
<dd>Main normal text font; resource <b>font</b>.</dd> 
<dt><b>-fb</b><i> fontname</i></dt> 
<dd>Main bold text font; resource <b>boldFont</b>.</dd> 
<dt><b>-fk</b><i> fontname</i></dt> 
<dd>Main Kanji font; resource <b>kfont</b>.</dd> 
<dt><b>-km</b><i> mode</i></dt> 
<dd>Kanji encoding mode; <b>eucj</b>: EUC Japanese encoding. <b>sjis</b>: Shift JIS encoding; resource <b>kanji_encoding</b>.</dd> 
<dt><b>-grk</b><i> mode</i></dt> 
<dd>Greek keyboard translation; <b>iso</b>: ISO-8859 mapping. <b>ibm</b>: IBM-437 mapping; resource <b>greek_keyboard</b>.</dd> 
<dt><b>-tspace</b><i> int</i></dt> 
<dd>Space count to trigger compensation for Thai rendering; default is 2; resource <b>thai_space</b>.</dd> 
<dt><b>-tkb</b><i> mode</i></dt> 
<dd>Thai keyboard translation; <b>tis</b>: TIS-820.2538; <b>ket:</b> traditional Ketmanee; default is <b>ket</b>; resource <b>thai_keyboard</b>.</dd> 
<dt><b>-tim</b><i> mode</i></dt> 
<dd>Thai input method (based on XIM); <b>BasicCheck</b>: weak sequence check for character composition; <b>Strict</b>: strong check for orthographic rules; <b>Passthrough</b>: no check; if unset, value described in the <b>XMODIFIERS</b> environment is used; resource <b>thai_im</b>.</dd> 
<dt><b>-name</b><i> name</i></dt> 
<dd>Specify the application name under which resources are to be obtained, rather than the default executable file name. Name should not contain `.' or `*' characters. Also sets the icon and title name.</dd> 
<dt><b>-ls</b>|+<b>ls</b></dt> 
<dd>Start as a login-shell/sub-shell; resource <b>loginShell</b>.</dd> 
<dt><b>-ut</b>|+<b>ut</b></dt> 
<dd>Inhibit/enable writing a utmp entry; resource <b>utmpInhibit</b>.</dd> 
<dt><b>-vb</b>|+<b>vb</b></dt> 
<dd>Turn on/off visual bell on receipt of a bell character; resource <b>visualBell</b>.</dd> 
<dt><b>-sb</b>|+<b>sb</b></dt> 
<dd>Turn on/off scrollbar; resource <b>scrollBar</b>.</dd> 
<dt><b>-iconic</b></dt> 
<dd>Start iconified, if the window manager supports that option.</dd> 
<dt><b>-sl</b><i> number</i></dt> 
<dd>Save <i>number</i> lines in the scrollback buffer; resource <b>saveLines</b>.</dd> 
<dt><b>-e</b> <i>command</i> [<i>arguments</i>]</dt> 
<dd>Run the command with its command-line arguments in the <b>xiterm+thai</b> window. If this option is used, it must be the last on the command-line. If there is no <b>-e</b> option then the default is to run the program specified by the <b>SHELL</b> environment variable or, failing that, <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1).</dd> 
<dt><b>-title</b><i> text</i></dt> 
<dd>Window title (<b>-T</b> still respected); resource <b>title</b>.</dd> 
<dt><b>-n</b><i> text</i></dt> 
<dd>Icon name; resource <b>iconName</b>.</dd> 
<dt><b>-C</b></dt> 
<dd>Capture system console messages.</dd>
</dl> <h2>RESOURCES (available also as long-options)</h2>
<p><b>xiterm+thai</b> accepts application defaults set in XAPPLOADDIR/Xiterm (compile-time defined: usually <b>/usr/lib/X11/app-defaults/Xiterm</b>) and resources set in <b>~/.Xdefaults</b> or <b>~/.Xresources</b>. Note that when reading X resources, <b>xiterm+thai</b> recognizes two class names: <b>XTerm</b> and <b>Xiterm</b>. The class name <b>XTerm</b> allows resources common to both <b>xiterm+thai</b> and <i>xterm</i> to be easily configured, while the class name <b>Xiterm</b> allows resources unique to <b>xiterm+thai</b>, notably colors and key-handling, to be shared between different <b>xiterm+thai</b> configurations. If no resources are specified, suitable defaults will be used. Command-line arguments can be used to override resource settings. The following resources are allowed:</p>
<dl> 
<dt><b>geometry:</b><i> geom</i></dt> 
<dd>Create the window with the specified X window geometry [default 80x24]; option <b>-geometry</b>.</dd> 
<dt><b>background:</b><i> color</i></dt> 
<dd>Use the specified color as the window's background color [default White]; option <b>-bg</b>.</dd> 
<dt><b>foreground:</b><i> color</i></dt> 
<dd>Use the specified color as the window's foreground color [default Black]; option <b>-fg</b>.</dd> 
<dt><b>color</b><i>n</i><b>:</b><i> color</i></dt> 
<dd>Use the specified color for the color value <i>n</i>, where 0-7 corresponds to low-intensity (normal) colors and 8-15 corresponds to high-intensity (bold = bright foreground, blink = bright background) colors. The canonical names are as follows: 0=black, 1=red, 2=green, 3=yellow, 4=blue, 5=magenta, 6=cyan, 7=white, but the actual color names used are listed in the <b>COLORS AND GRAPHICS</b> section.</dd> 
<dt><b>colorBD:</b><i> color</i></dt> 
<dd>Use the specified color to display bold characters when the foreground color is the default.</dd> 
<dt><b>colorUL:</b><i> color</i></dt> 
<dd>Use the specified color to display underlined characters when the foreground color is the default.</dd> 
<dt><b>cursorColor:</b><i> color</i></dt> 
<dd>Use the specified color for the cursor. The default is to use the foreground color; option <b>-cr</b>.</dd> 
<dt><b>cursorColor2:</b><i> color</i></dt> 
<dd>Use the specified color for the color of the cursor text. For this to take effect, <b>cursorColor</b> must also be specified. The default is to use the background color.</dd> 
<dt><b>cursorColorThai:</b><i> color</i></dt> 
<dd>Use the specified color for the cursor while in Thai mode. The default is to use the foreground color.</dd> 
<dt><b>reverseVideo:</b><i> boolean</i></dt> 
<dd><b>True</b>: simulate reverse video by foreground and background colors; option <b>-rv</b>, <b>False</b>: regular screen colors [default]; option +<b>rv</b>. See note in <b>COLORS AND GRAPHICS</b> section.</dd> 
<dt><b>scrollColor:</b><i> color</i></dt> 
<dd>Use the specified color for the scrollbar [default #B2B2B2].</dd> 
<dt><b>backgroundPixmap:</b><i> file[;geom]</i></dt> 
<dd>Use the specified XPM file (note the `.xpm' extension is optional) for the background and also optionally specify its scaling with a geometry string <b>WxH+X+Y</b>, in which <b>W</b>/<b>H</b> specify the horizontal/vertical scale (percent) and <b>X</b>/<b>Y</b> locate the image centre (percent). A scale of 0 displays the image with tiling. A scale of 1 displays the image without any scaling. A scale of 2 to 9 specifies the number of images in that direction. No image will be magnified beyond 10 times its original size. The maximum permitted scale is 1000. [default 100x100+50+50]</dd> 
<dt><b>path:</b><i> path</i></dt> 
<dd>Specify the colon-delimited search path for finding XPM files, in addition to the paths specified by the <b>RXVTPATH</b> and <b>PATH</b> environment variables.</dd> 
<dt><b>font:</b><i> fontname</i></dt> 
<dd>Select the main text font used [default 7x14]; option <b>-fn</b>.</dd> 
<dt><b>font</b><i>n</i><b>:</b><i> fontname</i></dt> 
<dd>Specify the alternative font <i>n</i>. The default font values:  <pre><b>font</b>:	7x14
<b>font1</b>:	6x10
<b>font2</b>:	6x13
<b>font3</b>:	8x13
<b>font4</b>:	9x15</pre></dd> 
<dt><b>boldFont:</b><i> fontname</i></dt> 
<dd>Specify the name of the bold font to use if <b>colorBD</b> has not been specified and it is not possible to map the default foreground color to color 8-15 [default NONE]. This font must be the same height and width as the normal font; option <b>-fb</b>.</dd> 
<dt><b>kfont:</b><i> fontname</i></dt> 
<dd>Select the main Kanji text font used [default k14]; option <b>-fk</b>.</dd> 
<dt><b>kfont</b><i>n</i><b>:</b><i> fontname</i></dt> 
<dd>Specify the alternative Kanji font <i>n</i>. If compiled for Kanji, the Roman and Kanji font sizes should match. The default font values:  <pre><b>font</b>:	7x14
<b>font1</b>:	8x16
<b>font2</b>:	9x18
<b>font3</b>:	12x24
<b>font4</b>:	13x26

<b>kfont</b>:	k14
<b>kfont1</b>:	jiskan16
<b>kfont2</b>:	jiskan18
<b>kfont3</b>:	jiskan24
<b>kfont4</b>:	jiskan26</pre></dd> 
<dt><b>kanji_encoding:</b><i> mode</i></dt> 
<dd>Set the Kanji encoding mode to be used; <b>eucj</b>: EUC Japanese encoding [default]. <b>sjis</b>: Shift JIS encoding; option <b>-km</b>.</dd> 
<dt><b>greek_keyboard:</b><i> mode</i></dt> 
<dd>Set the Greek keyboard translation mode to be used; <b>iso</b>: ISO-8859 mapping (elot-928) [default]. <b>ibm</b>: IBM-437 mapping (DOS codepage 737); option <b>-grk</b>. Use <b>Mode_switch</b> to toggle keyboard input. For more details, see the distributed file <b>README.greek</b>.</dd> 
<dt><b>thai_space:</b><i> int</i></dt> 
<dd>Set the space count to trigger space compensation for previous combining marks; default value is 2; option <b>-tsp</b>.</dd> 
<dt><b>thai_keyboard:</b><i> mode</i></dt> 
<dd>Set the Thai keyboard translation map to use; <b>tis:</b> TIS-820.2538 map; <b>ket:</b> traditional Ketmanee map; default value is <b>ket</b>; option <b>-tkb</b>.</dd> 
<dt><b>thai_im:</b><i> mod</i></dt> 
<dd>Set the Thai input method (based on XIM) to use; <b>BasicCheck</b>: weak sequence check for character composition; <b>Strict</b>: strong check for orthographic rules; <b>Passthrough</b>: no check; if unset, value described in the <b>XMODIFIERS</b> environment is used; option <b>-tim</b>.</dd> 
<dt><b>title:</b><i> text</i></dt> 
<dd>Set window title string, the default title is the command-line specified after the <b>-e</b> option, if any, otherwise the application name; option <b>-title</b>.</dd> 
<dt><b>iconName:</b><i> text</i></dt> 
<dd>Set the name used to label the window's icon or displayed in an icon manager window, it also sets the window's title unless it is explicitly set; option <b>-n</b>.</dd> 
<dt><b>mapAlert:</b><i> boolean</i></dt> 
<dd><b>True</b>: de-iconify (map) on receipt of a bell character. <b>False</b>: no de-iconify (map) on receipt of a bell character [default].</dd> 
<dt><b>visualBell:</b><i> boolean</i></dt> 
<dd><b>True</b>: use visual bell on receipt of a bell character; option <b>-vb</b>. <b>False</b>: no visual bell [default]; option +<b>vb</b>.</dd> 
<dt><b>loginShell:</b><i> boolean</i></dt> 
<dd><b>True</b>: start as a login shell by prepending a `-' to <b>argv[0]</b> of the shell; option <b>-ls</b>. <b>False</b>: start as a normal sub-shell [default]; option +<b>ls</b>.</dd> 
<dt><b>utmpInhibit:</b><i> boolean</i></dt> 
<dd><b>True</b>: inhibit writing record into the system log file <b>utmp</b>; option <b>-ut</b>. <b>False</b>: write record into the system log file <b>utmp</b> [default]; option +<b>ut</b>.</dd> 
<dt><b>print-pipe:</b><i> string</i></dt> 
<dd>Specify a command pipe for vt100 printer [default <i><a href="/docs/linux/man/1-lpr/">lpr</a></i>(1)]. Use <b>Print</b> to initiate a screen dump to the printer and <b>Ctrl-Print</b> or <b>Shift-Print</b> to include the scrollback as well.</dd> 
<dt><b>scrollBar:</b><i> boolean</i></dt> 
<dd><b>True</b>: enable the scrollbar [default]; option <b>-sb</b>. <b>False</b>: disable the scrollbar; option +<b>sb</b>. Note that the scrollbar position (left/right) and its type (with/without arrows) is compile-time selected.</dd> 
<dt><b>smallfont_key:</b><i> keysym</i></dt> 
<dd>If enabled, use <b>Alt-</b><i>keysym</i> to toggle to a smaller font [default <b>Alt-&lt;</b>].</dd> 
<dt><b>bigfont_key:</b><i> keysym</i></dt> 
<dd>If enabled, use <b>Alt-</b><i>keysym</i> to toggle to a bigger font [default <b>Alt-&gt;</b>].</dd> 
<dt><b>saveLines:</b><i> number</i></dt> 
<dd>Save <i>number</i> lines in the scrollback buffer [default 64]; option <b>-sl</b>.</dd> 
<dt><b>meta8:</b><i> boolean</i></dt> 
<dd><b>True</b>: handle Meta (Alt) + keypress to set the 8th bit. <b>False</b>: handle Meta (Alt) + keypress as an escape prefix [default].</dd> 
<dt><b>cutchars:</b><i> string</i></dt> 
<dd>The characters used as delimiters for double-click word selection. The built-in default: <br/> <b>TAB SPACE BACKSLASH `&quot;'&amp;()*,;&lt;=&gt;?@[]{|}</b></dd> 
<dt><b>keysym.</b><i>sym</i><b>:</b><i> string</i></dt> 
<dd>Associate <i>string</i> with keysym <i>sym</i> (<b>0xFF00</b> - <b>0xFFFF</b>). It may contain escape values (\a: bell, \b: backspace, \e, \E: escape, \n: newline, \r: return, \t: tab, \000: octal number) or control characters (^?: delete, ^@: null, ^A ...) and may enclosed with double quotes so that it can start or end with whitespace. The intervening resource name <b>keysym.</b> cannot be omitted. This resource is only available when compiled with <b>FAKE_RESOURCES</b>.</dd>
</dl> <h2>THE SCROLLBAR</h2>
<p>Lines of text that scroll off the top of the <b>xiterm+thai</b> window (resource: <b>saveLines</b>) and can be scrolled back using the scrollbar or by keystrokes. The normal <b>xiterm+thai</b> scrollbar has arrows and its behaviour is fairly intuitive. The <b>xterm-scrollbar</b> is without arrows and its behaviour mimics that of <i>xterm</i>.</p>
<p>Scroll down with <b>Button1</b> (<b>xterm-scrollbar</b>) or <b>Shift-Next</b>. <br/> Scroll up with <b>Button3</b> (<b>xterm-scrollbar</b>) or <b>Shift-Prior</b>. <br/> Continuous scroll with <b>Button2</b>.</p> <h2>MOUSE REPORTING</h2>
<p>To temporarily override mouse reporting, for either the scrollbar or the normal text selection/insertion, hold either the Shift or the Meta (Alt) key while performing the desired mouse action.</p>
<p>If mouse reporting mode is active, the normal scrollbar actions are disabled — on the assumption that we are using a fullscreen application. Instead, pressing Button1 and Button3 sends <b>ESC[6~</b> (Next) and <b>ESC[5~</b> (Prior), respectively. Similarly, clicking on the up and down arrows sends <b>ESC[A</b> (Up) and <b>ESC[B</b> (Down), respectively.</p> <h2>TEXT SELECTION AND INSERTION</h2>
<p>The behaviour of text selection and insertion mechanism is similar to <i>xterm</i>.</p>
<dl> 
<dt><b>Selection</b>:</dt> 
<dd>Left click at the beginning of the region, drag to the end of the region and release; Right click to extend the marked region; Left double-click to select a word; Left triple-click to select the entire line.</dd> 
<dt><b>Insertion</b>:</dt> 
<dd>Pressing and releasing the Middle mouse button (or <b>Shift-Insert</b>) in an <b>xiterm+thai</b> window causes the current text selection to be inserted as if it had been typed on the keyboard.</dd>
</dl> <h2>CHANGING FONTS</h2>
<p>You can change fonts on-the-fly, which is to say cycle through the default font and others of various sizes, by using <b>Shift-KP_Add</b> and <b>Shift-KP_Subtract</b>. Or, alternatively (if enabled) with <b>Alt-&gt;</b> and <b>Alt-&lt;</b>, where the actual key can be selected using resources <b>smallfont_key</b>/<b>bigfont_key</b>.</p> <h2>LOGIN STAMP</h2>
<p><b>xiterm+thai</b> tries to write an entry into the <b>utmp</b> file (usually <b>/etc/utmp</b>), so that it can be seen via the <i><a href="/docs/linux/man/1-who/">who</a></i>(1) command, and can accept messages. To allow this feature, <b>xiterm+thai</b> must be installed setuid root.</p> <h2>COLORS AND GRAPHICS</h2>
<p>If graphics support was enabled at compile-time, <b>xiterm+thai</b> can be queried with ANSI escape sequences and can address individual pixels instead of text characters. Note the graphics support is still considered beta code.</p>
<p>In addition to the default foreground and background colors, <b>xiterm+thai</b> can display up to 16 colors (8 ANSI colors plus high-intensity bold/blink versions of the same). Here is a list of the colors with their <b>rgb.txt</b> names.</p>

<pre><b>color0</b>	(black)	= Black
<b>color1</b>	(red)	= Red3
<b>color2</b>	(green)	= Green3
<b>color3</b>	(yellow)	= Yellow3
<b>color4</b>	(blue)	= Blue3
<b>color5</b>	(magenta)	= Magenta3
<b>color6</b>	(cyan)	= Cyan3
<b>color7</b>	(white)	= AntiqueWhite

<b>color8</b>	(bright black)	= Grey25
<b>color9</b>	(bright red)	= Red
<b>color10</b>	(bright green)	= Green
<b>color11</b>	(bright yellow)	= Yellow
<b>color12</b>	(bright blue)	= Blue
<b>color13</b>	(bright magenta)	= Magenta
<b>color14</b>	(bright cyan)	= Cyan
<b>color15</b>	(bright white)	= White

<b>foreground</b>	= Black
<b>background</b>	= White</pre><p>It is also possible to specify the color values of <b>foreground</b>, <b>background</b>, <b>cursorColor</b>, <b>cursorColor2</b>, <b>colorBD</b>, <b>colorUL</b> as a number 0-15, as a convenient shorthand to reference the color name of color0-color15.</p>
<p>Note that <b>-rv</b> (<b>reverseVideo: True</b>) simulates reverse video by always swapping the foreground/background colors. This is in contrast to <i>xterm</i> where the colors are only swapped if they have not otherwise been specified. For example,</p>
<dl> 
<dt><b>xiterm+thai -fg Black -bg White -rv</b></dt> 
<dd>would yield White on Black, while on <i>xterm</i> it would yield Black on White.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>xiterm+thai</b> sets the environment variables <b>TERM,</b> <b>COLORTERM</b> and <b>COLORFGBG</b>. The environment variable <b>WINDOWID</b> is set to the X window id number of the <b>xiterm+thai</b> window and it also uses and sets the environment variable <b>DISPLAY</b> to specify which display terminal to use. <b>xiterm+thai</b> uses the environment variables <b>RXVTPATH</b> and <b>PATH</b> to find XPM files.</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/utmp</b></dt> 
<dd>System file for login records.</dd> 
<dt><b>/usr/lib/X11/rgb.txt</b></dt> 
<dd>Color names.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-xterm/">xterm</a></i>(1), <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1), <i><a href="/docs/linux/man/1-resize/">resize</a></i>(1), <i>X</i>(1), <i><a href="/docs/linux/man/4-pty/">pty</a></i>(4), <i><a href="/docs/linux/man/4-tty/">tty</a></i>(4), <i><a href="/docs/linux/man/5-utmp/">utmp</a></i>(5)</p> <h2>BUGS</h2>
<p>Selecting/pasting very large chunks of text is a problem. But as is the case for <i>xterm</i>, it is a bug of the pseudo terminal driver of those systems.</p>
<p>xiterm+thai 1.0 has the utmp support cleaned-up and supports <b>utmpx</b> (i.e. Solaris 2.x) but there are still some problems. Please inform the maintainer of the correct solutions to utmp problems since he doesn't have root access of his own to test utmp.</p>
<p>Cursor change support is not yet implemented.</p>
<p>Click-and-drag doesn't work with X11 mouse report overriding.</p>
<p>Graphics support is fairly crude.</p>
<p>For some fonts there are problems with pixel-droppings being left behind when simulated bold (overstrike) precedes a space character. Fixing <b>xiterm+thai</b> to handle these cases requires a lot of energy. So the easiest course by far is to specify a boldFont, specify colorBD or, if it was compiled without NO_BRIGHTCOLOR, to select a foreground color that matches the pixel values of color 0-7 so that overstrike bold won't be used.</p>
<p>Like <i>xterm</i>, <b>xiterm+thai</b> handles mono-space fonts only, and only TIS-620 fonts are supported.</p> <h2>AUTHOR</h2>
<p>John Bovey, University of Kent, 1992.</p>
<p>Very very very heavily modified by Rob Nation &lt;nation@rocket.sanders.lockheed.com&gt;</p>
<p>Greek keyboard input: Angelo Haritsis &lt;ah@doc.ic.ac.uk&gt;</p>
<p>Utmpx addition (Solaris 2.x) and extensive reworking of pseudo-tty handling and addition of BSD sgtty terminal handling support by Raul Garcia Garcia &lt;rgg@tid.es&gt; 16/10/95.</p>
<p>mj olesen &lt;olesen@me.QueensU.CA&gt; (changes.txt 2.11 to 2.20)</p>
<p>Thai language support: Vuthichai Ampornaramveth &lt;vuthi@mm.co.th&gt;</p> <h2>CURRENT MAINTAINER</h2>
<p>Theppitak Karoonboonyanan &lt;thep@linux.thai.net&gt;</p> <h2>LOCATION</h2>
<p>&lt;www.linux-france.com&gt;</p>
