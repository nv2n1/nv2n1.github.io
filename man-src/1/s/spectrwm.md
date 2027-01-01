---

title: "spectrwm(1)"
name: "spectrwm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spectrwm/"
description: "spectrwm – window manager for X11"
---

<p><code>spectrwm</code> – window manager for X11</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>spectrwm</code></td> <td>[<code>-c</code> <var>file</var>] [<code>-v</code>]</td> </tr>
</table><h2>OPTIONS</h2>
<dl> 
<dt><code>-c</code> <var>file</var></dt> 
<dd>Specify a configuration file to load instead of scanning for one.</dd> 
<dt><code>-d</code></dt> 
<dd>Enable debug mode and logging to stderr.</dd> 
<dt><code>-v</code></dt> 
<dd>Print version and exit.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><code>spectrwm</code> is a minimalistic window manager that tries to stay out of the way so that valuable screen real estate can be used for much more important stuff. It has sane defaults and does not require one to learn a language to do any configuration. It was written by hackers for hackers and it strives to be small, compact and fast.</p>
<p>When <code>spectrwm</code> starts up, it reads settings from its configuration file, spectrwm.conf. See the CONFIGURATION FILES section below.</p>
<p>The following notation is used throughout this page:</p>
 <dl> 
<dt><code>M</code></dt> 
<dd>Meta</dd> 
<dt><code>S</code></dt> 
<dd>Shift</dd> 
<dt>⟨<code>Name</code>⟩</dt> 
<dd>Named key or button</dd>
</dl> <p><code>spectrwm</code> is very simple in its use. Most of the actions are initiated via key or pointer button bindings. See the BINDINGS section below for defaults and customizations.</p> <h2>CONFIGURATION FILES</h2>
<p><code>spectrwm</code> looks for the user-configuration file in the following order:</p>

<ol> <li>$XDG_CONFIG_HOME/spectrwm/spectrwm.conf</li> <li>~/.config/spectrwm/spectrwm.conf (if $XDG_CONFIG_HOME is either not set or empty)</li> <li>~/.spectrwm.conf.</li>
</ol>
<p>If the user-configuration file is not found, <code>spectrwm</code> then looks for the global configuration file in the following order:</p>

<ol> <li>$XDG_CONFIG_DIRS/spectrwm/spectrwm.conf (each colon-separated directory in $XDG_CONFIG_DIRS)</li> <li>/etc/xdg/spectrwm/spectrwm.conf (if $XDG_CONFIG_DIRS is either not set or empty)</li> <li>/etc/spectrwm.conf</li>
</ol>
<p>The format of the file is</p>

<p><code><var>keyword</var> <code>=</code> <var>setting</var></code></p>
<p>Where ‘<code>=</code>’ may be replaced with ‘<code>+=</code>’ or ‘<code>-=</code>’, if supported by the option.</p>
<p>For example:</p>

<p><code>color_focus = red</code></p>
<p><code>quirk[XTerm] += FLOAT</code></p>
<p>Enabling or disabling an option is done by using 1 or 0 respectively.</p>
<p>Colors need to be specified per the <a href="/docs/linux/man/3-xquerycolor/">XQueryColor</a>(3) specification. In addition, alpha transparency may be specified via the format <code>rbga</code>:<var>red</var>/<var>green</var>/<var>blue</var>/<var>alpha</var> (8-bit hex values) For example, to specify a 50% transparent blue status bar background:</p>

<p><code>bar_color = rgba:00/00/ff/7f</code></p>
<p>Note that a compositing manager is required for alpha transparency.</p>
<p>Mark option values may be wrapped in single/double quotes to prevent whitespace trimming, specify empty strings, etc. Literal quote/backslash characters can be escaped with a backslash ‘\’, when needed.</p>
<p>Comments begin with a #. When a literal ‘<code>#</code>’ is desired in an option, then it must be escaped with a backslash, i.e. \#</p>
<p>The file supports the following keywords:</p>
<dl> 
<dt><code>autorun</code></dt> 
<dd>Launch an application in a specified workspace at start-of-day. Defined in the format <code>ws</code>[<var>idx</var>]:<var>application</var>, e.g. ws[2]:xterm launches an <a href="/docs/linux/man/1-xterm/">xterm</a>(1) in workspace 2. Specify ‘ws[-1]’ to launch applications such as desktop managers and panels in free mode to keep them always mapped. <p>Note that libswmhack.so is required for &quot;spawn-in-workspace&quot; behavior. See the SWMHACK section below for more information, tips, and workarounds if a program fails to spawn in the specified workspace.</p> </dd> 
<dt><code>bar_action</code></dt> 
<dd>External script that populates additional information in the status bar, such as battery life.</dd> 
<dt><code>bar_action_expand</code></dt> 
<dd>Process <code>bar_format</code> character sequences in <code>bar_action</code> output; default is 0.</dd> 
<dt><code>bar_at_bottom</code></dt> 
<dd>Place the statusbar at the bottom of each region instead of the top. Default is 0.</dd> 
<dt><code>bar_border</code>[<var>x</var>]</dt> 
<dd>Border color of status bar(s) on screen number <var>x</var>. Default is rgb:00/80/80.</dd> 
<dt><code>bar_border_free</code>[<var>x</var>]</dt> 
<dd>Border color of a status bar for a focused region on screen number <var>x</var> when a workspace-free window is focused. Default is rgb:80/80/00.</dd> 
<dt><code>bar_border_unfocus</code>[<var>x</var>]</dt> 
<dd>Border color of status bar(s) for unfocused region(s) on screen number <var>x</var>. Default is rgb:00/40/40.</dd> 
<dt><code>bar_border_width</code></dt> 
<dd>Set status bar border thickness in pixels. Disable border by setting to 0.</dd> 
<dt><code>bar_color</code>[<var>x</var>]</dt> 
<dd>Background color of status bar(s) on screen number <var>x</var>. <p>A comma-separated list of multiple colors can be specified. The first value is used as the default background color. Any of these colors can then be selected as a background color in the status bar through the use of the markup sequence <code>+@bg=n;</code> where n is the color index counting from 0.</p> </dd> 
<dt><code>bar_color_free</code>[<var>x</var>]</dt> 
<dd>Background color of a status bar for a focused region on screen number <var>x</var> when a workspace-free window is focused. <p>A comma-separated list of multiple colors can be specified, with the same syntax and behavior as <code>bar_color</code>. Default is rgb:40/40/00.</p> <p>Note that <code>bar_color</code> defines the background color indices that can be used in <code>bar_format</code> markup sequences and is the fallback for colors that are left unspecified in this option.</p> </dd> 
<dt><code>bar_color_selected</code>[<var>x</var>]</dt> 
<dd>Background color for selected <code>menu</code> items on screen number <var>x</var>. Defaults to the value of <code>bar_border</code>.</dd> 
<dt><code>bar_color_unfocus</code>[<var>x</var>]</dt> 
<dd>Background color of status bar(s) for unfocused region(s) on screen number <var>x</var>. <p>A comma-separated list of multiple colors can be specified, with the same syntax and behavior as <code>bar_color</code> for unfocused bar(s). Defaults to the value of <code>bar_color</code>.</p> <p>Note that <code>bar_color</code> defines the background color indices that can be used in <code>bar_format</code> markup sequences and is the fallback for colors that are left unspecified in this option.</p> </dd> 
<dt><code>bar_enabled</code></dt> 
<dd>Set default <code>bar_toggle</code> state; default is 1.</dd> 
<dt><code>bar_enabled_ws</code>[<var>x</var>]</dt> 
<dd>Set default <code>bar_toggle_ws</code> state on workspace <var>x</var>; default is 1.</dd> 
<dt><code>bar_font</code></dt> 
<dd>Fonts used in the status bar. Either Xft or X Logical Font Description (XLFD) may be used to specify fonts. Fallback fonts may be specified by separating each font with a comma. If all entries are in XLFD syntax, font set will be used. If at least one entry is Xft, Xft will be used. <p>The default is to use font set.</p> <p>If Xft is used, a comma-separated list of multiple fonts can be specified. The first entry is the default font. Any font defined here can then be selected in the status bar through the use of the markup sequence <code>+@fn=n;</code> where n is the font index counting from 0.</p> <p>Also note that <a href="/docs/linux/man/1-dmenu/">dmenu</a>(1) prior to 4.6 does not support Xft fonts.</p> <p>Xft examples:</p> <pre>bar_font = Terminus:style=Regular:pixelsize=14:antialias=true

bar_font = -*-profont-medium-*-*-*-11-*-*-*-*-*-*-*,Terminus:pixelsize=14,-*-clean-medium-*-*-*-12-*-*-*-*-*-*-*</pre> <p>Font set examples:</p> <pre>bar_font = -*-terminus-medium-*-*-*-14-*-*-*-*-*-*-*

