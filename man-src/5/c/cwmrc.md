---
title: "cwmrc(5)"
name: "cwmrc"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cwmrc/"
description: "cwmrc – calm window manager configuration file"
---

<p><code>cwmrc</code> – calm window manager configuration file</p> <h2>DESCRIPTION</h2>
<p>This manual page describes the cwm(1) configuration file.</p>
<p>The current line can be extended over multiple lines using a backslash (‘\’). Comments can be put anywhere in the file using a hash mark (‘#’), and extend to the end of the current line. Care should be taken when commenting out multi-line text: the comment is effective until the end of the entire block.</p>
<p>Arguments containing whitespace should be surrounded by double quotes (&quot;).</p>
<p>The following options are accepted:</p>
<dl> 
<dt><code>autogroup</code> <var>group</var> [<var>windowname</var>,]<var>windowclass</var></dt> 
<dd>Automatically add new windows to <var>group</var> if their class property matches <var>windowclass</var>, or if their name and class properties match <var>windowname</var> and <var>windowclass</var>, respectively. The more specific last match wins. <var>group</var> is a number between 0 and 9. If <var>group</var> is 0, matching windows will not be added to any group; this may be used to override “sticky group mode”. <p>The name and class values, respectively, for existing windows are both set in the WM_CLASS property and may be obtained using <a href="/docs/linux/man/1-xprop/">xprop</a>(1).</p> </dd> 
<dt><code>bind-key</code> <var>key function</var></dt> 
<dd>Bind or rebind key <var>key</var> to <var>function</var>. The modifier keys come first, followed by a ‘-’, then a keysym name, taken from /usr/X11R6/include/X11/keysymdef.h. <p>The following modifiers are recognised:</p>  <dl> 
<dt><code>C</code></dt> 
<dd>Control key.</dd> 
<dt><code>M</code></dt> 
<dd>Meta key.</dd> 
<dt><code>S</code></dt> 
<dd>Shift key.</dd> 
<dt><code>4</code></dt> 
<dd>Mod4 (windows) key.</dd> 
<dt><code>5</code></dt> 
<dd>Mod5 (AltGr) key.</dd> </dl> <p>The <var>function</var> may either be one from the BIND FUNCTION LIST (see below) or the command line that is to be executed.</p> </dd> 
<dt><code>bind-mouse</code> <var>button function</var></dt> 
<dd>Bind or rebind button <var>button</var> to <var>function</var>. The modifier keys come first, followed by a ‘-’, then the button number. <p>The same modifiers are recognised as for <var>key</var> in <code>bind-key</code>.</p> <p>The following buttons are recognised:</p>  <dl> 
<dt><code>1</code></dt> 
<dd>Left mouse button.</dd> 
<dt><code>2</code></dt> 
<dd>Middle mouse button.</dd> 
<dt><code>3</code></dt> 
<dd>Right mouse button.</dd> 
<dt><code>4</code></dt> 
<dd>Scroll up mouse button.</dd> 
<dt><code>5</code></dt> 
<dd>Scroll down mouse button.</dd> </dl> <p>The <var>function</var> may be taken from the BIND FUNCTION LIST (see below) or the command line that is to be executed.</p> </dd> 
<dt><code>borderwidth</code> <var>pixels</var></dt> 
<dd>Set the window border width to <var>pixels</var>.</dd> 
<dt><code>color activeborder</code> <var>color</var></dt> 
<dd>Set the color of the active border.</dd> 
<dt><code>color font</code> <var>color</var></dt> 
<dd>Set menu font color.</dd> 
<dt><code>color selfont</code> <var>color</var></dt> 
<dd>Set font color for selected menu item.</dd> 
<dt><code>color groupborder</code> <var>color</var></dt> 
<dd>Set the color of the border while grouping a window.</dd> 
<dt><code>color inactiveborder</code> <var>color</var></dt> 
<dd>Set the color of the inactive border.</dd> 
<dt><code>color menubg</code> <var>color</var></dt> 
<dd>Set menu background color.</dd> 
<dt><code>color menufg</code> <var>color</var></dt> 
<dd>Set menu foreground color.</dd> 
<dt><code>color urgencyborder</code> <var>color</var></dt> 
<dd>Set the color of the border of a window indicating urgency.</dd> 
<dt><code>color ungroupborder</code> <var>color</var></dt> 
<dd>Set the color of the border while ungrouping a window.</dd> 
<dt><code>command</code> <var>name path</var></dt> 
<dd>Every <var>name</var> entry is shown in the application menu. When selected, the defined <var>path</var> is executed with <a href="/docs/linux/man/3-execvp/">execvp</a>(3). <p>The <var>name</var> entries <code>term</code> and <code>lock</code> have a special meaning. They point to the terminal and screen locking programs specified by key bindings. The defaults are <a href="/docs/linux/man/1-xterm/">xterm</a>(1) and <a href="/docs/linux/man/1-xlock/">xlock</a>(1), respectively.</p> </dd> 
<dt><code>fontname</code> <var>font</var></dt> 
<dd>Change the default <var>font</var> for <a href="/docs/linux/man/3-xft/">Xft</a>(3).</dd> 
<dt><code>gap</code> <var>top bottom left right</var></dt> 
<dd>Define a “gap” in pixels at the edge of the screen, so that when a window is maximized it will not overlap this area. This “gap” can be used for applications such as <a href="/docs/linux/man/1-xclock/">xclock</a>(1), where the user may wish to remain visible.</dd> 
<dt><code>htile</code> <var>percent</var></dt> 
<dd>Set the percentage of screen the master window should occupy after calling <code>window-htile</code>. If set to 0, the horizontal size of the master window will remain unchanged. The default is 50.</dd> 
<dt><code>ignore</code> <var>windowname</var></dt> 
<dd>Ignore, and do not warp to, windows with the name <var>windowname</var> when drawing borders and cycling through windows.</dd> 
<dt><code>moveamount</code> <var>pixels</var></dt> 
<dd>Set a default size for the keyboard movement bindings, in pixels. The default is 1.</dd> 
<dt><code>snapdist</code> <var>pixels</var></dt> 
<dd>Minimum distance to snap-to adjacent edge, in pixels. The default is 0.</dd> 
<dt><code>sticky</code> <code>yes</code>|<code>no</code></dt> 
<dd>Toggle sticky group mode. The default behavior for new windows is to not assign any group. By enabling sticky group mode, cwm(1) will assign new windows to the currently selected group.</dd> 
<dt><code>unbind-key</code> <var>key</var></dt> 
<dd>Unbind function bound to <var>key</var>. A special <var>key</var> keyword “all” can be used to unbind all keys.</dd> 
<dt><code>unbind-mouse</code> <var>button</var></dt> 
<dd>Unbind function bound to <var>button</var>. A special <var>button</var> keyword “all” can be used to unbind all buttons.</dd> 
<dt><code>vtile</code> <var>percent</var></dt> 
<dd>Set the percentage of screen the master window should occupy after calling <code>window-vtile</code>. If set to 0, the vertical size of the master window will remain unchanged. The default is 50.</dd> 
<dt><code>wm</code> <var>name path</var></dt> 
<dd>Every <var>name</var> entry is shown in the wm menu. When selected, the window manager is replaced by <var>path</var>.</dd>
</dl> <h2>BIND FUNCTION LIST</h2>
<dl> 
<dt>restart</dt> 
<dd>Restart the running cwm(1).</dd> 
<dt>quit</dt> 
<dd>Quit cwm(1).</dd> 
<dt>terminal</dt> 
<dd>Spawn a new terminal.</dd> 
<dt>lock</dt> 
<dd>Lock the screen.</dd> 
<dt>menu-window</dt> 
<dd>Launch window search menu.</dd> 
<dt>menu-window-hidden</dt> 
<dd>Launch hidden window search menu.</dd> 
<dt>menu-cmd</dt> 
<dd>Launch application search menu.</dd> 
<dt>menu-group</dt> 
<dd>Launch group search menu.</dd> 
<dt>menu-exec</dt> 
<dd>Launch “exec program” menu.</dd> 
<dt>menu-exec-wm</dt> 
<dd>Launch “exec WindowManager” menu.</dd> 
<dt>menu-ssh</dt> 
<dd>Launch “ssh” menu.</dd> 
<dt>group-toggle-[n]</dt> 
<dd>Toggle visibility of group n, where n is 1-9.</dd> 
<dt>group-only-[n]</dt> 
<dd>Show only group n, where n is 1-9, hiding other groups.</dd> 
<dt>group-last</dt> 
<dd>Show only the previously active group.</dd> 
<dt>group-close-[n]</dt> 
<dd>Close all windows in group n, where n is 1-9.</dd> 
<dt>group-toggle-all</dt> 
<dd>Toggle visibility of all groups.</dd> 
<dt>window-group</dt> 
<dd>Toggle group membership of current window.</dd> 
<dt>window-movetogroup-[n]</dt> 
<dd>Hide current window from display and move to group n, where n is 1-9.</dd> 
<dt>group-cycle</dt> 
<dd>Forward cycle through groups.</dd> 
<dt>group-rcycle</dt> 
<dd>Reverse cycle through groups.</dd> 
<dt>window-cycle</dt> 
<dd>Forward cycle through windows.</dd> 
<dt>window-rcycle</dt> 
<dd>Reverse cycle through windows.</dd> 
<dt>window-cycle-ingroup</dt> 
<dd>Forward cycle through windows in current group.</dd> 
<dt>window-rcycle-ingroup</dt> 
<dd>Reverse cycle through windows in current group.</dd> 
<dt>window-cycle-inclass</dt> 
<dd>Forward cycle through windows of the current window class.</dd> 
<dt>window-rcycle-inclass</dt> 
<dd>Reverse cycle through windows of the current window class.</dd> 
<dt>window-close</dt> 
<dd>Close current window.</dd> 
<dt>window-hide</dt> 
<dd>Hide current window.</dd> 
<dt>window-lower</dt> 
<dd>Lower current window.</dd> 
<dt>window-raise</dt> 
<dd>Raise current window.</dd> 
<dt>window-menu-label</dt> 
<dd>Label current window.</dd> 
<dt>window-freeze</dt> 
<dd>Freeze current window geometry.</dd> 
<dt>window-stick</dt> 
<dd>Stick current window to all groups (same as assigning to nogroup).</dd> 
<dt>window-fullscreen</dt> 
<dd>Full-screen current window (gap + border removed).</dd> 
<dt>window-maximize</dt> 
<dd>Maximize current window (gap + border honored).</dd> 
<dt>window-vmaximize</dt> 
<dd>Vertically maximize current window (gap + border honored).</dd> 
<dt>window-hmaximize</dt> 
<dd>Horizontally maximize current window (gap + border honored).</dd> 
<dt>window-htile</dt> 
<dd>Current window is placed at the top of the screen, maximized horizontally and resized to <var>htile</var> (default half) of the vertical screen space. Other windows in its group share remaining screen space.</dd> 
<dt>window-vtile</dt> 
<dd>Current window is placed on the left of the screen, maximized vertically and resized to <var>vtile</var> (default half) of the horizontal screen space. Other windows in its group share remaining screen space.</dd> 
<dt>window-move</dt> 
<dd>Move current window.</dd> 
<dt>window-resize</dt> 
<dd>Resize current window.</dd> 
<dt>window-move-up</dt> 
<dd>Move window <var>moveamount</var> pixels up.</dd> 
<dt>window-move-down</dt> 
<dd>Move window <var>moveamount</var> pixels down.</dd> 
<dt>window-move-right</dt> 
<dd>Move window <var>moveamount</var> pixels right.</dd> 
<dt>window-move-left</dt> 
<dd>Move window <var>moveamount</var> pixels left.</dd> 
<dt>window-move-up-big</dt> 
<dd>Move window 10 times <var>moveamount</var> pixels up.</dd> 
<dt>window-move-down-big</dt> 
<dd>Move window 10 times <var>moveamount</var> pixels down.</dd> 
<dt>window-move-right-big</dt> 
<dd>Move window 10 times <var>moveamount</var> pixels right.</dd> 
<dt>window-move-left-big</dt> 
<dd>Move window 10 times <var>moveamount</var> pixels left.</dd> 
<dt>window-resize-up</dt> 
<dd>Resize window <var>moveamount</var> pixels up.</dd> 
<dt>window-resize-down</dt> 
<dd>Resize window <var>moveamount</var> pixels down.</dd> 
<dt>window-resize-right</dt> 
<dd>Resize window <var>moveamount</var> pixels right.</dd> 
<dt>window-resize-left</dt> 
<dd>Resize window <var>moveamount</var> pixels left.</dd> 
<dt>window-resize-up-big</dt> 
<dd>Resize window 10 times <var>moveamount</var> pixels up.</dd> 
<dt>window-resize-down-big</dt> 
<dd>Resize window 10 times <var>moveamount</var> pixels down.</dd> 
<dt>window-resize-right-big</dt> 
<dd>Resize window 10 times <var>moveamount</var> pixels right.</dd> 
<dt>window-resize-left-big</dt> 
<dd>Resize window 10 times <var>moveamount</var> pixels left.</dd> 
<dt>window-snap-center</dt> 
<dd>Snap window to center.</dd> 
<dt>window-snap-up</dt> 
<dd>Snap window to top edge.</dd> 
<dt>window-snap-down</dt> 
<dd>Snap window to bottom edge.</dd> 
<dt>window-snap-right</dt> 
<dd>Snap window to right edge.</dd> 
<dt>window-snap-left</dt> 
<dd>Snap window to left edge.</dd> 
<dt>window-snap-up-right</dt> 
<dd>Snap window to top-right corner.</dd> 
<dt>window-snap-up-left</dt> 
<dd>Snap window to top-left corner.</dd> 
<dt>window-snap-down-right</dt> 
<dd>Snap window to bottom-right corner.</dd> 
<dt>window-snap-down-left</dt> 
<dd>Snap window to bottom-left corner.</dd> 
<dt>pointer-move-up</dt> 
<dd>Move pointer <var>moveamount</var> pixels up.</dd> 
<dt>pointer-move-down</dt> 
<dd>Move pointer <var>moveamount</var> pixels down.</dd> 
<dt>pointer-move-right</dt> 
<dd>Move pointer <var>moveamount</var> pixels right.</dd> 
<dt>pointer-move-left</dt> 
<dd>Move pointer <var>moveamount</var> pixels left.</dd> 
<dt>pointer-move-up-big</dt> 
<dd>Move pointer 10 times <var>moveamount</var> pixels up.</dd> 
<dt>pointer-move-down-big</dt> 
<dd>Move pointer 10 times <var>moveamount</var> pixels down.</dd> 
<dt>pointer-move-right-big</dt> 
<dd>Move pointer 10 times <var>moveamount</var> pixels right.</dd> 
<dt>pointer-move-left-big</dt> 
<dd>Move pointer 10 times <var>moveamount</var> pixels left.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.cwmrc</dt> 
<dd>Default cwm(1) configuration file.</dd>
</dl> <h2>EXAMPLES</h2> <pre># Set default Xft(3) font
fontname &quot;sans-serif:pixelsize=14:bold&quot;

# Turn on sticky-group mode
sticky yes

# Any entry here is shown in the application menu
command firefox		firefox
command xmms		xmms
command top		&quot;xterm -e top&quot;

# Autogroup definitions
autogroup 3 &quot;aterm,XTerm&quot;
autogroup 3 &quot;xterm,XTerm&quot;

# Ignore programs by that name by not drawing borders around them.
ignore XMMS
ignore xwi
ignore xapm
ignore xclock

# Key bindings
bind-key CM-r		window-menu-label
bind-key CS-Return	&quot;xterm -e top&quot;
bind-key C4-equal	window-vmaximize
bind-key C4S-equal	window-hmaximize
bind-key M-1		group-only-1
bind-key M-2		group-only-2
bind-key M-3		group-only-3
bind-key MS-1		window-movetogroup-1
bind-key MS-2		window-movetogroup-2
bind-key MS-3		window-movetogroup-3
unbind-key 4-o
unbind-key CM-equal
unbind-key CMS-equal

# Mouse bindings
bind-mouse M-2		window-lower
bind-mouse M-3		window-resize</pre> <h2>SEE ALSO</h2>
<p>cwm(1)</p> <h2>HISTORY</h2>
<p>The <code>cwmrc</code> file format first appeared in OpenBSD 4.4.</p>
