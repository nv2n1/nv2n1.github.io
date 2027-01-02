---
title: "dwm.maintainer(1)"
name: "dwm-maintainer"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dwm-maintainer/"
description: "dwm – dynamic window manager"
---

<p>dwm – dynamic window manager</p> <h2>SYNOPSIS</h2>
<pre><code>dwm [-v]</code></pre><h2>DESCRIPTION</h2>
<p>dwm is a dynamic window manager for X. It manages windows in tiled, monocle and floating layouts. Either layout can be applied dynamically, optimising the environment for the application in use and the task performed.</p>
<p>In tiled layouts windows are managed in a master and stacking area. The master area on the left contains one window by default, and the stacking area on the right contains all other windows. The number of master area windows can be adjusted from zero to an arbitrary number. In monocle layout all windows are maximised to the screen size. In floating layout windows can be resized and moved freely. Dialog windows are always managed floating, regardless of the layout applied.</p>
<p>Windows are grouped by tags. Each window can be tagged with one or multiple tags. Selecting certain tags displays all windows with these tags.</p>
<p>Each screen contains a small status bar which displays all available tags, the layout, the title of the focused window, and the text read from the root window name property, if the screen is focused. A floating window is indicated with an empty square and a maximised floating window is indicated with a filled square before the windows title. The selected tags are indicated with a different color. The tags of the focused window are indicated with a filled square in the top left corner. The tags which are applied to one or more windows are indicated with an empty square in the top left corner.</p>
<p>dwm draws a small border around windows to indicate the focus state.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>prints version information to stderr, then exits.</dd>
</dl> <h2>USAGE</h2> <h3>Status bar</h3>
<dl> 
<dt><b>X root window name</b></dt> 
<dd>is read and displayed in the status text area. It can be set with the <b><a href="/docs/linux/man/1-xsetroot/">xsetroot</a></b>(1) command.</dd> 
<dt><b>Button1</b></dt> 
<dd>click on a tag label to display all windows with that tag, click on the layout label toggles between tiled and floating layout.</dd> 
<dt><b>Button3</b></dt> 
<dd>click on a tag label adds/removes all windows with that tag to/from the view.</dd> 
<dt><b>Mod1-Button1</b></dt> 
<dd>click on a tag label applies that tag to the focused window.</dd> 
<dt><b>Mod1-Button3</b></dt> 
<dd>click on a tag label adds/removes that tag to/from the focused window.</dd>
</dl> <h3>Keyboard commands</h3>
<dl> 
<dt><b>Mod1-Shift-Return</b></dt> 
<dd>Start <b>st(1).</b></dd> 
<dt><b>Mod1-p</b></dt> 
<dd>Spawn <b><a href="/docs/linux/man/1-dmenu/">dmenu</a>(1)</b> for launching other programs.</dd> 
<dt><b>Mod1-,</b></dt> 
<dd>Focus previous screen, if any.</dd> 
<dt><b>Mod1-.</b></dt> 
<dd>Focus next screen, if any.</dd> 
<dt><b>Mod1-Shift-,</b></dt> 
<dd>Send focused window to previous screen, if any.</dd> 
<dt><b>Mod1-Shift-.</b></dt> 
<dd>Send focused window to next screen, if any.</dd> 
<dt><b>Mod1-b</b></dt> 
<dd>Toggles bar on and off.</dd> 
<dt><b>Mod1-t</b></dt> 
<dd>Sets tiled layout.</dd> 
<dt><b>Mod1-f</b></dt> 
<dd>Sets floating layout.</dd> 
<dt><b>Mod1-m</b></dt> 
<dd>Sets monocle layout.</dd> 
<dt><b>Mod1-space</b></dt> 
<dd>Toggles between current and previous layout.</dd> 
<dt><b>Mod1-j</b></dt> 
<dd>Focus next window.</dd> 
<dt><b>Mod1-k</b></dt> 
<dd>Focus previous window.</dd> 
<dt><b>Mod1-i</b></dt> 
<dd>Increase number of windows in master area.</dd> 
<dt><b>Mod1-d</b></dt> 
<dd>Decrease number of windows in master area.</dd> 
<dt><b>Mod1-l</b></dt> 
<dd>Increase master area size.</dd> 
<dt><b>Mod1-h</b></dt> 
<dd>Decrease master area size.</dd> 
<dt><b>Mod1-Return</b></dt> 
<dd>Zooms/cycles focused window to/from master area (tiled layouts only).</dd> 
<dt><b>Mod1-Shift-c</b></dt> 
<dd>Close focused window.</dd> 
<dt><b>Mod1-Shift-space</b></dt> 
<dd>Toggle focused window between tiled and floating state.</dd> 
<dt><b>Mod1-Tab</b></dt> 
<dd>Toggles to the previously selected tags.</dd> 
<dt><b>Mod1-Shift-[1..n]</b></dt> 
<dd>Apply nth tag to focused window.</dd> 
<dt><b>Mod1-Shift-0</b></dt> 
<dd>Apply all tags to focused window.</dd> 
<dt><b>Mod1-Control-Shift-[1..n]</b></dt> 
<dd>Add/remove nth tag to/from focused window.</dd> 
<dt><b>Mod1-[1..n]</b></dt> 
<dd>View all windows with nth tag.</dd> 
<dt><b>Mod1-0</b></dt> 
<dd>View all windows with any tag.</dd> 
<dt><b>Mod1-Control-[1..n]</b></dt> 
<dd>Add/remove all windows with nth tag to/from the view.</dd> 
<dt><b>Mod1-Shift-q</b></dt> 
<dd>Quit dwm.</dd>
</dl> <h3>Mouse commands</h3>
<dl> 
<dt><b>Mod1-Button1</b></dt> 
<dd>Move focused window while dragging. Tiled windows will be toggled to the floating state.</dd> 
<dt><b>Mod1-Button2</b></dt> 
<dd>Toggles focused window between floating and tiled state.</dd> 
<dt><b>Mod1-Button3</b></dt> 
<dd>Resize focused window while dragging. Tiled windows will be toggled to the floating state.</dd>
</dl> <h2>CUSTOMIZATION</h2>
<p>dwm is customized by creating a custom config.h and (re)compiling the source code. This keeps it fast, secure and simple.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dmenu/">dmenu</a></b>(1), <b>st</b>(1)</p> <h2>ISSUES</h2>
<p>Java applications which use the XToolkit/XAWT backend may draw grey windows only. The XToolkit/XAWT backend breaks ICCCM-compliance in recent JDK 1.5 and early JDK 1.6 versions, because it assumes a reparenting window manager. Possible workarounds are using JDK 1.4 (which doesn't contain the XToolkit/XAWT backend) or setting the environment variable <b>AWT_TOOLKIT=MToolkit</b> (to use the older Motif backend instead) or running <b>xprop -root -f _NET_WM_NAME 32a -set _NET_WM_NAME LG3D</b> or <b>wmname LG3D</b> (to pretend that a non-reparenting window manager is running that the XToolkit/XAWT backend can recognize) or when using OpenJDK setting the environment variable <b>_JAVA_AWT_WM_NONREPARENTING=1</b>.</p> <h2>BUGS</h2>
<p>Send all bug reports with a patch to hackers@suckless.org.</p>