bar_font = -*-profont-medium-*-*-*-11-*-*-*-*-*-*-*,-*-terminus-medium-*-*-*-14-*-*-*-*-*-*-*,-*-clean-medium-*-*-*-12-*-*-*-*-*-*-*</pre> <p>To list the available fonts in your system see <a href="/docs/linux/man/1-fc-list/">fc-list</a>(1) or <a href="/docs/linux/man/1-xlsfonts/">xlsfonts</a>(1) manpages. The <a href="/docs/linux/man/1-xfontsel/">xfontsel</a>(1) application can help with the XLFD setting.</p> </dd> 
<dt><code>bar_font_color</code>[<var>x</var>]</dt> 
<dd>Foreground color of the status bar(s) on screen number <var>x</var>. <p>A comma-separated list of multiple colors can be specified. The first value is used as the default foreground color. Any of these colors can then be selected as a foreground color in the status bar through the use of the markup sequence <code>+@fg=n;</code> where n is the color index counting from 0.</p> </dd> 
<dt><code>bar_font_color_free</code>[<var>x</var>]</dt> 
<dd>Foreground color of a status bar for a focused region on screen number <var>x</var> when a workspace-free window is focused. <p>A comma-separated list of multiple colors can be specified, with the same syntax and behavior as <code>bar_font_color</code>. Default is rgb:ff/ff/ff.</p> <p>Note that <code>bar_font_color</code> defines the foreground color indices that can be used in <code>bar_format</code> markup sequences and is the fallback for colors that are left unspecified in this option.</p> </dd> 
<dt><code>bar_font_color_unfocus</code>[<var>x</var>]</dt> 
<dd>Foreground color of status bar(s) for unfocused region(s) on screen number <var>x</var>. <p>A comma-separated list of multiple colors can be specified, with the same syntax and behavior as <code>bar_font_color</code> for unfocused bar(s). Defaults to the value of <code>bar_font_color</code>.</p> <p>Note that <code>bar_font_color</code> defines the foreground color indices that can be used in <code>bar_format</code> markup sequences and is the fallback for colors that are left unspecified in this option.</p> </dd> 
<dt><code>bar_font_color_selected</code>[<var>x</var>]</dt> 
<dd>Foreground color for selected <code>menu</code> items on screen number <var>x</var>. Defaults to the value of <code>bar_color</code>.</dd> 
<dt><code>bar_font_pua</code></dt> 
<dd>Specify a font to override the Unicode Private Use Area code points (U+E000 -&gt; U+F8FF, U+F0000 -&gt; U+FFFFD, U+100000 -&gt; U+10FFFD). Some fonts use these code points to provide special icon glyphs. Available only with Xft fonts.</dd> 
<dt><code>bar_format</code></dt> 
<dd>Set the bar format string, overriding <code>clock_format</code> and all of the <code>enabled</code> options. The format is passed through <a href="/docs/linux/man/3-strftime/">strftime</a>(3) before being used. It may contain the following character sequences: <table> <tr> <td><b>Character sequence</b></td> <td><b>Replaced with</b></td> </tr> <tr> <td><code>+&lt;</code></td> <td>Pad with a space</td> </tr> <tr> <td><code>+A</code></td> <td>Output of the external script</td> </tr> <tr> <td><code>+C</code></td> <td>Window class (from WM_CLASS)</td> </tr> <tr> <td><code>+D</code></td> <td>Workspace name</td> </tr> <tr> <td><code>+F</code></td> <td>Focus status indicator</td> </tr> <tr> <td><code>+I</code></td> <td>Workspace index</td> </tr> <tr> <td><code>+L</code></td> <td>Workspace list indicator</td> </tr> <tr> <td><code>+M</code></td> <td>Number of iconic (minimized) windows in workspace</td> </tr> <tr> <td><code>+N</code></td> <td>Screen number</td> </tr> <tr> <td><code>+P</code></td> <td>Window class and instance separated by a colon</td> </tr> <tr> <td><code>+R</code></td> <td>Region index</td> </tr> <tr> <td><code>+S</code></td> <td>Stacking algorithm</td> </tr> <tr> <td><code>+T</code></td> <td>Window instance (from WM_CLASS)</td> </tr> <tr> <td><code>+U</code></td> <td>Urgency hint</td> </tr> <tr> <td><code>+V</code></td> <td>Program version</td> </tr> <tr> <td><code>+w</code></td> <td>Number of windows in workspace</td> </tr> <tr> <td><code>+W</code></td> <td>Window name (from _NET_WM_NAME/WM_NAME)</td> </tr> <tr> <td><code>+|[weight][justify]</code></td> <td>Begin new section and reset markup sequence effects. <p><code>weight</code> is a positive integer used to allocate horizontal space between 'L', 'C' and 'R' sections (see justify). The default weight is 1.</p> <p><code>justify</code> can have the value L, C, R or T. L, C, R are for left, center and right justified sections respectively. A 'T' section will limit its space usage to fit to the text. If no value is specified for a given section, the setting from <code>bar_justify</code> is used.</p> </td> </tr> <tr> <td><code>++</code></td> <td>A literal ‘<code>+</code>’</td> </tr> <tr> <td><code>+@</code></td> <td>Prefix for text markup sequences</td> </tr> </table> <p>The currently recognized text markup sequences are:</p> <table> <tr> <td><b>Character sequence</b></td> <td><b>Action</b></td> </tr> <tr> <td><code>+@fn=n;</code></td> <td>Selects font n (starting at 0) from <code>bar_font</code>.</td> </tr> <tr> <td><code>+@fg=n;</code></td> <td>Selects foreground color n (starting at 0) from <code>bar_font_color</code>.</td> </tr> <tr> <td><code>+@bg=n;</code></td> <td>Selects background color n (starting at 0) from <code>bar_color</code>.</td> </tr> <tr> <td><code>+@stp;</code></td> <td>Stops the interpretation of markup sequences. Any markup sequence found after +@stp will appear as normal characters in the status bar.</td> </tr> </table> <p>Note that markup sequences in <code>bar_action</code> script output will only be processed if <code>bar_action_expand</code> is enabled.</p> <p>All character sequences may limit its output to a specific length, for example +64A. By default, no padding/alignment is done in case the length of the replaced string is less than the specified length (64 in the example). The padding/alignment can be enabled using a '_' character in the sequence. For example: +_64W, +64_W and +_64_W enable padding before (right alignment), after (left alignment), and both before and after (center alignment) window name, respectively. Any characters that do not match the specification are copied as-is.</p> </dd> 
<dt><code>bar_justify</code></dt> 
<dd>Justify the status bar text. Possible values are <var>left</var>, <var>center</var>, and <var>right</var>. <p>Note that if the output is not left justified, it may not be properly aligned in some circumstances, due to the white-spaces in the default static format. See the <code>bar_format</code> option for more details.</p> </dd> 
<dt><code>bar_padding_horizontal</code></dt> 
<dd>Set status bar horizontal padding in pixels; default is 0.</dd> 
<dt><code>bar_padding_vertical</code></dt> 
<dd>Set status bar vertical padding in pixels; default is 0.</dd> 
<dt><code>bar_workspace_limit</code></dt> 
<dd>Set the maximum workspace index (counting from 1) to list in the status bar workspace (+L) and urgency hint (+U) indicators. Workspaces beyond this value will not be shown. Default is 0 (disabled).</dd> 
<dt><code>bind</code>[<var>x</var>]</dt> 
<dd>Bind key or button combo to action <var>x</var>. See the BINDINGS section below.</dd> 
<dt><code>border_width</code></dt> 
<dd>Set window border thickness in pixels. Disable all borders by setting to 0.</dd> 
<dt><code>boundary_width</code></dt> 
<dd>Set region containment boundary width in pixels. This is how far a window must be dragged/resized (with the pointer) beyond the region edge before it is allowed outside the region. Disable the window containment effect by setting to 0.</dd> 
<dt><code>cancelkey</code></dt> 
<dd>Change the key used as an alternative means of terminating move/resize operations. Default is Escape. <p>See the BINDINGS section below for details on how to find key names.</p> </dd> 
<dt><code>center_adaptive</code></dt> 
<dd>In centered mode, enable to center the master area only when centering does not create empty space (e.g., with one stack, revert to non-centered). Default is 0.</dd> 
<dt><code>center_autobalance</code></dt> 
<dd>Automatically balance the master/stacking areas when toggling centered mode. Default is 0.</dd> 
<dt><code>center_noautostack</code></dt> 
<dd>In centered mode, an extra stack is automatically added when there is only one stack. Disable the automatic stack by setting to 1. Can be used in combination with <code>center_adaptive</code> to only center the master area when there are at least two stacks. Default is 0.</dd> 
<dt><code>center_nowrap</code></dt> 
<dd>In centered mode, stacks are positioned from one side of the master area and spillover to the opposite side. Enable to maintain the original order of stacks, split by the master area without wrapping. Default is 0.</dd> 
<dt><code>click_to_raise</code></dt> 
<dd>Enable or disable raising stacking priority when clicking on a window. Default is 1.</dd> 
<dt><code>clock_enabled</code></dt> 
<dd>Enable or disable displaying the clock in the status bar. Disable by setting to 0 so a custom clock could be used in the <code>bar_action</code> script.</dd> 
<dt><code>color_focus_free</code></dt> 
<dd>Border color of the currently focused window that is in free mode. Default is yellow.</dd> 
<dt><code>color_focus_maximized_free</code></dt> 
<dd>Border color of the currently focused maximized window that is in free mode. Defaults to the value of <code>color_focus_free</code>.</dd> 
<dt><code>color_unfocus_free</code></dt> 
<dd>Border color of unfocused windows that are in free mode, default is rgb:88/88/00.</dd> 
<dt><code>color_unfocus_maximized_free</code></dt> 
<dd>Border color of unfocused maximized windows that are in free mode. Defaults to the value of <code>color_unfocus_free</code>.</dd> 
<dt><code>color_urgent_free</code></dt> 
<dd>Border color of urgent windows that are in free mode. Defaults to the value of <code>color_unfocus_free</code>.</dd> 
<dt><code>color_urgent_maximized_free</code></dt> 
<dd>Border color of urgent maximized windows that are in free mode. Defaults to the value of <code>color_urgent_free</code>.</dd> 
<dt><code>color_focus</code></dt> 
<dd>Border color of the currently focused window. Default is red.</dd> 
<dt><code>color_focus_maximized</code></dt> 
<dd>Border color of the currently focused, maximized window. Defaults to the value of <code>color_focus</code>.</dd> 
<dt><code>color_unfocus</code></dt> 
<dd>Border color of unfocused windows, default is rgb:88/88/88.</dd> 
<dt><code>color_unfocus_maximized</code></dt> 
<dd>Border color of unfocused, maximized windows. Defaults to the value of <code>color_unfocus</code>.</dd> 
<dt><code>color_urgent</code></dt> 
<dd>Border color of urgent windows. Defaults to the value of <code>color_unfocus</code>.</dd> 
<dt><code>color_urgent_maximized</code></dt> 
<dd>Border color of urgent, maximized windows. Defaults to the value of <code>color_urgent</code>.</dd> 
<dt><code>cycle_visible</code></dt> 
<dd>Include workspaces that are mapped when switching with <code>ws_next</code>, <code>ws_prev</code>, <code>ws_next_all</code>, <code>ws_prev_all</code>, <code>ws_next_move</code>, or <code>ws_prev_move</code>. Enable by setting to 1. <p>Note that mapped workspaces will be swapped unless <code>workspace_clamp</code> is enabled. If <code>warp_focus</code> is also enabled, focus will go to the region where the workspace is mapped.</p> </dd> 
<dt><code>dialog_ratio</code></dt> 
<dd>Some applications have dialogue windows that are too small to be useful. This ratio adjusts the window/region size ratio for transient windows having the TRANSSZ quirk. For example, 0.6 is 60% of the the monitor size if the current region spans the monitor.</dd> 
<dt><code>disable_border</code></dt> 
<dd>Remove border when bar is disabled and there is only one window on the region. Enable by setting to 1. Setting this to <var>always</var> removes the border regardless of the bar being enabled/disabled. Defaults to 0.</dd> 
<dt><code>disable_padding</code></dt> 
<dd>Remove region padding when the bar is disabled and there is only one window on the region. Enable by setting to 1. Setting this to <var>always</var> removes the region padding regardless of the bar being enabled/disabled. Defaults to 0.</dd> 
<dt><code>focus_close</code></dt> 
<dd>Window to put focus when the focused window is closed. Possible values are <var>first</var>, <var>next</var>, <var>previous</var> (default), <var>last</var> and <var>prior</var>. <var>next</var> and <var>previous</var> are relative to the window that is closed. <var>prior</var> is the last focused window in the workspace.</dd> 
<dt><code>focus_close_wrap</code></dt> 
<dd>Whether to allow the focus to jump to the last window when the first window is closed or vice versa. Disable by setting to 0.</dd> 
<dt><code>focus_default</code></dt> 
<dd>Window to put focus when no window has been focused. Possible values are <var>first</var> and <var>last</var> (default).</dd> 
<dt><code>focus_mark_none</code></dt> 
<dd>Set the <code>bar_format</code> focus status indicator (+F) string to substitute when no window is focused. Default is ''.</dd> 
<dt><code>focus_mark_normal</code></dt> 
<dd>Set the <code>bar_format</code> focus status indicator (+F) string to substitute when a normal (not floating, maximized or free) window is focused. Default is ''.</dd> 
<dt><code>focus_mark_floating</code></dt> 
<dd>Set the <code>bar_format</code> focus status indicator (+F) string to substitute when a floating window is focused. Default is '(f)'.</dd> 
<dt><code>focus_mark_free</code></dt> 
<dd>Set the <code>bar_format</code> focus status indicator (+F) string to substitute when a window that is in free mode is focused. Default is '(*)'.</dd> 
<dt><code>focus_mark_maximized</code></dt> 
<dd>Set the <code>bar_format</code> focus status indicator (+F) string to substitute when a maximized window is focused. Default is '(m)'.</dd> 
<dt><code>focus_mode</code>[<var>t</var>]</dt> 
<dd>Set window focus behavior with respect to the pointer. Possible values:  <dl> 
<dt><var>default</var></dt> 
<dd>Set window focus on border crossings caused by cursor motion and window interaction.</dd> 
<dt><var>follow</var></dt> 
<dd>Prioritize the pointer location. Set window focus on all cursor border crossings, including workspace switches and changes to layout.</dd> 
<dt><var>manual</var></dt> 
<dd>Ignore the pointer location. Set window focus on window interaction only.</dd> </dl> <p>Optionally, it is possible to adjust the focus mode for specific focus situations. A comma-separated list of the following situations can be specified for <var>t</var>:</p>  <dl> 
<dt><var>border</var></dt> 
<dd>Pointer enters a window. Default is <var>follow</var>.</dd> 
<dt><var>configure</var></dt> 
<dd>Window position/size changed by the client/EWMH. Default is <var>manual</var>.</dd> 
<dt><var>iconify</var></dt> 
<dd>Window iconified. Default is <var>manual</var>.</dd> 
<dt><var>layout</var></dt> 
<dd>Workspace layout changed. Default is <var>manual</var>.</dd> 
<dt><var>map</var></dt> 
<dd>Window maps. Default is <var>manual</var>.</dd> 
<dt><var>move</var></dt> 
<dd>Window moved to another workspace. Default is <var>manual</var>.</dd> 
<dt><var>startup</var></dt> 
<dd><code>spectrwm</code> (re)started. Default is <var>manual</var>.</dd> 
<dt><var>uniconify</var></dt> 
<dd>Window uniconified. Default is <var>manual</var>.</dd> 
<dt><var>unmap</var></dt> 
<dd>Window unmaps. Default is <var>manual</var>.</dd> 
<dt><var>workspace</var></dt> 
<dd>Workspace switched. Default is <var>manual</var>.</dd> </dl> <p>Note that when <var>t</var> is omitted, the specified setting is applied to all focus situations. Example:</p> <pre>focus_mode = follow # Set all focus situations to 'follow'.
focus_mode[map,unmap] = manual # Change only map and unmap to 'manual'.
focus_mode = default # Reset all focus situations to respective default values.</pre> </dd> 
<dt><code>fullscreen_hide_other</code></dt> 
<dd>When a fullscreen window is focused and not in <code>below</code> state, hide unrelated windows in the same workspace. Useful for transparent windows. Defaults to 0.</dd> 
<dt><code>fullscreen_unfocus</code></dt> 
<dd>Set handling when a fullscreen window loses focus. Possible values:  <dl> 
<dt><var>none</var></dt> 
<dd>Leave window fullscreen. (default)</dd> 
<dt><var>restore</var></dt> 
<dd>Exit fullscreen.</dd> 
<dt><var>iconify</var></dt> 
<dd>Minimize/hide the window.</dd> 
<dt><var>float</var></dt> 
<dd>Exit fullscreen and float window.</dd> 
<dt><var>below</var></dt> 
<dd>Set <code>below</code> state on the window.</dd> 
<dt><var>quick_below</var></dt> 
<dd>Set <code>below</code> state on the window, unset when refocused.</dd> </dl> <p>Note that this option is ignored in max layout.</p> </dd> 
<dt><code>iconic_enabled</code></dt> 
<dd>Display the number of iconic (minimized) windows in the status bar. Enable by setting to 1.</dd> 
<dt><code>keyboard_mapping</code></dt> 
<dd>Clear all key bindings (not button bindings) and load new bindings from the specified file. This allows you to load pre-defined key bindings for your keyboard layout. See the KEYBOARD MAPPING FILES section below for a list of keyboard mapping files that have been provided for several keyboard layouts. <p>Note that /dev/null can be specified if you only want to clear bindings.</p> </dd> 
<dt><code>layout</code></dt> 
<dd>Select layout to use at start-of-day. Defined in the format <code>ws</code>[<var>idx</var>]:<var>master_grow</var>:<var>master_add</var>:<var>stack_inc</var>:<var>always_raise</var>:<var>stack_mode</var>, e.g. ws[2]:-4:0:1:0:horizontal sets workspace 2 to the horizontal stack mode, shrinks the master area by 4 ticks and adds one window to the stack, while maintaining default floating window behavior. Possible <var>stack_mode</var> values are <var>vertical</var>, <var>vertical_flip</var>, <var>vertical_center</var>, <var>vertical_center_flip</var>, <var>horizontal</var>, <var>horizontal_flip</var>, <var>horizontal_center</var>, <var>horizontal_center_flip</var>, <var>max</var> and <var>floating</var>. <p>See <code>master_grow</code>, <code>master_shrink</code>, <code>master_add</code>, <code>master_del</code>, <code>stack_inc</code>, <code>stack_dec</code>, <code>stack_balance</code>, and <code>always_raise</code> for more information. Note that the stacking options are complicated and have side-effects. One should familiarize oneself with these commands before experimenting with the <code>layout</code> option.</p> <p>This setting is not retained at restart.</p> </dd> 
<dt><code>layout_order</code></dt> 
<dd>Define the layout sequence used by the <code>cycle_layout</code> action. Possible values are <var>vertical</var>, <var>horizontal</var>, <var>max</var> and <var>floating</var>. At least one value must be specified, without duplicates. The default is <var>vertical</var>,<var>horizontal</var>,<var>max</var>,<var>floating</var>.</dd> 
<dt><code>max_layout_maximize</code></dt> 
<dd>Automatically maximize windows in max layout. Note that automatic maximize behavior is disabled for windows that are unmaximized in max layout. Maximizing the window or resetting the layout with <code>stack_reset</code> enables it again. Enabled by default. Disable by setting to 0.</dd> 
<dt><code>maximize_hide_bar</code></dt> 
<dd>When set to 1, <code>maximize_toggle</code> will also hide/restore the bar visibility of the affected workspace. Defaults to 0.</dd> 
<dt><code>maximize_hide_other</code></dt> 
<dd>When a maximized window is focused and not in <code>below</code> state, hide unrelated windows in the same workspace. Useful for transparent windows. Defaults to 0.</dd> 
<dt><code>maximized_unfocus</code></dt> 
<dd>Set handling when a maximized window loses focus. Possible values:  <dl> 
<dt><var>none</var></dt> 
<dd>Leave window maximized.</dd> 
<dt><var>restore</var></dt> 
<dd>Unmaximize window. (default)</dd> 
<dt><var>iconify</var></dt> 
<dd>Minimize/hide the window.</dd> 
<dt><var>float</var></dt> 
<dd>Unmaximize and float window.</dd> 
<dt><var>below</var></dt> 
<dd>Set <code>below</code> state on the window.</dd> 
<dt><var>quick_below</var></dt> 
<dd>Set <code>below</code> state on the window, unset when refocused.</dd> </dl> <p>Note that this option is ignored in max layout.</p> </dd> 
<dt><code>modkey</code></dt> 
<dd>Change the current modifier value of <code>MOD</code> in <code>bind</code> entries that come later in the configuration file. For existing bindings, the new value is substituted for the previous value. Possible values are <var>Mod1</var> (default), <var>Mod2</var>, <var>Mod3</var>, <var>Mod4</var> and <var>Mod5</var>. <p><var>Mod1</var> is generally the Alt key, <var>Mod2</var> is the Command key on macOS and <var>Mod4</var> is the Windows key on a PC. The current modifier key mapping can be found by running <a href="/docs/linux/man/1-xmodmap/">xmodmap</a>(1).</p> </dd> 
<dt><code>move_step</code></dt> 
<dd>Set the pixel amount to move a window for the <code>move_left</code>, <code>move_right</code>, <code>move_up</code>, and <code>move_down</code> actions. Default is 50.</dd> 
<dt><code>name</code></dt> 
<dd>Set the name of a workspace at start-of-day. Defined in the format <code>ws</code>[<var>idx</var>]:<var>name</var>, e.g. ws[1]:Console sets the name of workspace 1 to “Console”.</dd> 
<dt><code>program</code>[<var>p</var>]</dt> 
<dd>Define new action to spawn a program <var>p</var>. See the PROGRAMS section below.</dd> 
<dt><code>quirk</code>[<var>c</var>[:<var>i</var>[:<var>n</var>[:<var>t</var>]]]]</dt> 
<dd>Add &quot;quirk&quot; for windows with class <var>c</var>, instance <var>i</var> (optional), name <var>n</var> (optional), and type <var>t</var> (optional.) See the QUIRKS section below.</dd> 
<dt><code>region</code></dt> 
<dd>Allocates a custom region, removing any autodetected regions that occupy the same space on the specified logical X screen number. Defined in the format <code>screen</code>[<var>idx</var>]:<var>width</var>x<var>height</var>+<var>x</var>+<var>y</var>[,<var>rotation</var>], e.g. screen[1]:800x1200+0+0 or screen[1]:800x1200+0+0,inverted (with optional rotation). <p>To make a region span multiple monitors, create a region big enough to cover them all, e.g. screen[1]:2048x768+0+0 makes the region span two monitors with 1024x768 resolution sitting one next to the other.</p> <p>Possible values for the optional rotation argument are <var>normal</var> (default), <var>left</var>, <var>inverted</var> and <var>right</var>. Note that rotation is used by <code>workspace_autorotate</code>.</p> </dd> 
<dt><code>region_padding</code></dt> 
<dd>Pixel width of empty space within region borders. Disable by setting to 0.</dd> 
<dt><code>resize_step</code></dt> 
<dd>Set the pixel amount to resize a window for the <code>width_shrink</code>, <code>width_grow</code>, <code>height_shrink</code>, and <code>height_grow</code> actions. Default is 50.</dd> 
<dt><code>snap_range</code></dt> 
<dd>Set the distance in pixels a tiled/maximized window must be moved (with the pointer) to unsnap and float freely. Set to 0 to unsnap immediately. Default is 25.</dd> 
<dt><code>spawn_flags</code>[<var>p</var>]</dt> 
<dd>If search pattern <var>p</var> is specified, change the spawn flags of existing program entries. If <var>p</var> is omitted, change the default spawn flags for any <code>program</code> or <code>autorun</code> entries that come later in the configuration file. Note that <var>p</var> is interpreted as a POSIX Extended Regular Expression. <p>One or more of the following flags may be specified in a comma-separated list:</p>  <dl> 
<dt><var>nospawnws</var></dt> 
<dd>When the program is spawned, do not associate the spawn workspace with the program's windows.</dd> 
<dt><var>xterm_fontadj</var></dt> 
<dd>Enables automatic font size adjustments when resizing <a href="/docs/linux/man/1-xterm/">xterm</a>(1) windows. Note that this works in conjunction with the <code>term_width</code> option and the <code>XTERM_FONTADJ</code> quirk. See the <code>term_width</code> option and QUIRKS section for more information.</dd> 
<dt><var>optional</var></dt> 
<dd>Disable program validation.</dd> 
<dt><var>none</var></dt> 
<dd>No flags specified.</dd> </dl> <p>The default is <var>none</var>.</p> <p>In addition to the ‘<code>=</code>’ operator, this option also supports ‘<code>+=</code>’ and ‘<code>-=</code>’ to add/remove flags instead of replacing them.</p> <p>Note that the default of associating windows with the spawn workspace and the <var>xterm_fontadj</var> flag both rely on libswmhack.so. See the SWMHACK section below for more information.</p> </dd> 
<dt><code>spawn_position</code></dt> 
<dd>Position in stack to place newly spawned windows. Possible values are <var>first</var>, <var>next</var>, <var>previous</var> and <var>last</var> (default). <var>next</var> and <var>previous</var> are relative to the focused window.</dd> 
<dt><code>stack_enabled</code></dt> 
<dd>Enable or disable displaying the current stacking algorithm in the status bar.</dd> 
<dt><code>stack_mark_floating</code></dt> 
<dd>Set the <var>floating</var> layout mark for the <code>bar_format</code> stacking indicator (+S). Default is '[~]'.</dd> 
<dt><code>stack_mark_horizontal</code></dt> 
<dd>Set the <var>horizontal</var> layout mark for the <code>bar_format</code> stacking indicator (+S). Default is '[-]'.</dd> 
<dt><code>stack_mark_horizontal_center</code></dt> 
<dd>Set the <var>horizontal_center</var> layout mark for the <code>bar_format</code> stacking indicator (+S). Default is '(-)'.</dd> 
<dt><code>stack_mark_horizontal_center_flip</code></dt> 
<dd>Set the <var>horizontal_center_flip</var> layout mark for the <code>bar_format</code> stacking indicator (+S). Default is '(v)'.</dd> 
<dt><code>stack_mark_horizontal_flip</code></dt> 
<dd>Set the <var>horizontal_flip</var> layout mark for the <code>bar_format</code> stacking indicator (+S). Default is '[v]'.</dd> 
<dt><code>stack_mark_max</code></dt> 
<dd>Set the <var>max</var> layout mark for the <code>bar_format</code> stacking indicator (+S). Default is '[ ]'.</dd> 
<dt><code>stack_mark_vertical</code></dt> 
<dd>Set the <var>vertical</var> layout mark for the <code>bar_format</code> stacking indicator (+S). Default is '[|]'.</dd> 
<dt><code>stack_mark_vertical_center</code></dt> 
<dd>Set the <var>vertical_center</var> layout mark for the <code>bar_format</code> stacking indicator (+S). Default is '(|)'.</dd> 
<dt><code>stack_mark_vertical_center_flip</code></dt> 
<dd>Set the <var>vertical_center_flip</var> layout mark for the <code>bar_format</code> stacking indicator (+S). Default is '(&gt;)'.</dd> 
<dt><code>stack_mark_vertical_flip</code></dt> 
<dd>Set the <var>vertical_flip</var> layout mark for the <code>bar_format</code> stacking indicator (+S). Default is '[&gt;]'.</dd> 
<dt><code>term_width</code></dt> 
<dd>Set a preferred minimum width for the terminal. If this value is greater than 0, <code>spectrwm</code> will attempt to adjust the font sizes in the terminal to keep the terminal width above this number as the window is resized. <p>Note that only <a href="/docs/linux/man/1-xterm/">xterm</a>(1) is currently supported. The terminal process must be spawned with the <var>xterm_fontadj</var> spawn flag and the <var>XTERM_FONTADJ</var> quirk must be set on its window. See the <code>spawn_flags</code> option and the QUIRKS section for more information. In addition, the <a href="/docs/linux/man/1-xterm/">xterm</a>(1) binary must not be setuid or setgid, which it is by default on most systems. Users may need to set program[term] (see the PROGRAMS section) to use an alternate copy of the <a href="/docs/linux/man/1-xterm/">xterm</a>(1) binary without the setgid bit set.</p> </dd> 
<dt><code>uniconify_order</code></dt> 
<dd>Set the window order in the uniconify menu. Possible values are <var>earliest</var>, <var>latest</var>, and <var>workspace</var> (default).</dd> 
<dt><code>tile_gap</code></dt> 
<dd>Pixel width of empty space between tiled windows. Negative values cause overlap. Set this to the opposite of <code>border_width</code> to collapse the border between tiles. Disable by setting to 0.</dd> 
<dt><code>urgent_collapse</code></dt> 
<dd>Minimizes the space consumed by the urgency hint indicator by removing the placeholders for non-urgent workspaces, the trailing space when there are urgent windows and the default leading space. Enable by setting to 1.</dd> 
<dt><code>urgent_enabled</code></dt> 
<dd>Enable or disable the urgency hint indicator in the status bar. Note that many terminal emulators require an explicit setting for the bell character to trigger urgency on the window. In <a href="/docs/linux/man/1-xterm/">xterm</a>(1), for example, one needs to add the following line to .Xdefaults: <pre>xterm.bellIsUrgent: true</pre> </dd> 
<dt><code>verbose_layout</code></dt> 
<dd>Enable or disable displaying the current master window count and stack column/row count in the status bar. Enable by setting to 1. See <var>master_add</var>, <var>master_del</var>, <var>stack_inc</var> and <var>stack_dec</var> for more information.</dd> 
<dt><code>warp_focus</code></dt> 
<dd>Focus on the target window/workspace/region when clamped. For example, when attempting to switch to a workspace that is mapped on another region and <var>workspace_clamp</var> is enabled, focus on the region with the target workspace. Enable by setting to 1.</dd> 
<dt><code>warp_pointer</code></dt> 
<dd>Centers the pointer on the focused window when using bindings to change focus, switch workspaces, change regions, etc. Enable by setting to 1. Note that this option is ignored in <code>focus_mode</code> situations set to <var>follow</var>.</dd> 
<dt><code>window_class_enabled</code></dt> 
<dd>Enable or disable displaying the window class name (from WM_CLASS) in the status bar. Enable by setting to 1.</dd> 
<dt><code>window_instance_enabled</code></dt> 
<dd>Enable or disable displaying the window instance name (from WM_CLASS) in the status bar. Enable by setting to 1.</dd> 
<dt><code>window_name_enabled</code></dt> 
<dd>Enable or disable displaying the window display name (from _NET_WM_NAME/WM_NAME) in the status bar. Enable by setting to 1. <p>To prevent excessively large window names from pushing the remaining text off the bar, it is limited to 64 characters, by default. See the <code>bar_format</code> option for more details.</p> </dd> 
<dt><code>workspace_autorotate</code></dt> 
<dd>When moving workspaces across regions, auto-rotate vertical/horizontal layouts based on rotation data from <a href="/docs/linux/man/1-xrandr/">xrandr</a>(1). Enable by setting to 1.</dd> 
<dt><code>workspace_clamp</code></dt> 
<dd>Prevents workspaces from being swapped when attempting to switch to a workspace that is mapped to another region. Use <var>warp_focus</var> if you want to focus on the region containing the workspace and <var>warp_pointer</var> if you want to also send the pointer. Enable by setting to 1.</dd> 
<dt><code>workspace_indicator</code></dt> 
<dd>Configure the status bar workspace indicator. One or more of the following options may be specified in a comma-separated list:  <dl> 
<dt><var>listcurrent</var></dt> 
<dd>Include the current workspace.</dd> 
<dt><var>listactive</var></dt> 
<dd>Include workspaces with windows.</dd> 
<dt><var>listempty</var></dt> 
<dd>Include empty workspaces.</dd> 
<dt><var>listnamed</var></dt> 
<dd>Include named workspaces.</dd> 
<dt><var>listurgent</var></dt> 
<dd>Include workspaces with urgent window(s).</dd> 
<dt><var>listall</var></dt> 
<dd>Include all workspaces.</dd> 
<dt><var>hidecurrent</var></dt> 
<dd>Always exclude the current workspace from the list.</dd> 
<dt><var>markcurrent</var></dt> 
<dd>Indicate the current workspace if it is in the list.</dd> 
<dt><var>markactive</var></dt> 
<dd>Indicate workspaces in the list that are active.</dd> 
<dt><var>markempty</var></dt> 
<dd>Indicate workspaces in the list that are empty.</dd> 
<dt><var>markurgent</var></dt> 
<dd>Indicate workspaces in the list that contain urgent window(s).</dd> 
<dt><var>printnames</var></dt> 
<dd>Display the names of named workspaces in the list.</dd> 
<dt><var>noindexes</var></dt> 
<dd>Hide the index of the workspaces.</dd> </dl> <p>The default is <var>listcurrent</var>,<var>listactive</var>,<var>markcurrent</var>,<var>printnames</var></p> <p>Note that markup sequences can be used to style the workspace indicator. For example, to change the color of the current workspace:</p> <pre>workspace_mark_current = '+@fg=1;'
workspace_mark_current_suffix = '+@fg=0;'</pre> </dd> 
<dt><code>workspace_limit</code></dt> 
<dd>Set the total number of workspaces available. Minimum is 1, maximum is 100, default is 10. Note that workspaces 23 and above do not have default bindings. See the BINDINGS section below for defaults and customization. To limit the workspaces listed in the bar, see <code>bar_workspace_limit</code>.</dd> 
<dt><code>workspace_mark_active</code></dt> 
<dd>Set the string inserted before active workspaces in the <code>workspace_indicator</code>. Default is '^'.</dd> 
<dt><code>workspace_mark_active_suffix</code></dt> 
<dd>Set the string inserted after active workspaces in the <code>workspace_indicator</code>. Default is '' (empty string).</dd> 
<dt><code>workspace_mark_current</code></dt> 
<dd>Set the string inserted before the current workspace in the <code>workspace_indicator</code>. Default is '*'.</dd> 
<dt><code>workspace_mark_current_suffix</code></dt> 
<dd>Set the string inserted after the current workspace in the <code>workspace_indicator</code>. Default is '' (empty string).</dd> 
<dt><code>workspace_mark_empty</code></dt> 
<dd>Set the string inserted before empty workspaces in the <code>workspace_indicator</code>. Default is '-'.</dd> 
<dt><code>workspace_mark_empty_suffix</code></dt> 
<dd>Set the string inserted after empty workspaces in the <code>workspace_indicator</code>. Default is '' (empty string).</dd> 
<dt><code>workspace_mark_urgent</code></dt> 
<dd>Set the string inserted before urgent workspaces in the <code>workspace_indicator</code>. Default is '!'.</dd> 
<dt><code>workspace_mark_urgent_suffix</code></dt> 
<dd>Set the string inserted after urgent workspaces in the <code>workspace_indicator</code>. Default is '' (empty string).</dd>
</dl> <h2>STACK MODES</h2>
<dl> 
<dt><code>vertical</code></dt> 
<dd>Master area is on the left and stack area is on the right. Additional windows are vertically tiled in stack area.</dd> 
<dt><code>vertical flipped</code></dt> 
<dd>Same as above but stack and master areas are swapped.</dd> 
<dt><code>horizontal</code></dt> 
<dd>Master area is on the top and stack area is on the bottom. Additional windows are horizontally tiled in stack area.</dd> 
<dt><code>horizontal flipped</code></dt> 
<dd>Same as above but stack and master areas are swapped.</dd> 
<dt><code>max</code></dt> 
<dd>The focused window occupies the whole region, except for the bar (if enabled).</dd> 
<dt><code>floating</code></dt> 
<dd>Windows are untiled and can be resized and positioned.</dd>
</dl> <h2>WINDOW STATES</h2>
<p>These can be set/unset by the corresponding <code>toggle</code> actions listed in the BINDINGS section below.</p>
<dl> 
<dt><code>floating</code></dt> 
<dd>The window is stacked above others and is not in a tile; it may be freely resized and positioned.</dd> 
<dt><code>below</code></dt> 
<dd>The window is floating, but stacked below others.</dd> 
<dt><code>maximized</code></dt> 
<dd>The window occupies the work area of the region (area that excludes space reserved by the bar, docks/panels, etc.) By default, focusing another window removes the maximized state of the window. See <code>maximized_unfocus</code> to configure unfocused behavior.</dd> 
<dt><code>fullscreen</code></dt> 
<dd>The window occupies the whole region. By default, focusing another window does not remove the fullscreen state of the window. See <code>fullscreen_unfocus</code> to configure unfocused behavior.</dd> 
<dt><code>free</code></dt> 
<dd>The window is floating, but not bound by regions, workspaces or their layouts. It is always mapped, unless iconified, and may be resized and positioned anywhere.</dd>
</dl> <h2>PROGRAMS</h2>
<p><code>spectrwm</code> allows you to define custom actions to launch programs of your choice and then bind them the same as with built-in actions. See the BINDINGS section below.</p>
<p>Custom programs in the configuration file are specified as follows:</p>

