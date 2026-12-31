---
title: "eterm(1)"
name: "eterm"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eterm/"
description: "Eterm – the Enlightened terminal emulator for the X Window System"
---

<p>Eterm – the Enlightened terminal emulator for the X Window System</p> <h2>SYNOPSIS</h2>
<pre><code>Eterm [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>Eterm</b> — version <b>0.9.6</b> — is a color vt102 terminal emulator intended as an <i><a href="/docs/linux/man/1-xterm/">xterm</a></i>(1) replacement. It is designed with a Freedom of Choice philosophy, leaving as much power, flexibility, and freedom as possible in the hands of the user. It is designed to look good and work well, but takes a feature-rich approach rather than one of minimalism. <b>Eterm</b> uses Imlib for advanced graphic abilities. See below for details.</p> <h2>OPTIONS</h2>
<p>The <b>Eterm</b> options are listed below. In keeping with the freedom-of-choice philosophy, options may be eliminated or default values chosen at compile-time, so options and defaults listed may not accurately reflect the version installed on your system.</p>
<p>Options that do not take a parameter (besides -h and --help) are boolean. If you use the POSIX (short) option, you are forcing the parameter to &quot;true&quot;. If you use the long option, you can use any of the accepted boolean values, which are &quot;yes&quot;, &quot;on&quot;, &quot;1&quot;, and &quot;true&quot; to turn the option on, or &quot;no&quot;, &quot;off&quot;, &quot;0&quot;, or &quot;false&quot; to turn the option off. The same is true for boolean values in the configuration file.</p>
<dl> 
<dt><b>-t</b><i> theme</i><b>, --theme </b><i>theme</i></dt> 
<dd>Load specified <i>theme.</i> Consult the FAQ for more details on what constitutes an Eterm <i>theme.</i></dd> 
<dt><b>-X</b><i> conffile</i><b>, --config-file </b><i>conffile</i></dt> 
<dd>Use an alternative user config file name. Otherwise Eterm uses the default, which is <i>user.cfg.</i> The theme config file is always <i>theme.cfg.</i></dd> 
<dt><b>-d</b><i> displayname</i><b>, --display </b><i>displayname</i></dt> 
<dd>Attempt to open a window on the named X display <i>displayname.</i> In the absence of this option, the display specified by the <b>DISPLAY</b> environment variable is used.</dd> 
<dt><b>--debug</b><i> level</i></dt> 
<dd>Show debugging output. <i>level</i> is an integer between 0 and 5 which determines how verbose the debugging output is.</dd> 
<dt><b>--install</b></dt> 
<dd>Tells Eterm to install its own colormap rather than using the default one.</dd> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Print out a message describing available options.</dd> 
<dt><b>--version</b></dt> 
<dd>Print <b>Eterm</b> version and compile-time configuration.</dd> 
<dt><b>-r</b>,<b> --reverse-video</b></dt> 
<dd>Reverse video, swaps the foreground and background colors.</dd> 
<dt><b>-b</b><i> color</i><b>, --background-color </b><i>color</i></dt> 
<dd>Set <i>color</i> as the background color. <b>NOTE:</b> this will actually be the foreground color if reverse video is also selected.</dd> 
<dt><b>-f</b><i> color</i><b>, --foreground-color </b><i>color</i></dt> 
<dd>Set <i>color</i> as the foreground (text) color. <b>NOTE:</b> this will actually be the background color if reverse video is also selected.</dd> 
<dt><b>--color0</b><i> color</i></dt> 
 
<dt><b>...</b></dt> 
 
<dt><b>--color15</b><i> color</i></dt> 
<dd>Use <i>color</i> as color X.</dd> 
<dt><b>--colorBD</b><i> color</i></dt> 
<dd>Use <i>color</i> as the bold color.</dd> 
<dt><b>--colorUL</b><i> color</i></dt> 
<dd>Use <i>color</i> as the underline color.</dd> 
<dt><b>--pointer-color</b><i> color</i></dt> 
<dd>Use <i>color</i> as the pointer color.</dd> 
<dt><b>-c</b><i> color</i><b>, --cursor-color </b><i>color</i></dt> 
<dd>Use <i>color</i> as the cursor color.</dd> 
<dt><b>--cursor-text-color</b><i> color</i></dt> 
<dd>Use <i>color</i> as the cursor text color.</dd> 
<dt><b>-g</b><i> geom</i><b>, --geometry </b><i>geom</i></dt> 
<dd>Window geometry as Width x Height+X coord+Y coord, i.e 100x200+0+100</dd> 
<dt><b>-i</b>,<b>--iconic</b></dt> 
<dd>Start in iconified state (only if the window manager supports iconification).</dd> 
<dt><b>-n</b><i> name</i><b>, --name </b><i>name</i></dt> 
<dd>Sets name of current instance to <i>name.</i> This will affect the icon title and the window title string unless they are otherwise explicitly set.</dd> 
<dt><b>-T</b><i> title</i><b>, --title </b><i>title</i></dt> 
<dd>Sets window's title text to <i>title.</i></dd> 
<dt><b>--icon-name</b><i> text</i></dt> 
<dd>Sets the icon title text to <i>text.</i></dd> 
<dt><b>-B</b><i> type</i><b>, --scrollbar-type </b><i>type</i></dt> 
<dd>Specifies the <i>type</i> scrollbar style should be used. <i>type</i> can be any of <b>motif</b>, <b>xterm</b>, or <b>next</b>.</dd> 
<dt><b>--scrollbar-width</b><i> width</i></dt> 
<dd>Set the width of the scrollbar, in pixels, to <i>width</i>. Eterm does not impose any restrictions on this value, but it should be reasonable.</dd> 
<dt><b>-D</b><i> desktop</i><b>, --desktop </b><i>desktop</i></dt> 
<dd>Starts the Eterm on the specified desktop. <i>desktop</i> should be an integer between 0 and your highest-numbered desktop. <b>NOTE</b>: You must have a GNOME-compliant window manager for this feature to work. Please see http://www.gnome.org/devel/gnomewm/ for more information on the <b>_WIN_WORKSPACE</b> property and how to support it.</dd> 
<dt><b>--line-space</b><i> num</i></dt> 
<dd>Size of the extra gap, in pixels, to provide between lines in the terminal window.</dd> 
<dt><b>--bold-font</b><i> font</i></dt> 
<dd>Sets the bold text font to <i>font</i>.</dd> 
<dt><b>-F</b><i> font</i><b>, --font </b><i>font</i></dt> 
<dd>Sets the normal text font to <i>font</i>.</dd> 
<dt><b>--default-font-index</b><i> num</i></dt> 
<dd>Specifies the index of the default (normal) text font.</dd> 
<dt><b>--font1</b><i> font</i></dt> 
 
<dt><b>...</b></dt> 
 
<dt><b>--font4</b><i> font</i></dt> 
<dd>Sets the font at the specified index (1-4) to <i>font</i>.</dd> 
<dt><b>--proportional</b></dt> 
<dd>Specifies that the font in use is proportional and requests standard deviation-based character cell spacing. Terminals must use fixed-width character cells to maintain proper columnal alignment, even when proportionally-spaced fonts are in use. Some proportionally-spaced fonts vary greatly between the minimum and maximum character widths. This option chooses a character cell size which is up to two standard deviations above the average character width but will not exceed the maximum width of the largest glyph. Note that characters larger than the chosen cell width will overwrite (or be overwritten by) other characters and may tend to leave pixel droppings. This behavior is an expected side-effect of an imperfect scenario. If you object to this behavior, do not use this option.</dd> 
<dt><b>--font-fx</b><i> effects</i></dt> 
<dd>Specifies the effects to apply to the terminal window font. The value of <i>effects</i> is a single string containing a series of corner/color pairs. These pairs define toward which corner a drop shadow of each character should be made, and what color that shadow will be. The corner is specified first using the following keywords: <b>top_left</b> or <b>tl</b>, <b>top_right</b> or <b>tr</b>, <b>bottom_left</b> or <b>bl</b>, and <b>bottom_right</b> or <b>br</b>. Each corner specifier is then followed by a color. <p>There are also several shortcuts for doing common effects. You can get a single-color outline by using the keyword <b>outline</b> followed by a color. A single-color drop shadow is also available using the keyword <b>shadow</b> followed by an optional corner specifier <b></b>(<b>bottom_right</b> being the default) and a color. For a 3-D embossed look, use <b>emboss</b><i> dark_color</i> <i>light_color</i>. The opposite effect, a carved-out look, can be obtained with <b>carved</b><i> dark_color</i> <i>light_color</i>. (Of course, with those last two, the 3-D look will only work if you choose the light and dark colors wisely.)</p> <p>Finally, for no font effects at all, simply specify the keyword <b>none</b>.</p> <p>The default value is <b>bottom_right black</b> which yields a black drop shadow, greatly improving the visibility of lightly-colored fonts on top of light spots in a background image. Note that font effects are not active in solid color mode.</p> </dd> 
<dt><b>-P</b><i> pic</i><b>, --background-pixmap </b><i>pic</i></dt> 
<dd>Use <i>pic</i> as the background image. <i>pic</i> can be in any format that Imlib understands. Currently this means just about anything, including JPG, PNG, GIF, TIFF, PPM, etc. The image is tiled by default. To specify alternate geometry, follow the filename with an <b>@</b> sign and the geometry string. Image geometry is specified as <b>@</b><i>w</i><b>x</b><i>h</i><b>+</b><i>x</i><b>+</b><i>y</i><b>:</b><i>ops</i> where <i>w</i> and <i>h</i> are the horizontal/vertical scaling percentages, <i>x</i> and <i>y</i> are the horizontal/vertical alignment percentages, and <i>ops</i> is a colon-delimited list of operations: <b>tiled</b> (to tile the image), <b>propscaled</b> (for proportional scaling). Note that these operations can be combined for various effects.</dd> 
<dt><b>-I</b><i> pic</i><b>, --icon </b><i>pic</i></dt> 
<dd>Sets the icon pixmap file to <i>pic</i>. Works similarly to the <b>-P</b> option above.</dd> 
<dt><b>--up-arrow-pixmap</b><i> pic</i></dt> 
<dd>As above, except the scrollbar's up-arrow is set.</dd> 
<dt><b>--down-arrow-pixmap</b><i> pic</i></dt> 
<dd>As above, except the scrollbar's down-arrow is set.</dd> 
<dt><b>--trough-pixmap</b><i> pic</i></dt> 
<dd>As above, except the scrollbar's background (trough) is set.</dd> 
<dt><b>--anchor-pixmap</b><i> pic</i></dt> 
<dd>As above, except the scrollbar's anchor image is set.</dd> 
<dt><b>--menu-pixmap</b><i> pic</i></dt> 
<dd>As above, except the menu background image is set.</dd> 
<dt><b>-O</b>,<b> --trans</b></dt> 
<dd>This gives a pseudo-transparent Eterm. The image is taken directly from the root window, so any requests for changing the pixmap are ignored. If you do not use Enlightenment (http://www.enlightenment.org/) as your window manager (or another compliant window manager...I have been told that WindowMaker works also), you will need to use the <i>Esetroot</i> program (found in the <b>utils/</b> directory) to set your root background image.</dd> 
<dt><b>-0</b>, <b>--itrans</b></dt> 
<dd>Activate the immotile transparency optimization for transparent Eterm windows. Note that this does NOT activate transparency; you must still include the <b>-O</b> or <b>--trans</b> option. This option should be used on transparent windows which are shaded or tinted and which do not move around on the desktop much. See the <b>Mon Mar 6 21:11:13 PST 2000</b> ChangeLog entry for a more detailed explanation.</dd> 
<dt><b>--viewport-mode</b></dt> 
<dd>This activates a special Eterm mode which is hard to describe in words. Basically, imagine the effect you get with pseudo-transparency, where the desktop background moves through the Eterm window as you move the window, so that it always aligns with the desktop image. Now, imagine the same effect, but the image used isn't the desktop image but any pixmap you choose. The image is scaled or tiled up to the size of the desktop, and dragging the Eterm around the screen reveals different portions of the image as you move, much like a small viewport window in a ship or submarine does. The effect is especially keen if you open several Eterms in this mode with the same image.</dd> 
<dt><b>--shade</b><i> percentage</i></dt> 
<dd>Shade the background image/transparency by a specified percentage.</dd> 
<dt><b>--tint</b><i> mask</i></dt> 
 
<dt><b>--tint</b><i> color</i></dt> 
<dd>Tints the background pixmap (either an image file or the transparent portion can be shaded). The <i>mask</i> is an integer, usually specified in hexadecimal in the form <b> </b>0x<b>RRGGBB</b>, where <b>RR</b>, <b>GG</b>, and <b>BB</b> are hexadecimal numbers between <b>00</b> and <b>ff</b> (<b>0</b> and <b>255</b> decimal) which represent the brightness of the image's red, green, and blue values, respectively. A value of <b>00</b> will mask that color out entirely, while a value of <b>ff</b> will not change that color at all. <p>You may also specify an X <i>color</i> such as <b>grey75</b> or <b>MidnightBlue</b> or <b>#babb7f</b> instead of a <i>mask</i>.</p> </dd> 
<dt><b>--cmod</b> <i>brightness</i> [ <i>contrast</i> [ <i>gamma </i>] ]</dt> 
<dd>Specifies a color modifier to apply to the image overall. Each of the three values is a number greater than or equal to 0. The numbers can be specified as decimal, octal (if preceded by &quot;0&quot;), or hexadecimal (if preceded by &quot;0x&quot;). A value of 256 (0x100) represents 100%, or &quot;leave that value unchanged.&quot; 0 represents 0%, 512 (0x200) is 200%, etc. However, be aware that overflow can occur with excessively high values. Only the <i>brightness</i> value is required for this option. Keep in mind, though, that you must specify <i>brightness</i> with <i>contrast</i>, and both of these with <i>gamma</i>.</dd> 
<dt><b>--cmod-red</b> <i>brightness</i> [ <i>contrast</i> [ <i>gamma </i>] ]</dt> 
<dd>Same as above, except that the modifier applies to the red values of the image.</dd> 
<dt><b>--cmod-green</b> <i>brightness</i> [ <i>contrast</i> [ <i>gamma </i>] ]</dt> 
<dd>Same as above, except that the modifier applies to the green values of the image.</dd> 
<dt><b>--cmod-blue</b> <i>brightness</i> [ <i>contrast</i> [ <i>gamma </i>] ]</dt> 
<dd>Same as above, except that the modifier applies to the blue values of the image.</dd> 
<dt><b>-p</b><i> newpath</i><b>, --path </b><i>newpath</i></dt> 
<dd>Sets the pic search path. When the <b>--background-pixmap</b> or other pixmap options are used, this path will be used to find the image.</dd> 
<dt><b>--cache</b><i> size</i></dt> 
<dd>Specify the <i>size</i> in bytes for the Imlib2 cache.</dd> 
<dt><b>-N</b><i> list</i><b>, --anim </b><i>list</i></dt> 
<dd>Specifies an animation list to be use in cycling the background pixmap. The <i>list</i> consists of two or more words. The first word defines the delay, in seconds, between updates of the background. This should be set to a reasonable value to insure that Eterm doesn't spend all its time rendering backgrounds. All remaining words specify background images and have the same syntax as the <b>-P</b> option above, including the optional geometry string.</dd> 
<dt><b>-M</b><i> font</i><b>, --mfont </b><i>font</i></dt> 
<dd>Sets the normal multibyte text font to <i>font.</i></dd> 
<dt><b>--mfont1</b><i> font</i></dt> 
 
<dt><b>...</b></dt> 
 
<dt><b>--mfont4</b><i> font</i></dt> 
<dd>Sets multibyte font X to <i>font.</i></dd> 
<dt><b>--mencoding</b><i> encoding</i></dt> 
<dd>Sets multichar encoding mode (eucj or sjis or euckr)</dd> 
<dt><b>--input-method</b><i> method</i></dt> 
<dd>Sets XIM input method</dd> 
<dt><b>--preedit-type</b><i> type</i></dt> 
<dd>Sets XIM preedit type</dd> 
<dt><b>-l</b>,<b> --login-shell</b></dt> 
<dd>Makes the new shell a login shell.</dd> 
<dt><b>-s</b>,<b> --scrollbar</b></dt> 
<dd>Enables the scrollbar. (Default)</dd> 
<dt><b>-u</b>,<b> --utmp-logging</b></dt> 
<dd>Tries to enable proper utmp logging. For this to work, Eterm probably needs to run setuid or setgid, usually setuid root.</dd> 
<dt><b>-v</b>,<b> --visual-bell</b></dt> 
<dd>Enables the &quot;visual bell&quot;. Means the window will flash or blink rather than beep.</dd> 
<dt><b>-H</b>,<b> --home-on-output</b></dt> 
<dd>Jump to bottom on output.</dd> 
<dt><b>--home-on-input</b></dt> 
<dd>Jump to bottom on input.</dd> 
<dt><b>-q</b>, <b>--no-input</b></dt> 
<dd>Keeps Eterm from accepting keyboard input, and keeps the window manager from focusing it. Useful for log tailers and such.</dd> 
<dt><b>--scrollbar-right</b></dt> 
<dd>Display scrollbar on the right hand side.</dd> 
<dt><b>--scrollbar-floating</b></dt> 
<dd>Display the scrollbar without a trough.</dd> 
<dt><b>--scrollbar-popup</b></dt> 
<dd>Display the scrollbar only when the Eterm window is focused.</dd> 
<dt><b>-x</b>,<b> --borderless</b></dt> 
<dd>This option forces Eterm to have no borders.</dd> 
<dt><b>-S</b>,<b> --sticky</b></dt> 
<dd>Start Eterm as a sticky window (shows on all desktops)</dd> 
<dt><b>-m</b>,<b> --map-alert</b></dt> 
<dd>Un-iconify on beep.</dd> 
<dt><b>-8</b>,<b> --meta8</b></dt> 
<dd>Causes the Meta key to set the 8th bit in the char.</dd> 
<dt><b>--double-buffer</b></dt> 
<dd>Rather than drawing text directly onto the window, this option causes Eterm to allocate an additional pixmap the size of the terminal window into which the background *and* the text are rendered. This pixmap is then set as the window background. Double-buffering uses additional memory in the X server, but it allows Eterm to ignore expose events so redraws are faster.</dd> 
<dt><b>--no-cursor</b></dt> 
<dd>Disables the text cursor.</dd> 
<dt><b>--pause</b></dt> 
<dd>After the child process terminates, Eterm will wait for a keypress before exiting.</dd> 
<dt><b>--xterm-select</b></dt> 
<dd>Duplicate's xterm's treatment of cutchars. The only real difference is what happens when you double click on a single cutchar between two words. If this option is on, only that single character gets selected. If it is off, that character is selected along with the two words. The latter behavior is useful for double-clicking on the space between someone's first and last names, or the @ sign in an e-mail address, etc.</dd> 
<dt><b>--select-line</b></dt> 
<dd>If activated, this option causes a triple click to select the entire line from beginning to end. If off, a triple-click selects just from the current word to the end of the line.</dd> 
<dt><b>--select-trailing-spaces</b></dt> 
<dd>Determines whether or not trailing spaces in a selection are maintained (on) or discarded (off).</dd> 
<dt><b>--report-as-keysyms</b></dt> 
<dd>Reports certain keystrokes as keysyms and modifiers rather than escape sequences. <b>NOTE:</b> This option is intended for use only with programs that support this special Eterm mode. Do not enable it unless you are executing a program which uses this mode.</dd> 
<dt><b>--buttonbar</b></dt> 
<dd>Toggle the display of all buttonbars.</dd> 
<dt><b>--resize-gravity</b></dt> 
<dd>If true, Eterm will automatically detect the nearest corner, and font-change resizes will cause the Eterm window to gravitate toward that corner.</dd> 
<dt><b>--overstrike-bold</b></dt> 
<dd>If true (default), Eterm will simulate a bold font by printing each character twice, offsetting the second pass by one pixel. This makes the characters seem thicker without the need for a special font. You may wish to disable this if you use a specific color for bold.</dd> 
<dt><b>--bold-brightens-foreground</b></dt> 
<dd>If true (default), Eterm will use the &quot;bold&quot; ANSI color attribute to brighten the foreground color by using the high-intensity colors (8 through 15) rather than the low-intensity colors (0 through 7). Note that having a specific color selected for bold will override this.</dd> 
<dt><b>--blink-brightens-background</b></dt> 
<dd>If true (default), Eterm will use the &quot;blink&quot; ANSI color attribute to brighten the background color by using the high-intensity colors (8 through 15) rather than the low-intensity colors (0 through 7).</dd> 
<dt><b>--colors-suppress-bold</b></dt> 
<dd>If true (default), any colored text (that is, any text not rendered using the default foreground color) will not be given any other special treatment for bolding (e.g., bold font or bold overstrike).</dd> 
<dt><b>--big-font-key</b><i> keysym</i></dt> 
<dd>Specify a keysym to increase the font size. Default is Shift and the + key on the keypad. Ctrl-&gt; or Meta-&gt; may also work (if you #define one of the hotkeys in src/feature.h).</dd> 
<dt><b>--small-font-key</b><i> keysym</i></dt> 
<dd>Specify a keysym to decrease the font size. Default is Shift and the - key on the keypad. Ctrl-&lt; or Meta-&lt; may also work (if you #define one of the hotkeys in src/feature.h).</dd> 
<dt><b>--meta-mod</b><i> num</i></dt> 
<dd>Specify which X modifier (1-5) to treat as the Meta key. See <i><a href="/docs/linux/man/1-xmodmap/">xmodmap</a></i>(1) and the output of <b>xmodmap -pm</b> for more details.</dd> 
<dt><b>--alt-mod</b><i> num</i></dt> 
<dd>Same as <b>--meta-mod</b>, but for the Alt key.</dd> 
<dt><b>--numlock-mod</b><i> num</i></dt> 
<dd>Same as <b>--meta-mod</b>, but for the NumLock key.</dd> 
<dt><b>--greek-keyboard</b><i> mode</i></dt> 
<dd>Use Greek keyboard mapping (iso or ibm).</dd> 
<dt><b>--app-keypad</b></dt> 
<dd>Start Eterm in application keypad mode (as opposed to normal keypad mode).</dd> 
<dt><b>--app-cursor</b></dt> 
<dd>Start Eterm in application cursor key mode (as opposed to normal cursor key mode).</dd> 
<dt><b>-L</b><i> num</i><b>, --save-lines </b><i>num</i></dt> 
<dd>Set the number of lines in the scrollback buffer to <i>num.</i></dd> 
<dt><b>-a</b><i> size</i><b>, --min-anchor-size </b><i>size</i></dt> 
<dd>Specifies the minimum size, in pixels high, of the scrollbar anchor. <b>NOTE:</b> This causes abnormal scrolling behavior when combined with large scrollback buffers!</dd> 
<dt><b>-w</b><i> width</i><b>, --border-width </b><i>width</i></dt> 
<dd>Set the window's border width to <i>width.</i> The border this controls is the gap between the edge of the X window and the edge of the terminal window; this has nothing to do with the window border's your window manager supplies.</dd> 
<dt><b>--print-pipe</b><i> pipe</i></dt> 
<dd>The pipe for the PrintScreen function.</dd> 
<dt><b>--cut-chars</b><i> separators</i></dt> 
<dd>The separators for double-click selection.</dd> 
<dt><b>--finished-title</b><i> title</i></dt> 
<dd>Specifies the string Eterm should add to its title bar if <b>--pause</b> is specified and the child process completes.</dd> 
<dt><b>--finished-text</b><i> text</i></dt> 
<dd>Same as above, but displays text in the terminal window.</dd> 
<dt><b>--term-name</b><i> TERM</i></dt> 
<dd>Use <i>TERM</i> for the value $TERM.</dd> 
<dt><b>--pipe-name</b><i> pipe</i></dt> 
<dd>Specifies a named pipe from which to display output. This is useful for systems where syslog output goes to a named pipe, like <b>/dev/xconsole</b> on Debian.</dd> 
<dt><b>-a </b><i>line</i><b>, --attribute </b><i>line</i></dt> 
<dd>This option is used to pass config file attributes on the command line. <i>line</i> should be a single string, so you will almost certainly have to quote it. The first word of <i>line</i> must be the context (see config file section below) which should parse the rest of the <i>line</i>. So, for example, you could specify the foreground color like so: <b>-a 'color foreground blue'</b>. Or you could add a binding: <b>-a 'actions bind anymod button1 to script exit'</b>. Note that this option may only be used with config file attributes that are not context-sensitive; i.e., menus and imageclasses cannot be specified using this option.</dd> 
<dt><b>-C</b>,<b> --console</b></dt> 
<dd>Grab console messages. Depending on your system, Eterm may need to be setuid root to do this.</dd> 
<dt><b>-e</b><i> command</i><b>, --exec </b><i>command</i></dt> 
<dd>Execute <i>command</i> rather than a shell. Forces Eterm mode.</dd> 
<dt><b>-U</b><i> URL</i><b>, --url </b><i>URL</i></dt> 
<dd>Pick up a &quot;screen&quot; session at <i>URL</i> rather than a local (-U &quot;&quot;) one. URLs look like so (screen://user@host.dom:port/screen_options), with all parts optional, defaulting to &quot;screen://current_user@localhost:22/-RDD&quot;. Forces Escreen mode, overrides --exec. Note that only screen-options (see &quot;man screen&quot;) are allowed; do not pass a command (with or without arguments) here: to pass a command to the screen-session, use <i>screen [&lt;options&gt;] &lt;command&gt; [&lt;args&gt;]</i> instead.</dd> 
<dt><b>-Z</b><i> lclport:fw:fwport,delay</i><b>, --fw </b><i>lclport:fw:fwport,delay</i></dt> 
<dd>The URL given to -U is in an intranet behind firewall <i>fw</i> so we'll build an SSH-tunnel to that firewall (to port 22/SSH, or <i>fwport</i> if given) from our local machine (using any available port-number, or <i>lclport</i> if given). Then, after <i>delay</i> seconds (or a sensible default if not given), we will try to open a screen session on the host behind the firewall using <i>ssh -p localport ... localhost screen</i> cf. <i>ssh -L</i>  </dd>
</dl> <h2>THEMES</h2>
<p>Eterm is built on the philosophy of Freedom of Choice. Each user should be able to choose the environment in which he or she wishes to exist, and the tools used should support that. In accordance with that philosophy, Eterm is extremely configurable. Eterm supports a concept called &quot;themes,&quot; which should be familiar to users of Enlightenment, icewm, or Microsoft Windows 95/98/NT. The general concept of a theme is a collection of resources that change as many aspects of a programs look and feel as possible. For example, an Enlightenment theme allows you to customize menus, window borders, desktops, icons, iconbars, and everything else about how E looks and feels.</p>
<p>An Eterm theme consists of a primary configuration file, always called &quot;theme.cfg&quot;, residing in a directory bearing the same name as the theme. This directory must be a child of one of the directories specified by CONFIG_SEARCH_PATH in src/feature.h. The theme may also contain additional configuration files referenced by the primary theme.cfg file, as well as pixmaps, menu files, documentation, etc., which are allowable as extensions to the minimum requirement of an Eterm theme.</p>
<p>By convention and default, Eterm themes should be stored under ~/.Eterm/themes/&lt;theme_name&gt;/ or /usr/share/Eterm/themes/&lt;theme_name&gt;.</p>
<p>Eterm now supports the existence of a user configuration file as a supplement to the theme configuration file. The default name for this file is user.cfg, and it follows the exact same syntax as any other configuration file. It is searched for using the same algorithm used for the theme.cfg file, and any settings in the user.cfg will override any previous values for those settings defined by the theme. Thus, it is recommended that any user.cfg files not be complete config files, but rather only contain those values which the user wishes to explicitly override.</p>
<p>NOTE: If you have a user.cfg file in the Eterm theme directory or in ~/.Eterm/, it will override <b>any</b> previous settings, even if you are running a different theme. For example, if you run the trans theme, but ~/.Eterm/themes/Eterm/user.cfg has a mode line which sets the image mode to &quot;image&quot; rather than &quot;trans,&quot; you will not get transparency. This is why user.cfg files should be kept small and only override settings that you know you want to enforce. If, on the other hand, you were running the trans theme and had a user.cfg file in the trans theme (or in ~/.Eterm/themes/trans/), that user.cfg would be found before the one in the Eterm theme.</p>
<p>Almost all command line options can be enabled/disabled in the theme's configuration file (the default is /usr/share/Eterm/themes/Eterm/theme.cfg). The next section contains details on the format and usage of the configuration file.</p>
 <h2>CONFIGURATION</h2>
<p>Since Eterm 0.9.6 is based on the concept of themes, it is vital that you have a thorough understanding of the previous section before taking on this one. The previous section and this one were written by the same person who wrote the Eterm code which handles options, config files, and themes, so it's probably the most authoritative documentation on the subject you're going to find.</p>
<p>From here on out, I will assume you've read the above text and know how to change the default value for the theme. It is highly recommended that you have a copy of the Eterm theme config file that comes with Eterm handy while you read this documentation.</p>
<p>Okay, first the general idea. The theme.cfg file is composed of comments and non-comments. Comments begin with a pound sign and continue to the end of the line. Lines of whitespace are also ignored. The rest of the file is the config stuff, which is divided into sections (called &quot;contexts&quot;) and variables (called &quot;attributes&quot;). There are several contexts which are listed below in sections. Each attribute must be inside a certain context to be valid. For instance, while the &quot;foreground&quot; attribute is perfectly acceptable in the color context, it would be rejected if found in, say, the toggles context. This allows for better organization of the config file as well as for multiple contexts to have attributes of the same name (like the <b>scrollbar</b> attributes in the color and toggles section).</p>
<p>Each context must be enclosed in a begin...end pair that specifies the type of section. The statement &quot;begin toggles&quot; starts the toggles context, and the next &quot;end&quot; statement would terminate it. (You'll notice that some &quot;end&quot; statements have the context name after them. This is for readability only; any text after the word &quot;end&quot; is ignored.)</p>
<p>The rest of this section will contain a step-by-step analysis of the config file, including what can go in each section. Note that some attributes (and even entire contexts) may not be available depending on what support was compiled into Eterm by the person who built it.</p>
<dl> 
<dt>MAGIC NUMBER</dt> 
<dd> <p>The first line of the config file must contain a &quot;magic number&quot; type line that lets Eterm verify that it's reading an Eterm config file and not something else (like an Enlightenment 0.13 and earlier config file). The line should look like this:</p> <p>&lt;Eterm-VERSION&gt;</p> <p>where VERSION is the Eterm version for which the config file is intended. For example, config files written for Eterm 0.9 should have &quot;&lt;Eterm-0.9&gt;&quot; as their first line, followed immediately by a newline.</p> </dd> 
<dt>COLOR CONTEXT</dt> 
<dd> <p>This context contains color specifications. With the exception of the terminal colors 0-15, all <i>color</i>s should be either a valid color name or an RGB string as outlined in the <i>X11</i>(7) man page.</p>  </dd>
</dl>
<p><b>foreground</b><i> color</i></p><p>Use <i>color</i> for the foreground (text) color.</p>
<p><b>background</b><i> color</i></p>
<p>Use <i>color</i> for the background color.</p>
<p><b>cursor</b><i> color</i></p>
<p>Use <i>color</i> for the cursor color.</p>
<p><b>cursor_text</b><i> color</i></p>
<p>Use <i>color</i> for the cursor text color.</p>
<p><b>pointer</b><i> color</i></p>
<p>Use <i>color</i> for the mouse pointer color.</p>
<p><b>video</b> { <b>normal</b> | <b>reverse</b> }</p>
<p><b>normal</b> will not reverse the foreground and background colors. <b>reverse</b> (meaning reverse video) will.</p>
<p><b>color</b><i> num</i><b> </b><i>color</i></p>
<p>Set terminal color <i>num</i> (0-15) to the color name, string, or set of 3 decimal/hex/octal RGB values specified by <i>color</i>.</p>
<p><b>color</b> { <b>bd</b> | <b>ul</b> } <i>color</i></p>
<p>Set terminal bold <b> </b>(<b>bd</b>) or underline (<b>ul</b>) color to the color name, string, or set of 3 decimal/hex/octal RGB values specified by <i>color</i>.</p> 
<dl> 
<dt>ATTRIBUTES CONTEXT</dt> 
<dd> <p>This context contains X11 attributes. Most of these are dependent upon the cooperation of the window manager.</p>  </dd>
</dl>
<p><b>geometry</b><i> geom</i></p><p>Use the geometry string <i>geom</i> to specify the startup geometry. <i>geom</i> should be in the format <b> </b><i>W</i><b>x</b><i>H+X+Y</i> where <i>W</i> is the width, <i>H</i> is the height, and <i>+X</i> and <i>+Y</i> are the X and Y offsets. If the signs on <i>X</i> and <i>Y</i> are positive, the coordinates are offsets (in pixels) from the left and top, respectively, of the screen. If the signs are negative, the offsets are relative to the right and bottom of the screen, respectively.</p>
<p><b>title</b><i> title</i></p>
<p>Use <i>title</i> as the text in the title bar of the Eterm window.</p>
<p><b>name</b><i> name</i></p>
<p>Use <i>name</i> as the resource name of the Eterm window.</p>
<p><b>iconname</b><i> name</i></p>
<p>Use <i>name</i> as the icon name of the Eterm window icon.</p>
<p><b>desktop</b><i> num</i></p>
<p>Start Eterm on desktop <i>num</i>. <b>NOTE</b>: This requires a GNOME-compliant Window Manager. Please see http://www.gnome.org/devel/gnomewm/ for more information on the <b>_WIN_WORKSPACE</b> property and how to support it.</p>
<p><b>scrollbar_type</b><i> type</i></p>
<p>Use a scrollbar with the <i>type</i> style. <i>type</i> can be any of <b>motif</b>, <b>xterm</b>, or <b>next</b>.</p>
<p><b>scrollbar_width</b><i> num</i></p>
<p>Use a scrollbar that is <i>num</i> pixels wide.</p>
<p><b>font</b><i> num</i><b> </b><i>font</i> <br/> <b>font bold </b><i>font</i></p>
<p>Set the <i>num</i>th font, or the <b>bold</b> font, to <i>font</i>.</p>
<p><b>font default</b><i> num</i></p>
<p>Specifies that the <i>num</i>th font should be considered the &quot;default&quot; font.</p>
<p><b>font proportional</b><i> boolean</i></p>
<p>Specifies that the font in use is proportional and requests standard deviation-based character cell spacing. Terminals must use fixed-width character cells to maintain proper columnal alignment, even when proportionally-spaced fonts are in use. Some proportionally-spaced fonts vary greatly between the minimum and maximum character widths. This option chooses a character cell size which is up to two standard deviations above the average character width but will not exceed the maximum width of the largest glyph. Note that characters larger than the chosen cell width will overwrite (or be overwritten by) other characters and may tend to leave pixel droppings. This behavior is an expected side-effect of an imperfect scenario. If you object to this behavior, do not use this option.</p>
<p><b>font fx</b><i> effects</i></p>
<p>Specifies the effects to apply to the terminal window font. The value of <i>effects</i> is a single string containing a series of corner/color pairs. These pairs define toward which corner a drop shadow of each character should be made, and what color that shadow will be. The corner is specified first using the following keywords: <b>top_left</b> or <b>tl</b>, <b>top_right</b> or <b>tr</b>, <b>bottom_left</b> or <b>bl</b>, and <b>bottom_right</b> or <b>br</b>. Each corner specifier is then followed by a color.</p><p>There are also several shortcuts for doing common effects. You can get a single-color outline by using the keyword <b>outline</b> followed by a color. A single-color drop shadow is also available using the keyword <b>shadow</b> followed by an optional corner specifier <b></b>(<b>bottom_right</b> being the default) and a color. For a 3-D embossed look, use <b>emboss</b><i> dark_color</i> <i>light_color</i>. The opposite effect, a carved-out look, can be obtained with <b>carved</b><i> dark_color</i> <i>light_color</i>. (Of course, with those last two, the 3-D look will only work if you choose the light and dark colors wisely.)</p>
<p>Finally, for no font effects at all, simply specify the keyword <b>none</b>.</p>
<p>The default value is <b>bottom_right black</b> which yields a black drop shadow, greatly improving the visibility of lightly-colored fonts on top of light spots in a background image. Note that font effects are not active in solid color mode.</p> 
<dl> 
<dt>IMAGECLASSES CONTEXT</dt> 
<dd> <p>This context contains global image attributes. It also provides the parent context for defining images via the &quot;image&quot; context.</p>  </dd>
</dl>
<p><b>icon</b><i> filename</i></p><p>Use <i>filename</i> as the icon image for the Eterm window. <i>filename</i> can be an absolute path, relative to the current theme, or relative to one of the directories in the <b>path</b> attribute listed below.</p>
<p><b>cache</b><i> num</i></p>
<p>Sets the Imlib2 cache size to <i>num</i> bytes. The default is 0.</p>
<p><b>path</b><i> directory_list</i></p>
<p>Specifies a colon-delimited list of directories relative to which Eterm should search for image and menu files. The syntax for <i>directory_list</i> is precisely the same as that of the <b>$PATH</b> environment variable in UNIX shells.</p>
<p><b>anim</b><i> interval</i><b></b><i> images ...</i></p>
<p>Specifies an animation list to be use in cycling the background pixmap. The <i>interval</i> defines the delay, in seconds, between updates of the background. This should be set to a reasonable value to insure that Eterm doesn't spend all its time rendering backgrounds. All the <i>images</i> specify background images and have the same syntax as the <b>-P</b> option above, including the optional geometry string.</p> 
<dl> 
<dt>IMAGE CONTEXT</dt> 
<dd> <p>This context defines all the attributes of a particular image. There can be (and usually are) several image contexts per theme, one for each class of image.</p>  </dd>
</dl>
<p><b>type</b><i> class</i></p><p>Specifies the type, or <i>class</i>, of the image that is going to be defined in that context. This MUST be the first attribute defined in the image context. Valid classes are: <b>background</b>, <b>trough</b>, <b>anchor</b>, <b>up_arrow</b>, <b>down_arrow</b>, <b>left_arrow</b>, <b>right_arrow</b>, <b>menu</b>, <b>menuitem</b>, <b>submenu</b>, <b>button</b>, and <b>buttonbar</b>. Note that the left and right arrows, while valid, don't do anything just yet. All the subsequent attributes up to the next <b>type</b> definition will be applied to that image class.</p> 
<p><b>mode</b> <i>initial_mode</i> [ <b>allow</b> <i>allowed_modes</i> ]</p><p>Specifies the initial mode for this image class as well as the modes which the image class is allowed to use. <i>initial_mode</i> is the mode that the image will have on startup (unless overridden by command-line options. <i>allowed_modes</i> is a list of one or more modes. The image will be prevented from switching to any mode not listed in the <b>allow</b> section. If the <b>allow</b> section is omitted entirely, the image will never be permitted to change from the <i>initial_mode</i>. If no <b>mode</b> line is specified for an image class, the default is equivalent to <b>mode solid allow solid</b>. Valid mode names are <b>image</b> (to use an image), <b>trans</b> (for transparency), <b>viewport</b> (for viewport mode), <b>auto</b> (for auto mode, which requires Enlightenment 0.16 or better), and <b>solid</b> (which is a solid color only).</p> 
<p><b>state</b> { <b>normal</b> | <b>selected</b> | <b>clicked</b> | <b>disabled</b> }</p><p>This sets the state of the image you are about to define. Up until the next <b>state</b> attribute that is encountered (or until you change types), all attributes will apply to that particular state of the image. You should at minimum define the <b>normal</b> state of the image. It will be used as the default if the attributes for the other states are not specified. However, each image state has self-contained options. Therefore, if you define multiple states for an image class, you must define ALL attributes needed by that state. The sample themes supplied with Eterm demonstrate how to define 1-, 2-, 3-, and 4-state images.</p>
<p>The above attributes affect the image class as a whole. All remaining attributes in this context affect only the current state of the image class.</p> 
<p><b>color</b><i> fg</i><b> </b><i>bg</i></p><p>Sets the foreground and background colors for this imageclass. The foreground color is used for text, and the background color is used for the object itself. If an invalid color is specified, the default value for <i>fg</i> is white, and the default for <i>bg</i> is black.</p> 
<p><b>file</b><i> filename</i></p><p>Sets the filename from which to load the image file. This is used for the <b>image</b> mode. If you allow the image mode for your image, don't forget to supply an image file! Note that you can also supply an image geometry string here by adding an <b>@</b> symbol and the geometry string to the end of the filename. See below for the syntax of the geometry string. <i>filename</i> must be an absolute path or a path relative to one of the directories in the <b>path</b> attribute. Note that the image is verified and loaded when this attribute is encountered during parsing.</p> 
<p><b>geom</b><i> image_geometry</i></p><p>Specifies the geometry and geometry-related operations which are to be applied to the image. This attribute only applies to image classes using the <b>image</b> mode. Image geometry is specified as <i>w</i><b>x</b><i>h</i><b>+</b><i>x</i><b>+</b><i>y</i><b>:</b><i>ops</i> where <i>w</i> and <i>h</i> are the horizontal/vertical scaling percentages, <i>x</i> and <i>y</i> are the horizontal/vertical alignment percentages, and <i>ops</i> is a colon-delimited list of operations: <b>tiled</b> (to tile the image), <b>propscaled</b> (for proportional scaling). Note that these operations can be combined for various effects.</p> 
<p><b>cmod</b> { <b>image</b> | <b>red</b> | <b>green</b> | <b>blue</b> } <i>brightness</i> [ <i>contrast</i> [ <i>gamma</i> ] ]
<br/>
<b>colormod</b> { <b>image</b> | <b>red</b> | <b>green</b> | <b>blue</b> } <i>brightness</i> [ <i>contrast</i> [ <i>gamma</i> ] ]</p><p>Specifies a color modifier to apply to the image. The second keyword determines whether the modifier will be applied to the image overall, the red values, the green values, or the blue values. Each of the three parameters is a number greater than or equal to 0. The numbers can be specified as decimal, octal (if preceded by &quot;0&quot;), or hexadecimal (if preceded by &quot;0x&quot;). A value of 256 (0x100) represents 100%, or &quot;leave that value unchanged.&quot; 0 represents 0%, 512 (0x200) is 200%, etc. However, be aware that overflow can occur with excessively high values. Only the <i>brightness</i> value is required for this option. Keep in mind, though, that you must specify <i>brightness</i> with <i>contrast</i>, and both of these with <i>gamma</i>.</p> 
<p><b>border</b><i> left right top bottom</i></p><p>Specifies that the image has borders which should not be scaled with the rest of the image. This is primarily used for images that have a beveled look, so that the bevel will not end up getting scaled and lose the bevel effect. All four parameter values are in pixels, just like the equivalent options for E themes and Gtk+ pixmap themes.</p> 
<p><b>bevel</b> { <b>up</b> | <b>down</b> } <i>left right top bottom</i></p><p>Adds a bevel to an image class. This can be done to any image class using the <b>image</b> or <b>trans</b> modes. The parameters are pixel values which represent the width of each edge of the bevel. This is especially useful if you want to use tiled images or transparency for the arrow or anchor scrollbar widgets, or for menus.</p> 
<p><b>padding</b><i> left right top bottom</i></p><p>This is used only for the <b>submenu</b> image class. It defines the amount of pixels on each side to reserve so that the text will not overwrite part of the image. Works just like the same option in Enlightenment themes.</p> 

<dl> 
<dt>MENU CONTEXT</dt> 
<dd> <p>This context is used to create a menu. There is one instance of this context per menu, and the menus should be defined in submenu-menu order; i.e., any menu that refers to another menu (as its submenu) should be defined after the submenu is defined. Within the menu context, there should be a menuitem subcontext for each menu item (with the exception of the shorthand for separators).</p>  </dd>
</dl>
<p><b>title</b><i> menu_title</i></p><p>This specifies the title for the menu to be defined. This MUST be the first attribute given after the &quot;begin menu&quot;. The title must be unique amongst all the menus. It may contain spaces, but don't forget to enclose it in single or double quotes if it does. Any future references to the menu will use the title.</p> 
<p><b>font</b><i> font_name</i></p><p>Tells Eterm to use <i>font_name</i> as the font for this menu. If not given, the default terminal font is used.</p> 
<p><b>sep</b> or <b>-</b></p><p>These symbols can be used as shorthand to insert a separator into the menu.</p> 

<dl> 
<dt>MENUITEM CONTEXT</dt> 
<dd> <p>This is a subcontext of the menu context which creates a single item for a menu. There can be (and usually are) several menuitem contexts per menu.</p>  </dd>
</dl>
<p><b>text</b><i> label</i></p><p>This is the text that is displayed for this menuitem. It is left-justified in the menu window. It can have spaces, but enclose <i>label</i> in quotes if it does.</p> 
<p><b>rtext</b><i> label</i></p><p>This is text which is right-justified next to the menuitem text. This is generally used to show what keystrokes correspond to a particular menu item, like &quot;C-x C-c&quot; for the &quot;Exit&quot; menuitem in an Emacs menu.</p> 
<p><b>action</b> { <b>string</b> | <b>echo</b> | <b>submenu</b> | <b>script</b> } <i>param</i><i></i>
<br/>
<b>action separator</b></p><p>Specifies the action to occur when the menuitem is chosen. If you specify <b>separator</b>, nothing else is needed. The other action types require a parameter, <i>param</i>. <b>string</b> specifies a string to be sent to Eterm for handling (escape codes, for example). <b>echo</b> specifies a string to be sent to the client program (for sending commands to a shell, or keystrokes to an application like emacs or mutt). If you use either of these action types, <i>param</i> will be parsed for escape codes (\a, C-, and the like) before being sent. <b>submenu</b> specifies a submenu which should be displayed when this item is selected, and <i>param</i> is the title of the submenu to show. The submenu must have already been defined. The <b>script</b> action type executes the Eterm-builtin script contained in <i>param</i>. See the section below for more details on the builtin Eterm functions allowed for this action type.</p> 

<dl> 
<dt>ACTION CONTEXT</dt> 
<dd> <p>Actions are key or mouse button bindings which activate certain behaviors. Any action that can be triggered through an escape code can be bound to a key or mouse button, with or without modifiers. You can also bind menus to keystrokes or mouse buttons.</p>  </dd>
</dl>
<p><b>bind</b> [ <i>modifiers</i> ] { <i>keysym</i> | <i>button</i> } <b>to</b> { <b>string</b> | <b>echo</b> | <b>menu</b> | <b> script </b> } <i>param</i></p><p>Binds a <i>keysym</i> or a mouse <i>button</i> to an action. The action syntax follows the keyword <b>to</b> and is identical to the syntax used for menus (see above). There can be any number of <i>modifiers</i> (so long as the combination is reasonable) but only one <i>keysym</i> or <i>button</i>. Valid <i>modifiers</i> are <b>ctrl</b>, <b>shift</b>, <b>lock</b>, <b>mod1</b> through <b>mod5</b>, <b>alt</b>, <b>meta</b>, and <b>anymod</b> (which allows any modifier). If none are given, the keypress must not have modifier keys in use or the action will not be triggered. Use <b>anymod</b> to allow any arbitrary modifier key to be used. The <i>keysym</i> can be given in text (case-sensitive) or as a hex number. <i>button</i>s should be specified as <b>button1</b> through <b>button5</b>. Also note that <b>alt</b> and <b>meta</b> will be equivalent to one or more of <b>mod1</b> through <b>mod5</b>, as well as perhaps each other, based on your modifier settings. You can view these settings using <b>xmodmap -pm</b>. See also the <b>alt_mod</b> and <b>meta_mod</b> options below.</p> 

<dl> 
<dt>BUTTON_BAR CONTEXT</dt> 
<dd> <p>The buttonbar is an addition to Eterm 0.9.1 which allows users to have a fully-customizeable buttonbar at the top or bottom of each terminal window. Buttons on the buttonbar can be used just like menuitems; they can popup menus (like a menubar), or they can activate any other action a menuitem can.</p>  </dd>
</dl>
<p><b>font</b><i> font</i></p><p>Specifies the font in which button labels will be displayed.</p>
<p><b>dock</b> { <b>top</b> | <b>bottom</b> | <b>no</b> } </p>
<p>Specify whether or not to dock the buttonbar, and if so, whether to dock it at the top or the bottom of the Eterm window. Note that only <b>top</b> and <b>bottom</b> are currently enabled.</p>
<p><b>visible</b><i> boolean</i></p>
<p>Toggle whether or not this particular buttonbar will be visible on startup.</p>
<p><b>button</b> [ <i>text</i> ] [ <b>icon</b> <i>filename</i> ] <b>action</b> { <b>string</b> | <b>echo</b> | <b>menu</b> | <b> script</b> } <i>param</i></p>
<p>Binds an action to a button. The usage of <i>param</i> and the action types work the same here as they do for menuitems. Also note that you may specify some <i>text</i> or an <b>icon</b> or both, but you cannot omit both.</p> 
<dl> 
<dt>MULTICHAR CONTEXT</dt> 
<dd> <p>Behavior for multi-byte fonts and encodings are defined here. This context does not exist by default.</p>  </dd>
</dl>
<p><b>encoding</b> { <b>eucj</b> | <b>sjis</b> | <b>euckr</b> | <b>big5</b> | <b>gb</b> | <b>iso-10646</b> }</p><p>Specifies the encoding method. Patches to support other encoding methods are encouraged.</p> 
<p><b>font</b><i> num</i><b> </b><i>font</i></p><p>Set the <i>num</i>th multichar font to <i>font</i>.</p> 

<dl> 
<dt>XIM CONTEXT</dt> 
<dd> <p>This context controls locale-based behavior.</p>  </dd>
</dl>
<p><b>input_method</b><i> input_method</i></p><p>Specify your input method program of choice.</p> 
<p><b>preedit_type</b> { <b>OverTheSpot</b> | <b>OffTheSpot</b> | <b>Root</b> }</p><p>Specify your preedit type of choice.</p> 

<dl> 
<dt>ESCREEN CONTEXT</dt> 
<dd> <p>This context allows for customizations specific to Escreen mode. See the Escreen section below for more details.</p>  </dd>
</dl>
<p><b>url</b><i> protocol</i><b>://</b><i>user</i><b>@</b><i>host</i><b>:</b><i>port</i><b>/</b><i>params</i></p><p>Connect to (or create) a particular screen session via a URL-type construct. Standard URL rules apply. The <i>protocol</i> should be either <b>screen</b> (the default) or <b>twin</b>. If <i>user</i>, <i>host</i>, and/or <i>port</i> are specified, an ssh connection is made to the remote server using the given login information. The default is to create/attach to a local session.</p><p>Any <i>params</i> that are given are passed directly to the underlying protocol and are separated from each other by a plus sign <b></b>(<b>+</b>).</p> 
<p><b>firewall</b><i> localport</i><b>:</b><i>firewall</i><b>:</b><i>remoteport</i></p><p>Bounce the connection through a firewall via ssh.</p> 
<p><b>delay</b><i> secs</i></p><p>Specify the amount of time to wait before sending the screen/twin initialization sequence. This is required to insure that the remote session has been established prior to sending the init sequence.</p> 
<p><b>bbar_font</b><i> font</i></p><p>Font to use for the Escreen buttonbar. The default is <b>-*-helvetica-medium-r-normal--10-*-*-*-p-*-iso8859-1</b>.</p> 
<p><b>bbar_dock</b> { <b>top</b> | <b>bottom</b> | <b>no</b> }</p><p>Dock the Escreen buttonbar as specified. Note that only <b>top</b> and <b>bottom</b> are currently enabled.</p> 

<dl> 
<dt>TOGGLES CONTEXT</dt> 
<dd> <p>This context contains boolean variables which can be toggled on or off. Valid values for the attributes in this section are &quot;yes&quot;, &quot;on&quot;, &quot;1&quot;, and &quot;true&quot; to turn the option on, or &quot;no&quot;, &quot;off&quot;, &quot;0&quot;, or &quot;false&quot; to turn the option off. These values are denoted by <i>boolean</i>. They all default to false unless otherwise noted.</p>  </dd>
</dl>
<p><b>map_alert</b><i> boolean</i></p><p>If true, Eterm will un-iconify itself when it receives a beep (ASCII 0x07).</p>
<p><b>visual_bell</b><i> boolean</i></p>
<p>If true, Eterm will flash rather than sending a beep.</p>
<p><b>login_shell</b><i> boolean</i></p>
<p>If true, Eterm will prepend '-' to the shell name when calling it. Depending on your shell, this may modify its startup behavior.</p>
<p><b>scrollbar</b><i> boolean</i></p>
<p>This turns on and off the display of the scrollbar. Default is on.</p>
<p><b>utmp_logging</b><i> boolean</i></p>
<p>If true, Eterm will attempt to make an entry in the utmp file to record the login information. Eterm may need to run privileged to do this.</p>
<p><b>meta8</b><i> boolean</i></p>
<p>Toggles the interpretation of the Meta key setting the 8th bit in a character.</p>
<p><b>iconic</b><i> boolean</i></p>
<p>If true, Eterm will launch as an icon.</p>
<p><b>home_on_output</b><i> boolean</i></p>
<p>Zoom to the bottom of the scrollback buffer on output.</p>
<p><b>home_on_input</b><i> boolean</i></p>
<p>Zoom to the bottom of the scrollback buffer on input.</p>
<p><b>no_input</b><i> boolean</i></p>
<p>If true, Eterm will not accept any keyboard input and will ask the window manager to not allow it to be focused.</p>
<p><b>scrollbar_floating</b><i> boolean</i></p>
<p>If true, the scrollbar will have no trough.</p>
<p><b>scrollbar_right</b><i> boolean</i></p>
<p>If true, Eterm will put the scrollbar on the right of the window (default is left).</p>
<p><b>scrollbar_popup</b><i> boolean</i></p>
<p>If true, Eterm will hide the scrollbar when the Eterm window loses focus and restore it when focus is regained. Default is to not change the scrollbar state based on focus.</p>
<p><b>borderless</b><i> boolean</i></p>
<p>If true, Eterm will run with no window borders. This also means that the window can not be moved or resized. You will want to specify a <b>geometry</b> with this attribute.</p>
<p><b>double_buffer</b><i> boolean</i></p>
<p>Rather than drawing text directly onto the window, this causes Eterm to allocate an additional pixmap the size of the terminal window into which the background *and* the text are rendered. This pixmap is then set as the window background. Double-buffering uses additional memory in the X server, but it allows Eterm to ignore expose events so redraws are faster.</p>
<p><b>no_cursor</b><i> boolean</i></p>
<p>If true, Eterm will not display a text cursor.</p>
<p><b>pause</b><i> boolean</i></p>
<p>After the child process terminates, Eterm will wait for a keypress before exiting.</p>
<p><b>xterm_select</b><i> boolean</i></p>
<p>Duplicate's xterm's treatment of cutchars. The only real difference is what happens when you double click on a single cutchar between two words. If this option is on, only that single character gets selected. If it is off, that character is selected along with the two words. The latter behavior is useful for double-clicking on the space between someone's first and last names, or the @ sign in an e-mail address, etc.</p>
<p><b>select_line</b><i> boolean</i></p>
<p>If true, this attribute causes a triple click to select the entire line from beginning to end. If false (default), a triple-click selects from the current word to the end of the line.</p>
<p><b>select_trailing_spaces</b><i> boolean</i></p>
<p>If true, this attribute causes spaces at the end of a line to be included as part of the selection text when selecting. The default is to strip these trailing spaces.</p>
<p><b>report_as_keysyms</b><i> boolean</i></p>
<p>Reports certain keystrokes as keysyms and modifiers rather than escape sequences. <b>NOTE:</b> This option is intended for use only with programs that support this special Eterm mode. Do not enable it unless you are executing a program which uses this mode.</p>
<p><b>itrans</b><i> boolean</i> <br/> <b>immotile_trans</b><i> boolean</i></p>
<p>Toggles the immotile transparency optimization for transparent Eterm windows. Note that this does NOT activate transparency; you must still activate &quot;trans&quot; mode for the background image. This option should be used on transparent windows which are shaded or tinted and which do not move around on the desktop much. See the <b>Mon Mar 6 21:11:13 PST 2000</b> ChangeLog entry for a more detailed explanation.</p>
<p><b>buttonbar</b><i> boolean</i></p>
<p>Toggle the display of all buttonbars.</p>
<p><b>resize_gravity</b><i> boolean</i></p>
<p>If true, Eterm will automatically detect the nearest corner, and font-change resizes will cause the Eterm window to gravitate toward that corner.</p>
<p><b>overstrike_bold</b><i> boolean</i></p>
<p>If true (default), Eterm will simulate a bold font by printing each character twice, offsetting the second pass by one pixel. This makes the characters seem thicker without the need for a special font. You may wish to disable this if you use a specific color for bold.</p>
<p><b>bold_brightens_foreground</b><i> boolean</i></p>
<p>If true (default), Eterm will use the &quot;bold&quot; ANSI color attribute to brighten the foreground color by using the high-intensity colors (8 through 15) rather than the low-intensity colors (0 through 7). Note that having a specific color selected for bold will override this.</p>
<p><b>blink_brightens_background</b><i> boolean</i></p>
<p>If true (default), Eterm will use the &quot;blink&quot; ANSI color attribute to brighten the background color by using the high-intensity colors (8 through 15) rather than the low-intensity colors (0 through 7).</p>
<p><b>colors_suppress_bold</b><i> boolean</i></p>
<p>If true (default), any colored text (that is, any text not rendered using the default foreground color) will not be given any other special treatment for bolding (e.g., bold font or bold overstrike).</p>
<p><b>sticky</b><i> boolean</i></p>
<p>If true, Eterm will make its window sticky (shows on all desktops).</p> 
<dl> 
<dt>KEYBOARD CONTEXT</dt> 
<dd> <p>This context contains keyboard-related configuration options.</p>  </dd>
</dl>
<p><b>smallfont_key</b><i> keysym</i></p><p>Specify a keysym to decrease the font size. Default is Shift and the - key on the keypad. Ctrl-&lt; or Meta-&lt; may also work (if you #define one of the hotkeys in src/feature.h).</p>
<p><b>bigfont_key</b><i> keysym</i></p>
<p>Specify a keysym to increase the font size. Default is Shift and the + key on the keypad. Ctrl-&gt; or Meta-&gt; may also work (if you #define one of the hotkeys in src/feature.h).</p>
<p><b>keysym</b><i> keysym</i><b> </b><i>string</i></p>
<p>Define keysym <i>keysym</i> to send <i>string</i> instead of its default. <i>keysym</i> must be between 0xff00 and 0xffff or Eterm will complain.</p>
<p><b>meta_mod</b><i> num</i></p>
<p>Specify which X modifier (1-5) to treat as the Meta key. See <i><a href="/docs/linux/man/1-xmodmap/">xmodmap</a></i>(1) and the output of <b>xmodmap -pm</b> for more details.</p>
<p><b>alt_mod</b><i> num</i></p>
<p>Same as <b>meta_mod</b>, but for the Alt key.</p>
<p><b>numlock_mod</b><i> num</i></p>
<p>Same as <b>meta_mod</b>, but for the NumLock key.</p>
<p><b>greek</b><i> boolean</i> <b> </b>{ <b>iso</b> | <b>ibm</b> }</p>
<p>Turn on/off greek keyboard support, and set which greek mode to use.</p>
<p><b>app_keypad</b><i> boolean</i></p>
<p>Turn on/off application keypad mode on startup.</p>
<p><b>app_cursor</b><i> boolean</i></p>
<p>Turn on/off application cursor key mode on startup.</p> 
<dl> 
<dt>MISC CONTEXT</dt> 
<dd> <p>This context contains miscellaneous attributes that really didn't belong anywhere else.</p>  </dd>
</dl>
<p><b>print_pipe</b><i> command</i></p><p>Set the command to which to pipe print requests (printscreen) to <i>command</i>.</p>
<p><b>save_lines</b><i> num</i></p>
<p>Set the number of lines in the scrollback buffer to <i>num</i>.</p>
<p><b>cut_chars</b><i> string</i></p>
<p>Define the characters used as word delimiters to the characters contained in <i>string</i>.</p>
<p><b>min_anchor_size</b><i> num</i></p>
<p>Sets the minimum size, in pixels, of the scrollbar anchor (the part your mouse grabs onto and moves around) to <i>num</i>.</p>
<p><b>border_width</b><i> num</i></p>
<p>Sets the width of the border between the text window and the X window to <i>num</i>.</p>
<p><b>line_space</b><i> num</i></p>
<p>Put <i>num</i> pixels' worth of space between each row of the terminal window.</p>
<p><b>finished_title</b><i> title</i></p>
<p>Specifies that <i>title</i> should be displayed in the title bar of a paused Eterm when the child process has completed.</p>
<p><b>finished_text</b><i> text</i></p>
<p>Specifies that <i>text</i> should be displayed in the terminal window of a paused Eterm when the child process has completed.</p>
<p><b>term_name</b><i> name</i></p>
<p>Use <i>name</i> as the <b>$TERM</b> environment variable, which controls which termcap/terminfo entry gets used. The default is <b>Eterm</b>.</p>
<p><b>exec</b><i> command</i></p>
<p>Rather than executing a shell, this will cause Eterm to spawn <i>command</i> as its child process. You can only have one of these!</p> 
<dl> 
<dt>BUILT-IN FUNCTIONS</dt> 
<dd> <p>Eterm has a set of built-in functions which are available in config files. Each one accepts zero or more parameters and outputs a series of zero or more words. &quot;Words&quot; are defined in shell terms; i.e., words are separated by whitespace, and single or double quotes can be used to encapsulate words which contain whitespace themselves. You also employ backquotes to execute a command whose output can become part of the config file itself or can be passed to a built-in function as its parameter list. Built-in functions and backquotes may be used anywhere their output would be valid. Built-in functions are prefixed with the <b>%</b> character.</p>  </dd>
</dl>
<p><b>%appname()</b></p><p>Returns the application name, a hyphen, and the version number. Currently this is the string <b>Eterm-0.9.6</b>.</p>
<p><b>%exec(</b><i>command</i><b>)</b></p>
<p>Executes <i>command</i> and returns the result. Basically it's exactly like using backquotes.</p>
<p><b>%get(</b><i>variable</i><b>)</b></p>
<p>Retrieve the value of a config file variable. Refer to the <b>%put()</b> function below.</p>
<p><b>%put(</b><i>variable value</i><b>)</b></p>
<p>Create a config variable named <i>variable</i> and assign it the value of <i>value</i>. The value can then subsequently be retrieved using <b>%get(</b><i>variable</i><b>)</b></p>
<p><b>%random(</b><i>params</i><b>)</b></p>
<p>This function randomly chooses one of the words which compose <i>params</i> and returns that. The default themes that come with Eterm use this function to choose random backgrounds, but backgrounds aren't the only things that can be randomized with this function. You can randomize anything...colors, toggles, fonts, tinting, etc.</p>
<p><b>%version()</b></p>
<p>Returns the version number. Currently this is the string <b>0.9.6</b>.</p> 
<dl> 
<dt>PREPROCESSING</dt> 
<dd> <p>Eterm supports the <b>%include</b><i> file</i> directive to allow for separation of the configuration information into multiple files. Eterm will load and parse <i>file</i> just like any other config file, but will treat its contents as if they replaced the directive itself.</p> <p>You may also request that the config file be run through an external preprocessor (such as m4 or cpp) before Eterm reads it. This is done via the <b>%preproc</b><i> command</i> directive. You may specify anything you like for <i>command</i> so long as it accepts input on STDIN and sends output to STDOUT. See the <b>menus.cfg</b> file in the default <b>chooser</b> theme for an example.</p>  </dd> 
<dt>SCRIPT FUNCTIONS</dt> 
<dd> <p>One of the action types which can be bound to keypresses, mouse buttons, menuitems, or buttonbar buttons is a <b>script</b>. The script must be a single word (i.e., containing no spaces or enclosed in quotes) and consists of one or more calls to the script functions below. Each call is separated from the next by a semicolon <b></b>(<b>;</b>). Function parameters are enclosed in parentheses; the parentheses are optional if no parameters are to be passed. Commas and/or whitespace separate parameters from each other.</p>  </dd>
</dl>
<p><b>copy(</b><i>buffer</i><b>)</b></p><p>Copies the current selection to the specified clipboard or cut buffer. <i>buffer</i> is either a number <b>0</b>-<b>7</b>, in which case the selection is copied to the cut buffer specified, or one of the words <b>clipboard</b>, <b>primary</b>, or <b>secondary</b> (or any initial substring thereof), in which case the selection is copied to the specified clipboard. You may omit <i>buffer</i>, in which case the default buffer is <b>primary</b> (XA_PRIMARY in Xlib-speak).</p>
<p><b>echo(</b><i>string</i><b>)</b></p>
<p>Send the specified <i>string</i> to the subcommand. Exactly equivalent to the <b>echo</b> action.</p>
<p><b>es_display(</b><i>cmd</i><b>, </b><i>params</i><b>)</b> <br/> <b></b>Aliases: <b>es_disp</b></p>
<p>This is a master function which permits manipulation of Escreen displays through the use of a series of subcommands. The specified <i>cmd</i> determines what, if any, <i>params</i> are permitted. Available subcommands are:</p><p><b>goto</b> - Switch to the specified display (0-9)
<br/>
<b>prev</b> - Switch to the previous display
<br/>
<b>next</b> - Switch to the next display
<br/>
<b>toggle</b> - Toggle display
<br/>
<b>new</b> - Create a new display. A name for the new display may be passed as a parameter, or <b>ask</b> to prompt the user for the name.
<br/>
<b>rename</b> - Change the name of the current display. A name for the new display may be passed as a parameter, or <b>ask</b> to prompt the user for the name.
<br/>
<b>kill</b> - Terminate the current (or specified) display.
<br/>
<b>watch</b> - Toggle monitoring of the current/specified display for activity.
<br/>
<b>scrollback</b> - View the scrollback for the current/specified display.</p> <p><b>es_region(</b><i>cmd</i><b>, </b><i>params</i><b>)</b> <br/> <b></b>Aliases: <b>es_reg es_win es_window</b></p>
<p>This is a master function which permits manipulation of Escreen display regions through the use of a series of subcommands. The specified <i>cmd</i> determines what, if any, <i>params</i> are permitted. Available subcommands are:</p><p><b>goto</b> - Switch to the specified region (0-9)
<br/>
<b>prev</b> - Switch to the previous region
<br/>
<b>next</b> - Switch to the next region
<br/>
<b>toggle</b> - Toggle region
<br/>
<b>new</b> - Create a new region. A name for the new region may be passed as a parameter, or <b>ask</b> to prompt the user for the name.
<br/>
<b>rename</b> - Change the name of the current region. A name for the new region may be passed as a parameter, or <b>ask</b> to prompt the user for the name.
<br/>
<b>kill</b> - Terminate the current (or specified) region.
<br/>
<b>only</b> - Maximize the current/specified region to the full display.
<br/>
<b>watch</b> - Toggle monitoring of the current/specified region for activity.
<br/>
<b>scrollback</b> - View the scrollback for the current/specified region.</p> <p><b>es_statement(</b><i>statement</i><b>)</b></p>
<p>Execute an Escreen (screen/twin) command directly.</p>
<p><b>es_reset()</b> <br/> <b></b>Aliases: <b>es_rst</b></p>
<p>Reset the Escreen session</p>
<p><b>exec_dialog(</b><i>command</i><b>)</b></p>
<p>The same as <b>exec</b>/<b>spawn</b>, but this function presents the user with a dialog box in which she can edit/confirm the command to be run and specify additional parameters if needed.</p>
<p><b>exit(</b><i>message</i><b>)</b> <br/> <b>exit(</b><i>code</i><b>)</b> <br/> <b></b>Aliases: <b>die quit</b></p>
<p>Exit Eterm with an optional <i>message</i> or an integer return <i>code</i>. Either parameter may be specified, but not both. If neither is specified, a <i>code</i> of <b>0</b> (zero) is the default.</p>
<p><b>kill(</b><i>signal</i><b>)</b></p>
<p>Sends the specified signal to Eterm's primary child process (either your shell, or whatever you specify for Eterm to execute). For the time being, <i>signal</i> must be numeric. <b>SIGTERM</b> is the default if <i>signal</i> is omitted.</p>
<p><b>msgbox(</b><i>message</i><b>)</b></p>
<p>Displays a small dialog box containing <i>message</i> and waits for a keypress before continuing.</p>
<p><b>nop()</b></p>
<p>Does absolutely nothing except waste time. :-)</p>
<p><b>paste(</b><i>buffer</i><b>)</b></p>
<p>Pastes the contents of the specified clipboard or cut buffer into the terminal window. <i>buffer</i> is either a number <b>0</b>-<b>7</b>, in which case the selection is pasted from the cut buffer specified, or one of the words <b>clipboard</b>, <b>primary</b>, or <b>secondary</b> (or any initial substring thereof), in which case the contents of the specified clipboard are pasted. You may omit <i>buffer</i>, in which case the default buffer is <b>primary</b> (XA_PRIMARY in Xlib-speak).</p>
<p><b>save(</b><i>type</i><b>, </b><i>filename</i><b>)</b></p>
<p>Save the current theme/user configuration. <i>type</i> can be either <b>user</b> or <b>theme</b>; the default is <b>user</b>. <i>filename</i> is the file to which the settings should be saved. It may contain a path which is either absolute or relative to the theme directory. The default filename for <b>user</b> is <b>user.cfg</b>, and the default filename for <b>theme</b> is <b>theme.cfg</b>.</p>
<p><b>save_buff(</b><i>filename</i><b>)</b></p>
<p>Dumps the contents of the scrollback buffer to the specified file.</p>
<p><b>scroll(</b><i>n</i><b>)</b></p>
<p>Scrolls backward or forward in the scrollback buffer. <i>n</i> is a floating point number followed by an optional unit specifier. The unit specifier is one of: <b>lines</b> or <b>l</b>; <b>pages</b> or <b>p</b>; or <b>buffers</b> or <b>b</b>. The floating point number may be separated from the unit specifier by whitespace or a comma, but it is not required. The floating point number should be positive to scroll down (forward) and negative to scroll up (backward). For example, the key sequence Shift-PgUp is equivalent to <b>scroll(-1p)</b>. You may also specify fractional quantities, such as <b>scroll(0.5p)</b> to scroll down half a page. The default unit if not specified is <b>lines</b>.</p>
<p><b>search(</b><i>str</i><b>)</b></p>
<p>Presents a dialog box into which the user may enter a search term. The default value is set to <i>str</i>. All occurrences of the specified search string are highlighted in the scrollback buffer, and Eterm jumps back to the most recent one. Searching again with the same keyword will clear the previous highlighting.</p>
<p><b>spawn(</b><i>command</i><b>)</b> <br/> <b></b>Aliases: <b>exec</b></p>
<p>Spawns a secondary child process to execute <i>command</i>, or <b>Eterm</b> if no value is passed.</p>
<p><b>string(</b><i>string</i><b>)</b></p>
<p>The specified <i>string</i> is parsed via Eterm. This is exactly identical to the <b>string</b> action.</p>
  <h2>ESCREEN</h2>
<p>Escreen is a screen/twin interface layer which allows Eterm to interoperate with GNU <b>screen</b> and with Massimiliano Ghilardi's <b>twin</b> software. This allows Eterm to support multiple subshell sessions within a single window. On the surface, this feature works similarly to the &quot;tabbed&quot; sessions offered by programs like <b>konsole</b> and <b>multi-gnome-terminal</b>. However, Escreen has the advantage of being an interface to existing software, thus providing additional capabilities like multiple regions per display, detach/reattach capability, seamless remote session support, firewall support, and more.</p>
<p>Escreen support is still somewhat experimental and is thus not compiled into Eterm by default. To enable it, you must compile with <b>--enable-escreen</b> and/or <b>--enable-etwin</b> (depending on whether you have screen, twin, or both). If you installed from a package, you can use <b>Eterm --version</b> and check for either <b>+ESCREEN</b> (enabled) or <b>-ESCREEN</b> (disabled).</p>
<p>For best results, if you wish to use Escreen mode, do so by invoking Eterm with the Escreen theme <b></b>(<b>Eterm -t Escreen</b>). This theme supplies default key bindings, the basic Escreen menu, color definitions, etc. for use by the Escreen engine. Most importantly, it supplies the required <b>url</b> parameter in order to invoke Escreen mode.</p>
<p>Consult the README.Escreen file for more in-depth discussion of Escreen mode.</p>
 <h2>AUTHORS</h2>
<p>Michael Jennings (mej@eterm.org)</p>
 <h2>URL(s)</h2>
<p>Eterm Home Page -- http://www.eterm.org/ <br/> Author's Home Page -- http://www.kainx.org/</p>
