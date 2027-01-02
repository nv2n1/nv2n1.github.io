---
title: "dvtm(1)"
name: "dvtm"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvtm/"
description: "dvtm – dynamic virtual terminal manager"
---

<p><code>dvtm</code> – dynamic virtual terminal manager</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dvtm</code></td> <td>[<code>-v</code>] [<code>-M</code>] [<code>-m</code> <var>modifier</var>] [<code>-d</code> <var>delay</var>] [<code>-h</code> <var>lines</var>] [<code>-t</code> <var>title</var>] [<code>-s</code> <var>status-fifo</var>] [<code>-c</code> <var>cmd-fifo</var>] [<var>command</var> <var>...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dvtm</code> is a dynamic tiling window manager for the console.</p>
<p>As a console window manager it tries to make it easy to work with multiple console based applications.</p>
<dl> 
<dt><code>-v</code></dt> 
<dd>Print version information to standard output and exit.</dd> 
<dt><code>-M</code></dt> 
<dd>Toggle default mouse grabbing upon startup. Use this to allow normal mouse operation under X.</dd> 
<dt><code>-m</code> <var>modifier</var></dt> 
<dd>Set command modifier at runtime.</dd> 
<dt><code>-d</code> <var>delay</var></dt> 
<dd>Set the delay ncurses waits before deciding if a character that might be part of an escape sequence is actually part of an escape sequence.</dd> 
<dt><code>-h</code> <var>lines</var></dt> 
<dd>Set the scrollback history buffer size at runtime.</dd> 
<dt><code>-t</code> <var>title</var></dt> 
<dd>Set a static terminal <var>title</var> and don't change it to the one of the currently focused window.</dd> 
<dt><code>-s</code> <var>status-fifo</var></dt> 
<dd>Open or create the named pipe status-fifo read its content and display it in the statusbar. See the dvtm-status(1) script for an usage example.</dd> 
<dt><code>-c</code> <var>cmd-fifo</var></dt> 
<dd>Open or create the named pipe cmd-fifo and look for commands to execute which were defined in config.h.</dd> 
<dt><var>command</var> <var>...</var></dt> 
<dd>Execute <var>command</var> (s), each in a separate window.</dd>
</dl> <h2>USAGE</h2> <h3>Keyboard commands</h3>
<p>Each keybinding begins with <code>Mod</code> which defaults to <code>^g</code> but can be changed in config.h or with the <code>-m</code> command line option.</p>
<dl> 
<dt><code>Mod-c</code></dt> 
<dd>Create a new shell window.</dd> 
<dt><code>Mod-C</code></dt> 
<dd>Create a new shell window using the current working directory of the focused window.</dd> 
<dt><code>Mod-x-x</code></dt> 
<dd>Close focused window.</dd> 
<dt><code>Mod-l</code></dt> 
<dd>Increases the master area width about 5% (all except grid and fullscreen layout).</dd> 
<dt><code>Mod-h</code></dt> 
<dd>Decreases the master area width about 5% (all except grid and fullscreen layout).</dd> 
<dt><code>Mod-i</code></dt> 
<dd>Increase number of windows displayed in the master area.</dd> 
<dt><code>Mod-d</code></dt> 
<dd>Decrease number of windows displayed in the master area.</dd> 
<dt><code>Mod-j</code></dt> 
<dd>Focus next window.</dd> 
<dt><code>Mod-k</code></dt> 
<dd>Focus previous window.</dd> 
<dt><code>Mod-J</code></dt> 
<dd>Focus window below.</dd> 
<dt><code>Mod-K</code></dt> 
<dd>Focus window above.</dd> 
<dt><code>Mod-H</code></dt> 
<dd>Focus window to the left.</dd> 
<dt><code>Mod-L</code></dt> 
<dd>Focus window to the right.</dd> 
<dt><code>Mod-[0..9]</code></dt> 
<dd>Focus the [0..9]-th window.</dd> 
<dt><code>Mod-Tab</code></dt> 
<dd>Focus previously selected window.</dd> 
<dt><code>Mod-.</code></dt> 
<dd>Toggle minimization of current window.</dd> 
<dt><code>Mod-m</code></dt> 
<dd>Maximize current window (change to fullscreen layout).</dd> 
<dt><code>Shift-PageUp</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>Mod-PageUp</code></dt> 
<dd>Scroll up.</dd> 
<dt><code>Shift-PageDown</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>Mod-PageDown</code></dt> 
<dd>Scroll down.</dd> 
<dt><code>Mod-Space</code></dt> 
<dd>Toggle between defined layouts (affects all windows).</dd> 
<dt><code>Mod-Enter</code></dt> 
<dd>Zooms/cycles current window to/from master area.</dd> 
<dt><code>Mod-f</code></dt> 
<dd>Change to vertical stack tiling layout.</dd> 
<dt><code>Mod-b</code></dt> 
<dd>Change to bottom stack tiling layout.</dd> 
<dt><code>Mod-g</code></dt> 
<dd>Change to grid layout.</dd> 
<dt><code>Mod-s</code></dt> 
<dd>Show/hide the status bar.</dd> 
<dt><code>Mod-S</code></dt> 
<dd>Toggle position of the status bar between top and bottom.</dd> 
<dt><code>Mod-r</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>Mod-^L</code></dt> 
<dd>Redraw whole screen.</dd> 
<dt><code>Mod-a</code></dt> 
<dd>Toggle keyboard multiplexing mode, if activated keypresses are sent to all visible windows.</dd> 
<dt><code>Mod-M</code></dt> 
<dd>Toggle dvtm mouse grabbing.</dd> 
<dt><code>Mod-e</code></dt> 
<dd>Enter copy mode (see section below for further information).</dd> 
<dt><code>Mod-/</code></dt> 
<dd>Enter copy mode and start searching forward (assumes a vi-like editor).</dd> 
<dt><code>Mod-p</code></dt> 
<dd>Paste last copied text from copy mode at current cursor position.</dd> 
<dt><code>Mod-?</code></dt> 
<dd>Show this manual page.</dd> 
<dt><code>Mod-Mod</code></dt> 
<dd>Send the Mod key.</dd> 
<dt><code>Mod-F[1..n]</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>Mod-v-[1..n]</code></dt> 
<dd>View all windows with n-th tag.</dd> 
<dt><code>Mod-0</code></dt> 
<dd>View all windows with any tag.</dd> 
<dt><code>Mod-v-Tab</code></dt> 
<dd>Toggles to the previously selected tags.</dd> 
<dt><code>Mod-V-[1..n]</code></dt> 
<dd>Add/remove all windows with nth tag to/from the view.</dd> 
<dt><code>Mod-t-[1..n]</code></dt> 
<dd>Apply nth tag to focused window.</dd> 
<dt><code>Mod-T-[1..n]</code></dt> 
<dd>Add/remove nth tag to/from focused window.</dd> 
<dt><code>Mod-q-q</code></dt> 
<dd>Quit dvtm.</dd>
</dl> <h3>Mouse commands</h3>
<p>By default dvtm captures mouse events to provide the actions listed below. Unfortunately this interferes with the standard X copy and paste mechanism. To work around this you need to hold down <code>Shift</code> while selecting or pasting text. Alternatively you can disable mouse support at compile time, start dvtm with the <code>-M</code> flag or toggle mouse support during runtime with <code>Mod-M</code>.</p>
<dl> 
<dt><code>Button1 click</code></dt> 
<dd>Focus window.</dd> 
<dt><code>Button1 double click</code></dt> 
<dd>Focus window and toggle maximization.</dd> 
<dt><code>Button2 click</code></dt> 
<dd>Zoom/cycle current window to/from master area.</dd> 
<dt><code>Button3 click</code></dt> 
<dd>Toggle minimization of current window.</dd>
</dl> <h3>Copy mode</h3>
<p>Copy mode gives easy access to past output by piping it to dvtm-editor(1), opening an editor. What the editor writes will be stored in an internal register and can be pasted into other clients (via <code>Mod-p ).</code></p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><code>DVTM</code></dt> 
<dd>Each process spawned by dvtm will have this variable set to the dvtm version it is running under.</dd> 
<dt><code>DVTM_WINDOW_ID</code></dt> 
<dd>Each process also has access to its constant and unique window id.</dd> 
<dt><code>DVTM_CMD_FIFO</code></dt> 
<dd>If the -c command line argument was specified upon dvtm startup, this variable will be set to the file name of the named pipe. Thus allowing the process to send commands back to dvtm.</dd> 
<dt><code>DVTM_TERM</code></dt> 
<dd>By default dvtm uses its own terminfo file and therefore sets <code>TERM=dvtm</code> within the client windows. This can be overridden by setting the <code>DVTM_TERM</code> environment variable to a valid terminal name before launching dvtm.</dd> 
<dt><code>DVTM_EDITOR</code></dt> 
<dd>When entering the copymode dvtm pipes the whole scroll back buffer to dvtm-editor(1) which opens the content in <code>DVTM_EDITOR</code>, with fallbacks to <code>VISUAL</code>, <code>EDITOR</code> and <a href="/docs/linux/man/1-vi/">vi</a>(1) config.h is used instead.</dd>
</dl> <h2>EXAMPLE</h2>
<p>See the dvtm-status(1) script as an example of how to display text in the status bar.</p> <h2>FILES</h2>
<p><code>dvtm</code> is customized by creating a custom config.h and (re)compiling the source code. This keeps it fast, secure and simple.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-abduco/">abduco</a>(1), dvtm-status(1)</p> <h2>AUTHOR</h2>
<p>dvtm is written Marc André Tanner &lt;<a href="mailto:mat">mat</a> <a href="mailto:at">at</a> <a href="mailto:brain-dump.org">brain-dump.org</a>&gt;</p>