<p><code>program[<var>action</var>] = <var>progpath</var> [<var>arg</var> [<var>arg ...</var>]]</code></p>
<p><var>action</var> is any identifier that does not conflict with a built-in action or keyword, <var>progpath</var> is the desired program, and <var>arg</var> is zero or more arguments to the program.</p>
<p>With the exception of '~' expansion, program calls are executed as-is without any interpretation. A shell can be called to execute shell commands. (e.g. sh -c 'command string').</p>
<p>Remember that when using ‘<code>#</code>’ in your program call, it must be escaped with a backslash, i.e. \#</p>
<p>The following argument variables are replaced with values at the time the program is spawned:</p>
 <dl> 
<dt><code>$bar_border</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>$bar_color</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>$bar_color_selected</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>$bar_font</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>$bar_font_color</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>$bar_font_color_selected</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>$color_focus</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>$color_unfocus</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>$color_urgent</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>$dmenu_bottom</code></dt> 
<dd>-b if <code>bar_at_bottom</code> is enabled, otherwise '' (empty string.)</dd> 
<dt><code>$region_index</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>$workspace_index</code></dt> <dd style="width: auto;"> </dd>
</dl> <p>Example:</p> <pre>program[ff] = /usr/local/bin/firefox http://spectrwm.org/
bind[ff] = MOD+Shift+b # Now M-S-b launches firefox</pre> <p>To cancel the previous, unbind it:</p> <pre>bind[] = MOD+Shift+b</pre> <p>A number of built-in actions spawn a program as part of their implementation. The respective default program entries are as follows:</p>
 <dl> 
<dt><code>term</code></dt> 
<dd>x-terminal-emulator</dd> 
<dt><code>lock</code></dt> 
<dd>slock</dd> 
<dt><code>menu</code></dt> 
<dd>dmenu_run $dmenu_bottom -fn $bar_font -nb $bar_color -nf $bar_font_color -sb $bar_color_selected -sf $bar_font_color_selected</dd> 
<dt><code>search</code></dt> 
<dd>dmenu $dmenu_bottom -i -fn $bar_font -nb $bar_color -nf $bar_font_color -sb $bar_color_selected -sf $bar_font_color_selected</dd> 
<dt><code>name_workspace</code></dt> 
<dd>dmenu $dmenu_bottom -p Workspace -fn $bar_font -nb $bar_color -nf $bar_font_color -sb $bar_color_selected -sf $bar_font_color_selected</dd> 
<dt><code>initscr</code></dt> 
<dd>initscreen.sh # optional</dd> 
<dt><code>screenshot_all</code></dt> 
<dd>screenshot.sh full # optional</dd> 
<dt><code>screenshot_wind</code></dt> 
<dd>screenshot.sh window # optional</dd>
</dl> <p>Note that <code>search</code> is required by the <code>search_win</code>, <code>search_workspace</code>, and <code>uniconify</code> actions and does not have a direct binding.</p>
<p>With the exception of the default entries marked “optional”, validation is performed to ensure the program exists. If validation fails, the exception can be resolved by installing the program, adding the <var>optional</var> flag to the program entry's spawn flags, or by disabling the program entry by freeing the respective binding.</p>
<p>For example, to add the <code>optional</code> flag to <code>lock</code>:</p> <pre>spawn_flags[lock] += optional</pre> <p>To unbind <code>lock</code> and prevent it from being validated:</p> <pre>bind[] = MOD+Shift+Delete</pre> <p>Note that when a program is spawned, <code>spectrwm</code> aims to place its windows in its spawn workspace. See the SWMHACK section below for more information, tips, and workarounds if a program fails to spawn in the correct workspace.</p> <h2>BINDINGS</h2>
<p><code>spectrwm</code> provides many functions (or actions) accessed via key or pointer button bindings.</p>
<p>The default bindings are listed below:</p>
 <dl> 
<dt>⟨<code>Button1</code>⟩</dt> 
<dd>focus</dd> 
<dt><code>M-</code>⟨<code>Button1</code>⟩</dt> 
<dd>move</dd> 
<dt><code>M-</code>⟨<code>Button3</code>⟩</dt> 
<dd>resize</dd> 
<dt><code>M-S-</code>⟨<code>Button3</code>⟩</dt> 
<dd>resize_centered</dd> 
<dt><code>M-S-</code>⟨<code>Return</code>⟩</dt> 
<dd>term</dd> 
<dt><code>M-p</code></dt> 
<dd>menu</dd> 
<dt><code>M-S-q</code></dt> 
<dd>quit</dd> 
<dt><code>M-q</code></dt> 
<dd>restart</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>restart_of_day</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>reload</dd> 
<dt><code>M-</code>⟨<code>Space</code>⟩</dt> 
<dd>cycle_layout</dd> 
<dt><code>M-\</code></dt> 
<dd>center_layout</dd> 
<dt><code>M-S-\</code></dt> 
<dd>flip_layout</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>prior_layout</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>layout_vertical</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>layout_horizontal</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>layout_max</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>layout_floating</dd> 
<dt><code>M-S-</code>⟨<code>Space</code>⟩</dt> 
<dd>stack_reset</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>stack_balance</dd> 
<dt><code>M-h</code></dt> 
<dd>master_shrink</dd> 
<dt><code>M-l</code></dt> 
<dd>master_grow</dd> 
<dt><code>M-,</code></dt> 
<dd>master_add</dd> 
<dt><code>M-.</code></dt> 
<dd>master_del</dd> 
<dt><code>M-S-,</code></dt> 
<dd>stack_inc</dd> 
<dt><code>M-S-.</code></dt> 
<dd>stack_dec</dd> 
<dt><code>M-</code>⟨<code>Return</code>⟩</dt> 
<dd>swap_main</dd> 
<dt><code>M-j</code>, <code>M-</code>⟨<code>TAB</code>⟩</dt> 
<dd>focus_next</dd> 
<dt><code>M-k</code>, <code>M-S-</code>⟨<code>TAB</code>⟩</dt> 
<dd>focus_prev</dd> 
<dt><code>M-m</code></dt> 
<dd>focus_main</dd> 
<dt><code>M-`</code></dt> 
<dd>focus_free</dd> 
<dt><code>M-S-a</code></dt> 
<dd>focus_prior</dd> 
<dt><code>M-u</code></dt> 
<dd>focus_urgent</dd> 
<dt><code>M-S-j</code></dt> 
<dd>swap_next</dd> 
<dt><code>M-S-k</code></dt> 
<dd>swap_prev</dd> 
<dt><code>M-b</code></dt> 
<dd>bar_toggle</dd> 
<dt><code>M-S-b</code></dt> 
<dd>bar_toggle_ws</dd> 
<dt><code>M-x</code></dt> 
<dd>wind_del</dd> 
<dt><code>M-S-x</code></dt> 
<dd>wind_kill</dd> 
<dt><code>M-</code>⟨<var>1-9,0,F1-F12</var>⟩</dt> 
<dd>ws_⟨<var>1-22</var>⟩</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>ws_⟨<var>23-100</var>⟩</dd> 
<dt><code>M-S-</code>⟨<var>1-9,0,F1-F12</var>⟩</dt> 
<dd>mvws_⟨<var>1-22</var>⟩</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>mvws_⟨<var>23-100</var>⟩</dd> 
<dt><code>M-</code>⟨<var>Keypad 1-9</var>⟩</dt> 
<dd>rg_⟨<var>1-9</var>⟩</dd> 
<dt><code>M-S-</code>⟨<var>Keypad 1-9</var>⟩</dt> 
<dd>mvrg_⟨<var>1-9</var>⟩</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>mvrg_next</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>mvrg_prev</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>ws_empty</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>ws_empty_move</dd> 
<dt><code>M-</code>⟨<code>Right</code>⟩</dt> 
<dd>ws_next</dd> 
<dt><code>M-</code>⟨<code>Left</code>⟩</dt> 
<dd>ws_prev</dd> 
<dt><code>M-</code>⟨<code>Up</code>⟩</dt> 
<dd>ws_next_all</dd> 
<dt><code>M-</code>⟨<code>Down</code>⟩</dt> 
<dd>ws_prev_all</dd> 
<dt><code>M-a</code></dt> 
<dd>ws_prior</dd> 
<dt><code>M-S-</code>⟨<code>Down</code>⟩</dt> 
<dd>ws_prev_move</dd> 
<dt><code>M-S-</code>⟨<code>Up</code>⟩</dt> 
<dd>ws_next_move</dd> 
<dt><code>M-S-</code>⟨<code>Right</code>⟩</dt> 
<dd>rg_next</dd> 
<dt><code>M-S-</code>⟨<code>Left</code>⟩</dt> 
<dd>rg_prev</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>rg_move_next</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>rg_move_prev</dd> 
<dt><code>M-s</code></dt> 
<dd>screenshot_all</dd> 
<dt><code>M-S-s</code></dt> 
<dd>screenshot_wind</dd> 
<dt><code>M-S-v</code></dt> 
<dd>version</dd> 
<dt><code>M-t</code></dt> 
<dd>float_toggle</dd> 
<dt><code>M-S-t</code></dt> 
<dd>below_toggle</dd> 
<dt><code>M-S-`</code></dt> 
<dd>free_toggle</dd> 
<dt><code>M-S-</code>⟨<code>Delete</code>⟩</dt> 
<dd>lock</dd> 
<dt><code>M-S-i</code></dt> 
<dd>initscr</dd> 
<dt><code>M-w</code></dt> 
<dd>iconify</dd> 
<dt><code>M-S-w</code></dt> 
<dd>uniconify</dd> 
<dt>⟨<var>unbound</var>⟩</dt> 
<dd>uniconify_quick</dd> 
<dt><code>M-e</code></dt> 
<dd>maximize_toggle</dd> 
<dt><code>M-S-e</code></dt> 
<dd>fullscreen_toggle</dd> 
<dt><code>M-r</code></dt> 
<dd>raise</dd> 
<dt><code>M-S-r</code></dt> 
<dd>always_raise</dd> 
<dt><code>M-v</code></dt> 
<dd>button2</dd> 
<dt><code>M--</code></dt> 
<dd>width_shrink</dd> 
<dt><code>M-=</code></dt> 
<dd>width_grow</dd> 
<dt><code>M-S--</code></dt> 
<dd>height_shrink</dd> 
<dt><code>M-S-=</code></dt> 
<dd>height_grow</dd> 
<dt><code>M-[</code></dt> 
<dd>move_left</dd> 
<dt><code>M-]</code></dt> 
<dd>move_right</dd> 
<dt><code>M-S-[</code></dt> 
<dd>move_up</dd> 
<dt><code>M-S-]</code></dt> 
<dd>move_down</dd> 
<dt><code>M-S-/</code></dt> 
<dd>name_workspace</dd> 
<dt><code>M-/</code></dt> 
<dd>search_workspace</dd> 
<dt><code>M-f</code></dt> 
<dd>search_win</dd> 
<dt><code>M-d</code></dt> 
<dd>debug_toggle (debug mode only)</dd> 
<dt><code>M-S-d</code></dt> 
<dd>dumpwins (debug mode only)</dd>
</dl> <p>The action names and descriptions are listed below:</p>
 <dl> 
<dt><code>focus</code></dt> 
<dd>Focus window/region under pointer.</dd> 
<dt><code>move</code></dt> 
<dd>Move window with pointer while binding is pressed.</dd> 
<dt><code>resize</code></dt> 
<dd>Resize window with pointer while binding is pressed.</dd> 
<dt><code>resize_centered</code></dt> 
<dd>Same as <code>resize</code> but keep window centered.</dd> 
<dt><code>term</code></dt> 
<dd>Spawn a new terminal (see PROGRAMS above).</dd> 
<dt><code>menu</code></dt> 
<dd>Menu (see PROGRAMS above).</dd> 
<dt><code>quit</code></dt> 
<dd>Quit <code>spectrwm</code>.</dd> 
<dt><code>restart</code></dt> 
<dd>Restart <code>spectrwm</code>.</dd> 
<dt><code>restart_of_day</code></dt> 
<dd>Same as <code>restart</code> but the configuration file is loaded in full, excluding <code>autorun</code>.</dd> 
<dt><code>reload</code></dt> 
<dd>Reload the configuration without restarting and reinitialize the bar(s) along with <code>bar_action</code> (if used).</dd> 
<dt><code>cycle_layout</code></dt> 
<dd>Switch to the next layout.</dd> 
<dt><code>center_layout</code></dt> 
<dd>Toggle centering of the master area.</dd> 
<dt><code>flip_layout</code></dt> 
<dd>Swap the master and stacking areas.</dd> 
<dt><code>prior_layout</code></dt> 
<dd>Switch to the last used layout.</dd> 
<dt><code>layout_vertical</code></dt> 
<dd>Switch to vertical layout.</dd> 
<dt><code>layout_horizontal</code></dt> 
<dd>Switch to horizontal layout.</dd> 
<dt><code>layout_max</code></dt> 
<dd>Switch to max layout.</dd> 
<dt><code>layout_floating</code></dt> 
<dd>Switch to floating layout.</dd> 
<dt><code>stack_reset</code></dt> 
<dd>Reset layout.</dd> 
<dt><code>stack_balance</code></dt> 
<dd>Balance master/stacking area.</dd> 
<dt><code>master_shrink</code></dt> 
<dd>Shrink master area.</dd> 
<dt><code>master_grow</code></dt> 
<dd>Grow master area.</dd> 
<dt><code>master_add</code></dt> 
<dd>Add windows to master area.</dd> 
<dt><code>master_del</code></dt> 
<dd>Remove windows from master area.</dd> 
<dt><code>stack_inc</code></dt> 
<dd>Add columns/rows to stacking area.</dd> 
<dt><code>stack_dec</code></dt> 
<dd>Remove columns/rows from stacking area.</dd> 
<dt><code>swap_main</code></dt> 
<dd>Move current window to master area.</dd> 
<dt><code>focus_next</code></dt> 
<dd>Focus next window in workspace.</dd> 
<dt><code>focus_prev</code></dt> 
<dd>Focus previous window in workspace.</dd> 
<dt><code>focus_main</code></dt> 
<dd>Focus on main window in workspace.</dd> 
<dt><code>focus_prior</code></dt> 
<dd>Focus last focused window in workspace.</dd> 
<dt><code>focus_free</code></dt> 
<dd>Focus on a window in free mode, if any.</dd> 
<dt><code>focus_urgent</code></dt> 
<dd>Focus on next window with the urgency hint flag set. The workspace is switched if needed.</dd> 
<dt><code>swap_next</code></dt> 
<dd>Swap with next window in workspace.</dd> 
<dt><code>swap_prev</code></dt> 
<dd>Swap with previous window in workspace.</dd> 
<dt><code>bar_toggle</code></dt> 
<dd>Toggle overall visibility of status bars.</dd> 
<dt><code>bar_toggle_ws</code></dt> 
<dd>Toggle status bar on current workspace.</dd> 
<dt><code>wind_del</code></dt> 
<dd>Delete current window.</dd> 
<dt><code>wind_kill</code></dt> 
<dd>Kill the program that created the current window.</dd> 
<dt><code>ws_</code><var>n</var></dt> 
<dd>Switch to workspace <var>n</var>, where <var>n</var> is at least 1.</dd> 
<dt><code>mvws_</code><var>n</var></dt> 
<dd>Move current window to workspace <var>n</var>, where <var>n</var> is at least 1.</dd> 
<dt><code>rg_</code><var>n</var></dt> 
<dd>Focus on region <var>n</var>, where <var>n</var> is at least 1.</dd> 
<dt><code>mvrg_</code><var>n</var></dt> 
<dd>Move current window to region <var>n</var>, where <var>n</var> is at least 1.</dd> 
<dt><code>mvrg_next</code></dt> 
<dd>Move current window to workspace in next region.</dd> 
<dt><code>mvrg_prev</code></dt> 
<dd>Move current window to workspace in previous region.</dd> 
<dt><code>ws_empty</code></dt> 
<dd>Switch to the first empty workspace.</dd> 
<dt><code>ws_empty_move</code></dt> 
<dd>Switch to the first empty workspace and move current window.</dd> 
<dt><code>ws_next</code></dt> 
<dd>Switch to next workspace with a window in it.</dd> 
<dt><code>ws_prev</code></dt> 
<dd>Switch to previous workspace with a window in it.</dd> 
<dt><code>ws_next_all</code></dt> 
<dd>Switch to next workspace.</dd> 
<dt><code>ws_prev_all</code></dt> 
<dd>Switch to previous workspace.</dd> 
<dt><code>ws_next_move</code></dt> 
<dd>Switch to next workspace with the current window.</dd> 
<dt><code>ws_prev_move</code></dt> 
<dd>Switch to previous workspace with the current window.</dd> 
<dt><code>ws_prior</code></dt> 
<dd>Switch to last visited workspace.</dd> 
<dt><code>rg_next</code></dt> 
<dd>Switch to next region.</dd> 
<dt><code>rg_prev</code></dt> 
<dd>Switch to previous region.</dd> 
<dt><code>rg_move_next</code></dt> 
<dd>Switch to next region and move current workspace.</dd> 
<dt><code>rg_move_prev</code></dt> 
<dd>Switch to previous region and move current workspace.</dd> 
<dt><code>screenshot_all</code></dt> 
<dd>Take screenshot of entire screen (if enabled) (see PROGRAMS above).</dd> 
<dt><code>screenshot_wind</code></dt> 
<dd>Take screenshot of selected window (if enabled) (see PROGRAMS above).</dd> 
<dt><code>version</code></dt> 
<dd>Toggle version in status bar.</dd> 
<dt><code>float_toggle</code></dt> 
<dd>Toggle focused window between tiled and floating.</dd> 
<dt><code>below_toggle</code></dt> 
<dd>Toggle <code>below</code> state on current window.</dd> 
<dt><code>free_toggle</code></dt> 
<dd>Toggle focused window between workspace mode and free mode.</dd> 
<dt><code>lock</code></dt> 
<dd>Lock screen (see PROGRAMS above).</dd> 
<dt><code>initscr</code></dt> 
<dd>Reinitialize physical screens (see PROGRAMS above).</dd> 
<dt><code>iconify</code></dt> 
<dd>Minimize (unmap) currently focused window.</dd> 
<dt><code>uniconify</code></dt> 
<dd>Restore (map) window returned by <a href="/docs/linux/man/1-dmenu/">dmenu</a>(1) selection.</dd> 
<dt><code>uniconify_quick</code></dt> 
<dd>Restore (map) the most recently iconified window.</dd> 
<dt><code>maximize_toggle</code></dt> 
<dd>Toggle maximization of focused window.</dd> 
<dt><code>fullscreen_toggle</code></dt> 
<dd>Toggle fullscreen state of focused window.</dd> 
<dt><code>raise</code></dt> 
<dd>Raise the current window.</dd> 
<dt><code>always_raise</code></dt> 
<dd>When set tiled windows are allowed to obscure floating windows.</dd> 
<dt><code>button2</code></dt> 
<dd>Fake a middle mouse button click (Button2).</dd> 
<dt><code>width_shrink</code></dt> 
<dd>Shrink the width of a floating window.</dd> 
<dt><code>width_grow</code></dt> 
<dd>Grow the width of a floating window.</dd> 
<dt><code>height_shrink</code></dt> 
<dd>Shrink the height of a floating window.</dd> 
<dt><code>height_grow</code></dt> 
<dd>Grow the height of a floating window.</dd> 
<dt><code>move_left</code></dt> 
<dd>Move a floating window a step to the left.</dd> 
<dt><code>move_right</code></dt> 
<dd>Move a floating window a step to the right.</dd> 
<dt><code>move_up</code></dt> 
<dd>Move a floating window a step upwards.</dd> 
<dt><code>move_down</code></dt> 
<dd>Move a floating window a step downwards.</dd> 
<dt><code>name_workspace</code></dt> 
<dd>Name the current workspace.</dd> 
<dt><code>search_workspace</code></dt> 
<dd>Search for a workspace.</dd> 
<dt><code>search_win</code></dt> 
<dd>Search the windows in the current workspace.</dd> 
<dt><code>debug_toggle</code></dt> 
<dd>Toggles debug overlay. (debug mode only)</dd> 
<dt><code>dumpwins</code></dt> 
<dd>Dump current window/focus/stacking state to debug log. (debug mode only)</dd>
</dl> <p>Custom bindings in the configuration file are specified as follows:</p>

<p><code>bind[<var>action</var>] = <var>combo</var></code></p>
<p><var>action</var> is one of the actions listed above (or empty to unbind) and <var>combo</var> is in the form of zero or more modifier keys and/or special arguments (Mod1, Shift, Control, MOD, etc.) and a normal key (b, Space, etc) or a button (Button1 .. Button255), separated by ‘<code>+</code>’. Multiple key/button combinations may be bound to the same action.</p>
<p>Special arguments:</p>
 <dl> 
<dt><code>MOD</code></dt> 
<dd>Substituted for the currently defined <code>modkey</code>.</dd> 
<dt><code>ANYMOD</code></dt> 
<dd>Select all modifier combinations not handled by another binding.</dd> 
<dt><code>REPLAY</code></dt> 
<dd>Reprocess binding press/release events for other programs to handle. Unavailable for <code>move</code>, <code>resize</code> and <code>resize_centered</code>.</dd>
</dl> <p><code>MOD</code> example:</p> <pre>bind[reset] = Mod4+q # bind Windows-key + q to reset
bind[] = Mod1+q # unbind Alt + q
bind[move] = MOD+Button3 # Bind move to M-Button3
bind[] = MOD+Button1 # Unbind default move binding.</pre> <p><code>ANYMOD</code> example:</p> <pre>bind[focus] = ANYMOD+Button3
bind[move] = MOD+Button3</pre> <p>In the above example, <code>M-</code>⟨<code>Button3</code>⟩ initiates <code>move</code> and ⟨<code>Button3</code>⟩ pressed with any other combination of modifiers sets focus to the window/region under the pointer.</p>
<p><code>REPLAY</code> example:</p> <pre>bind[focus] = REPLAY+Button3</pre> <p>In the above example, when ⟨<code>Button3</code>⟩ is pressed without any modifier(s), focus is set to the window under the pointer and the button press is passed to the window.</p>
<p>To bind non-latin characters such as å or π you must enter the xkb character name instead of the character itself. Run <a href="/docs/linux/man/1-xev/">xev</a>(1), focus the window and press the specific key and in the terminal output read the symbol name. In the following example for å:</p> <pre>KeyPress event, serial 41, synthetic NO, window 0x2600001,
    root 0x15a, subw 0x0, time 106213808, (11,5), root:(359,823),
    state 0x0, keycode 24 (keysym 0xe5, aring), same_screen YES,
    XLookupString gives 2 bytes: (c3 a5) &quot;å&quot;
    XmbLookupString gives 2 bytes: (c3 a5) &quot;å&quot;
    XFilterEvent returns: False</pre> <p>The xkb name is aring. In other words, in spectrwm.conf add:</p> <pre>bind[program] = MOD+aring</pre> <p>To clear all default keyboard bindings and specify your own, see the <code>keyboard_mapping</code> option.</p> <h2>KEYBOARD MAPPING FILES</h2>
<p>Keyboard mapping files for several keyboard layouts are listed below. These files can be used with the <code>keyboard_mapping</code> setting to load pre-defined key bindings for the specified keyboard layout.</p>
 <dl> 
<dt><code>spectrwm_cz.conf</code></dt> 
<dd>Czech Republic keyboard layout</dd> 
<dt><code>spectrwm_es.conf</code></dt> 
<dd>Spanish keyboard layout</dd> 
<dt><code>spectrwm_fr.conf</code></dt> 
<dd>French keyboard layout</dd> 
<dt><code>spectrwm_fr_ch.conf</code></dt> 
<dd>Swiss French keyboard layout</dd> 
<dt><code>spectrwm_se.conf</code></dt> 
<dd>Swedish keyboard layout</dd> 
<dt><code>spectrwm_us.conf</code></dt> 
<dd>United States keyboard layout</dd>
</dl> <h2>QUIRKS</h2>
<p><code>spectrwm</code> provides &quot;quirks&quot; which handle windows that must be treated specially in a tiling window manager, such as some dialogs and fullscreen apps.</p>
<p>The default quirks are described below:</p>
 <dl> 
<dt>.*:.*:.*:splash,dialog</dt> 
<dd>FLOAT</dd> 
<dt>.*:.*:.*:toolbar,utility</dt> 
<dd>FLOAT + ANYWHERE</dd> 
<dt>.*:.*:.*:notification</dt> 
<dd>FLOAT + ANYWHERE + MINIMALBORDER + NOFOCUSONMAP</dd> 
<dt>Firefox-bin:firefox-bin</dt> 
<dd>TRANSSZ</dd> 
<dt>Firefox:Dialog</dt> 
<dd>FLOAT</dd> 
<dt>Gimp:gimp</dt> 
<dd>FLOAT + ANYWHERE</dd> 
<dt>MPlayer:xv</dt> 
<dd>FLOAT + FULLSCREEN + FOCUSPREV</dd> 
<dt>OpenOffice.org 2.4:VCLSalFrame</dt> 
<dd>FLOAT</dd> 
<dt>OpenOffice.org 3.1:VCLSalFrame</dt> 
<dd>FLOAT</dd> 
<dt>pcb:pcb</dt> 
<dd>FLOAT</dd> 
<dt>xine:Xine Window</dt> 
<dd>FLOAT + ANYWHERE</dd> 
<dt>xine:xine Panel</dt> 
<dd>FLOAT + ANYWHERE</dd> 
<dt>xine:xine Video Fullscreen Window</dt> 
<dd>FULLSCREEN + FLOAT</dd> 
<dt>Xitk:Xitk Combo</dt> 
<dd>FLOAT + ANYWHERE</dd> 
<dt>Xitk:Xine Window</dt> 
<dd>FLOAT + ANYWHERE</dd> 
<dt>XTerm:xterm</dt> 
<dd>XTERM_FONTADJ</dd>
</dl> <p>The quirks themselves are described below:</p>
 <dl> 
<dt>ANYWHERE</dt> 
<dd>Allow window to position itself, uncentered.</dd> 
<dt>BELOW</dt> 
<dd>Put the window into below state upon being managed.</dd> 
<dt>FLOAT</dt> 
<dd>This window should not be tiled, but allowed to float freely.</dd> 
<dt>FOCUSONMAP_SINGLE</dt> 
<dd>When the window first appears on the screen, change focus to the window if there are no other windows on the workspace with the same WM_CLASS class/instance value. Has no effect when <code>focus_mode</code> is set to <var>follow</var>.</dd> 
<dt>FOCUSPREV</dt> 
<dd>On exit force focus on previously focused application not previous application in the stack.</dd> 
<dt>FULLSCREEN</dt> 
<dd>Remove border to allow window to use full region size.</dd> 
<dt>ICONIFY</dt> 
<dd>Hide/minimize the window upon being managed.</dd> 
<dt>IGNOREPID</dt> 
<dd>Ignore the PID when determining the initial workspace for a new window. Especially useful for terminal windows that share a process.</dd> 
<dt>IGNORESPAWNWS</dt> 
<dd>Ignore the spawn workspace when determining the initial workspace for a new window.</dd> 
<dt>IGNOREURGENT</dt> 
<dd>Ignore urgency hint.</dd> 
<dt>MAXIMIZE</dt> 
<dd>Put the window into maximized state upon being managed.</dd> 
<dt>MINIMALBORDER</dt> 
<dd>Remove border when window is unfocused and floating.</dd> 
<dt>NOFOCUSCYCLE</dt> 
<dd>Remove from normal focus cycle (focus_prev or focus_next). The window can still be focused using search_win.</dd> 
<dt>NOFOCUSONMAP</dt> 
<dd>Do not change focus to the window when it first appears on the screen. Has no effect when <code>focus_mode</code> is set to <var>follow</var>.</dd> 
<dt>NOFOCUSPOINTER</dt> 
<dd>Do not focus the window via pointer interaction. The window can still be focused using key bindings.</dd> 
<dt>OBEYAPPFOCUSREQ</dt> 
<dd>When an application requests focus on the window via a _NET_ACTIVE_WINDOW client message (source indication of 1), comply with the request. Note that a source indication of 0 (unspecified) or 2 (pager) are always obeyed.</dd> 
<dt>TRANSSZ</dt> 
<dd>Adjusts size on transient windows that are too small using <code>dialog_ratio</code> (see CONFIGURATION FILES).</dd> 
<dt>WS[<var>n</var>]</dt> 
<dd>Force a new window to appear on workspace <var>n</var>. Specify -1 to put the window into free mode so that it is mapped independent of workspaces and regions.</dd> 
<dt>XTERM_FONTADJ</dt> 
<dd>Adjust <a href="/docs/linux/man/1-xterm/">xterm</a>(1) fonts when resizing. Note that this requires the <var>xterm_fontadj</var> spawn flag to be set on the autorun/program entry when the program is spawned. See the <code>spawn_flags</code> option for information on how to enable it.</dd> 
<dt>NOTILE</dt> 
<dd>Disallow the window from being tiled. Note that the window will always float regardless of whether _NET_WM_STATE_ABOVE is set.</dd>
</dl> <p>Custom quirks in the configuration file are specified as follows:</p>

<p><code>quirk[<var>class</var>[:<var>instance</var>[:<var>name</var>[:<var>type</var>]]]] {=|+=|-=} <var>quirk</var> [+ <var>quirk ...</var>]</code></p>
<p><var>class</var>, <var>instance</var> (optional), <var>name</var> (optional), and <var>type</var> (optional) are used to determine which window(s) the quirk(s) apply to. <var>class</var> and <var>instance</var> are regex search patterns for the respective fields of the WM_CLASS window property. <var>name</var> is a regex search pattern for the window name (WM_NAME/_NET_WM_NAME.) <var>type</var> is a comma-separated list of zero or more of the following window types (_NET_WM_WINDOW_TYPE): <code>desktop</code>, <code>dock</code>, <code>toolbar</code>, <code>menu</code>, <code>utility</code>, <code>splash</code>, <code>dialog</code>, <code>dropdown_menu</code>, <code>popup_menu</code>, <code>tooltip</code>, <code>notification</code>, <code>combo</code>, <code>dnd</code>, and <code>normal</code>. Leave this field blank to match any window type. <var>quirk</var> is one of the quirks from the list above.</p>
<p>When a window is managed, quirk entries are applied in the order specified in the configuration file. The assignment operator determines how the quirks are applied. When assigning quirks with ‘<code>=</code>’, quirks are replaced on matching windows. To add or remove quirks, assign them with ‘<code>+=</code>’ or ‘<code>-=</code>’ instead.</p>
<p>Note that patterns are interpreted as POSIX Extended Regular Expressions. Any ':', '[' or ']' must be escaped with '\'. See <a href="/docs/linux/man/7-regex/">regex</a>(7) for more information on POSIX Extended Regular Expressions.</p>
<p>For example:</p> <pre>quirk[MPlayer] = FLOAT + FULLSCREEN + FOCUSPREV # Float all windows having a class of 'MPlayer'
quirk[.*] = FLOAT # Float all windows by default.
quirk[.*:.*:.*] = FLOAT # Same as above.
quirk[firefox:Navigator] = FLOAT # Float all Firefox browser windows.
quirk[::Console] = FLOAT # Float windows with WM_CLASS not set and a window name of 'Console'.
quirk[\[0-9\].*:.*:\[\[\:alnum\:\]\]*] = FLOAT # Float windows with WM_CLASS class beginning with a number, any WM_CLASS instance and a _NET_WM_NAME/WM_NAME either blank or containing alphanumeric characters without spaces.
quirk[pcb:pcb] = NONE # Remove the default quirk entry.
quirk[.*:ws10] += WS[10] # Force windows with a WM_CLASS name of 'ws10' to workspace 10 without removing existing quirks.
quirk[.*:.*:.*:splash,dialog] = FLOAT + ANYWHERE # Override default quirk entry.</pre> <p>You can obtain <var>class</var>, <var>instance</var> and <var>name</var> by running <a href="/docs/linux/man/1-xprop/">xprop</a>(1) and then clicking on the desired window. In the following example the main window of Firefox was clicked:</p> <pre>$ xprop | grep -E &quot;^(WM_CLASS|_NET_WM_NAME|WM_NAME)&quot;
WM_CLASS(STRING) = &quot;Navigator&quot;, &quot;Firefox&quot;
WM_NAME(STRING) = &quot;spectrwm - ConformalOpenSource&quot;
_NET_WM_NAME(UTF8_STRING) = &quot;spectrwm - ConformalOpenSource&quot;</pre> <p>Note that <a href="/docs/linux/man/1-xprop/">xprop</a>(1) displays WM_CLASS as:</p> <pre>WM_CLASS(STRING) = &quot;&lt;instance&gt;&quot;, &quot;&lt;class&gt;&quot;</pre> <p>In the example above the quirk entry would be:</p> <pre>quirk[Firefox:Navigator] = FLOAT</pre> <p><code>spectrwm</code> also automatically assigns quirks to windows based on the value of the window's _NET_WM_WINDOW_TYPE property as follows:</p>
 <dl> 
<dt>_NET_WM_WINDOW_TYPE_TOOLBAR</dt> 
<dd>FLOAT + ANYWHERE</dd> 
<dt>_NET_WM_WINDOW_TYPE_UTILITY</dt> 
<dd>FLOAT + ANYWHERE</dd> 
<dt>_NET_WM_WINDOW_TYPE_SPLASH</dt> 
<dd>FLOAT</dd> 
<dt>_NET_WM_WINDOW_TYPE_DIALOG</dt> 
<dd>FLOAT</dd>
</dl> <p>In all other cases, no automatic quirks are assigned to the window. Quirks specified in the configuration file override the automatic quirks.</p> <h2>EWMH</h2>
<p><code>spectrwm</code> partially implements the Extended Window Manager Hints (EWMH) specification. This enables controlling windows as well as <code>spectrwm</code> itself from external scripts and programs. This is achieved by <code>spectrwm</code> responding to certain ClientMessage events. From the terminal these events can be conveniently sent using tools such as <a href="/docs/linux/man/1-wmctrl/">wmctrl</a>(1) and <a href="/docs/linux/man/1-xdotool/">xdotool</a>(1). For the actual format of these ClientMessage events, see the EWMH specification.</p>
<p>The id of the currently focused window is stored in the _NET_ACTIVE_WINDOW property of the root window. This can be used for example to retrieve the title of the currently active window with <a href="/docs/linux/man/1-xprop/">xprop</a>(1) and <a href="/docs/linux/man/1-grep/">grep</a>(1):</p> <pre>$ WINDOWID=`xprop -root _NET_ACTIVE_WINDOW | grep -o &quot;0x.*&quot;`
$ xprop -id $WINDOWID _NET_WM_NAME | grep -o &quot;\&quot;.*\&quot;&quot;</pre> <p>A window can be focused by sending a _NET_ACTIVE_WINDOW client message to the root window. For example, using <a href="/docs/linux/man/1-wmctrl/">wmctrl</a>(1) to send the message (assuming 0x4a0000b is the id of the window to be focused):</p> <pre>$ wmctrl -i -a 0x4a0000b</pre> <p>Windows can be closed by sending a _NET_CLOSE_WINDOW client message to the root window. For example, using <a href="/docs/linux/man/1-wmctrl/">wmctrl</a>(1) to send the message (assuming 0x4a0000b is the id of the window to be closed):</p> <pre>$ wmctrl -i -c 0x4a0000b</pre> <p>Windows can be floated and un-floated by adding or removing the _NET_WM_STATE_ABOVE atom from the _NET_WM_STATE property of the window. This can be achieved by sending a _NET_WM_STATE client message to the root window. For example, the following toggles the floating state of a window using <a href="/docs/linux/man/1-wmctrl/">wmctrl</a>(1) to send the message (assuming 0x4a0000b is the id of the window to be floated or un-floated):</p> <pre>$ wmctrl -i -r 0x4a0000b -b toggle,above</pre> <p>Windows can also be iconified and un-iconified by substituting _NET_WM_STATE_HIDDEN for _NET_WM_STATE_ABOVE in the previous example:</p> <pre>$ wmctrl -i -r 0x4a0000b -b toggle,hidden</pre> <p>Floating windows can also be resized and moved by sending a _NET_MOVERESIZE_WINDOW client message to the root window. For example, using <a href="/docs/linux/man/1-wmctrl/">wmctrl</a>(1) to send the message (assuming 0x4a0000b is the id of the window to be resize/moved):</p> <pre>$ wmctrl -i -r 0x4a0000b -e 0,100,50,640,480</pre> <p>This moves the window to (100,50) and resizes it to 640x480.</p>
<p>Note that if a window has been manually positioned via binding, _NET_MOVERESIZE_WINDOW requests are ignored unless the window has the ANYWHERE quirk, the workspace is in floating layout, or the window is workspace-free. Requests are also ignored on maximized and fullscreen windows.</p> <h2>SWMHACK</h2>
<p>When spawning a program via an <code>autorun</code> or <code>program</code> entry without the <var>nospawnws</var> flag, <code>spectrwm</code> aims to place the program's windows (if any) in its spawn workspace. To accomplish this &quot;spawn-in-workspace&quot; behavior, <code>spectrwm</code> must determine the intended spawn workspace when managing a new window. Since it cannot be done with X11 alone, libswmhack.so is included to make this feature possible.</p>
<p>When a program is spawned, <code>spectrwm</code> automatically sets LD_PRELOAD and _SWM_WS in the program's spawn environment to enable libswmhack.so when it is executed. Note that LD_PRELOAD is the path to libswmhack.so and _SWM_WS is the spawn workspace for any windows created by the program.</p>
<p>When running programs from terminals, scripts, etc, the inherited environment may need to be configured. It is possible to override the spawn workspace by setting _SWM_WS to a different value. Alternatively, _SWM_WS can be <a href="/docs/linux/man/1-unset/">unset</a>(1) or set to a blank value to disable &quot;spawn-in-workspace&quot; behavior. Note that workspaces are counted from 0. ‘-1’ can be specified to put windows into workspace-free mode.</p>
<p>For example, to play a video with <a href="/docs/linux/man/1-mpv/">mpv</a>(1) on workspace 10 without changing the spawn workspace in the environment:</p> <pre>$ _SWM_WS=9 mpv video.mkv</pre> <p>Play the video in free mode so that it remains mapped when switching workspaces.</p> <pre>$ _SWM_WS=-1 mpv video.mkv</pre> <p>Disable &quot;spawn-in-workspace&quot; in the environment so that new windows map on whichever workspace happens to be focused.</p> <pre>$ unset _SWM_WS</pre> <p>Change the environment to spawn programs in free mode.</p> <pre>$ export _SWM_WS=-1</pre> <p>When spawning a program that creates windows via a daemon, ensure the daemon is started with the correct LD_PRELOAD in its environment.</p>
<p>For example, when starting <a href="/docs/linux/man/1-urxvtd/">urxvtd</a>(1) via <a href="/docs/linux/man/1-xinit/">xinit</a>(1), LD_PRELOAD must be specified.</p> <pre>LD_PRELOAD=/usr/lib/spectrwm/libswmhack.so.0.0 urxvtd -q -o -f</pre> <p>Note that some operating systems may ignore LD_PRELOAD if certain conditions are not met. It is advised to check the man page of ld.so.</p>
<p>In situations where libswmhack.so cannot be used, it is possible to use a quirk to spawn a program in a specific workspace.</p>
<p>e.g. launch an <a href="/docs/linux/man/1-xterm/">xterm</a>(1) in workspace 2 on startup:</p> <pre>quirk[XTerm:ws2] += WS[2]
autorun = ws[2]:xterm -name ws2</pre> <p>Launch a chromium(1) window in workspace 3 on startup:</p> <pre>quirk[Chromium:chromium:ws3] += WS[3]
autorun = ws[3]:chromium --window-name=&quot;ws3&quot; --new-window</pre> <p>If the &quot;spawn-in-workspace&quot; behavior is not desired, it is possible to disable it before programs are spawned by setting the <var>nospawnws</var> spawn flag on spawn entries via the <code>spawn_flags</code> option:</p> <pre># Make 'nospawnws' the default for any autorun/program entries that are
# added/replaced below this line in the configuration file:
spawn_flags = nospawnws
program[pcmanfm] = pcmanfm -n  # 'nospawnws' is set
autorun = ws[1]:firefox        # ws[1] is ignored since 'nospawnws' is set
program[lock] = xlock          # the replaced default entry has 'nospawnws' set

# Add 'nospawnws' to an existing entry:
spawn_flags[term] += nospawnws</pre> <p>Alternatively, the IGNORESPAWNWS and IGNOREPID quirks can be applied to windows:</p> <pre># Disable spawn-in-workspace on PCManFM windows:
quirk[Pcmanfm] = IGNORESPAWNWS

# Disable spawn-in-workspace on all windows, including those spawned via autorun:
quirk[.*] += IGNORESPAWNWS + IGNOREPID</pre> <p>Note that XCB programs that roll their own X11 requests (e.g. Chromium) are currently unsupported by libswmhack.so.</p> <h2>SIGNALS</h2>
<p>Sending <code>spectrwm</code> a HUP signal will restart it. USR1 will reload the configuration without restarting and reinitialize the bar(s) along with <code>bar_action</code> (if used).</p> <h2>FILES</h2>
<dl> 
<dt>~/.spectrwm.conf</dt> 
<dd><code>spectrwm</code> user specific settings.</dd> 
<dt>/etc/spectrwm.conf</dt> 
<dd><code>spectrwm</code> global settings.</dd>
</dl> <h2>HISTORY</h2>
<p><code>spectrwm</code> was inspired by xmonad &amp; dwm.</p> <h2>AUTHORS</h2>
<p><code>spectrwm</code> was written by:</p>
 <dl> 
<dt>Marco Peereboom &lt;<a href="mailto:marco@peereboom.us">marco@peereboom.us</a>&gt;</dt> <dd style="width: auto;"> </dd> 
<dt>Ryan Thomas McBride &lt;<a href="mailto:mcbride@countersiege.com">mcbride@countersiege.com</a>&gt;</dt> <dd style="width: auto;"> </dd> 
<dt>Darrin Chandler &lt;<a href="mailto:dwchandler@stilyagin.com">dwchandler@stilyagin.com</a>&gt;</dt> <dd style="width: auto;"> </dd> 
<dt>Pierre-Yves Ritschard &lt;<a href="mailto:pyr@spootnik.org">pyr@spootnik.org</a>&gt;</dt> <dd style="width: auto;"> </dd> 
<dt>Tuukka Kataja &lt;<a href="mailto:stuge@xor.fi">stuge@xor.fi</a>&gt;</dt> <dd style="width: auto;"> </dd> 
<dt>Jason L. Wright &lt;<a href="mailto:jason@thought.net">jason@thought.net</a>&gt;</dt> <dd style="width: auto;"> </dd> 
<dt>Reginald Kennedy &lt;<a href="mailto:rk@rejii.com">rk@rejii.com</a>&gt;</dt> <dd style="width: auto;"> </dd> 
<dt>Lawrence Teo &lt;<a href="mailto:lteo@lteo.net">lteo@lteo.net</a>&gt;</dt> <dd style="width: auto;"> </dd> 
<dt>Tiago Cunha &lt;<a href="mailto:tcunha@gmx.com">tcunha@gmx.com</a>&gt;</dt> <dd style="width: auto;"> </dd> 
<dt>David Hill &lt;<a href="mailto:dhill@mindcry.org">dhill@mindcry.org</a>&gt;</dt> <dd style="width: auto;"> </dd>
</dl>
