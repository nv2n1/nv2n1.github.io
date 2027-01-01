---

title: "wmctrl(1)"
name: "wmctrl"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmctrl/"
description: "wmctrl – interact with a EWMH/NetWM compatible X Window Manager."
---

<p>wmctrl – interact with a EWMH/NetWM compatible X Window Manager.</p> <h2>SYNOPSIS</h2>
<pre><code>wmctrl [ options | actions ]...</code></pre><h2>DESCRIPTION</h2>
<p><b>wmctrl</b> is a command that can be used to interact with an X Window manager that is compatible with the EWMH/NetWM specification. <b>wmctrl</b> can query the window manager for information, and it can request that certain window management actions be taken.</p>

<p><b>wmctrl</b> is controlled entirely by its command line arguments. The command line arguments are used to specify the action to be performed (with options that modify behavior) and any arguments that might be needed to perform the actions.</p>

<p>The following sections define the supported actions and options. Arguments to the actions and options are written in the form <i>&lt;ARGNAME&gt;</i> in the descriptions below. The detailed syntax for writing arguments are in a single section dedicated to that purpose.</p>

 <h2>ACTIONS</h2>
<p>The following command line arguments can be specified to invoke a <b>wmctrl</b> action. Only one action can be executed with the invocation of the <b>wmctrl</b> command.</p>

<dl> 
<dt><b>-a</b><i> &lt;WIN&gt;</i></dt> 
<dd>Switch to the desktop containing the window <i>&lt;WIN&gt;</i>, (see below) raise the window, and give it focus.  </dd> 
<dt><b>-b ( add | remove | toggle),</b><i>prop1</i><b> [,</b><i>prop2</i><b> ]</b></dt> 
<dd>Add, remove, or toggle up to two window properties simultaneously. The window that is being modified must be identified with a <b>-r</b> action. The property change is achieved by using the EWMH _NET_WM_STATE request. The supported property names (for <i>prop1</i> and <i>prop2</i>) are <b>modal</b>, <b>sticky</b>, <b>maximized_vert</b>, <b>maximized_horz</b>, <b>shaded</b>, <b>skip_taskbar</b>, <b>skip_pager</b>, <b>hidden</b>, <b>fullscreen</b>, <b>above</b> and <b>below</b>. Two properties are supported to allow operations like maximizing a window to full screen mode. Note that this action is made up of exactly two shell command line arguments.   </dd> 
<dt><b>-c</b><i> &lt;WIN&gt;</i></dt> 
<dd>Close the window <i>&lt;WIN&gt;</i> gracefully.  </dd> 
<dt><b>-Y</b><i> &lt;WIN&gt;</i></dt> 
<dd>Iconify the window <i>&lt;WIN&gt;</i> .  </dd> 
<dt><b>-d</b></dt> 
<dd>List all desktops managed by the window manager. One line is output for each desktop, with the line broken up into space separated columns. The first column contains an integer desktop number. The second column contains a '*' character for the current desktop, otherwise it contains a '-' character. The next two columns contain the fixed string <b>DG:</b> and then the desktop geometry as '<i>&lt;width&gt;</i>x<i>&lt;height&gt;</i>' (<i>e.g.</i> '1280x1024'). The following two columns contain the fixed string <b>VP:</b> and then the viewport position in the format '<i>&lt;x&gt;</i>,<i>&lt;y&gt;</i>' (<i>e.g.</i> '0,0'). The next three columns after this contains the fixed string <b>WA:</b> and then two columns with the workarea geometry as '<i>X</i>,<i>Y</i> and <i>W</i>x<i>H</i>' (<i>e.g.</i> '0,0 1280x998'). The rest of the line contains the name of the desktop (possibly containing multiple spaces).  </dd> 
<dt><b>-e</b><i> &lt;MVARG&gt;</i></dt> 
<dd>Resize and move a window that has been specified with a <b>-r</b> action according to the <i>&lt;MVARG&gt;</i> argument.  </dd> 
<dt><b>-g</b><i> w</i><b>,</b><i>h</i></dt> 
<dd>Change the geometry (common size) of all desktops so they are <i>w</i> pixels wide and <i>h</i> pixels high. <i>w</i> and <i>h</i> must be positive integers. A window manager may ignore this request.  </dd> 
<dt><b>-h</b></dt> 
<dd>Print help text about program usage.  </dd> 
<dt><b>-I</b><i> name</i></dt> 
<dd>Set the icon name (short title) of the window specified by a <b>-r</b> action to <i>name</i>.  </dd> 
<dt><b>-k ( on | off | toggle )</b></dt> 
<dd>Turn on or off or toggle the window manager's &quot;show the desktop&quot; mode (if the window manager implements this feature).  </dd> 
<dt><b>-M</b><i> path</i></dt> 
<dd>Set the mini-icon of the window specified by a <b>-r</b> action to the xpm bitmap in <i>path</i>.  </dd> 
<dt><b>-l</b></dt> 
<dd>List the windows being managed by the window manager. One line is output for each window, with the line broken up into space separated columns. The first column always contains the window identity as a hexadecimal integer, and the second column always contains the desktop number (a -1 is used to identify a sticky window). If the <b>-p</b> option is specified the next column will contain the PID for the window as a decimal integer. If the <b>-G</b> option is specified then four integer columns will follow: x-offset, y-offset, width and height. The next column always contains the client machine name. The remainder of the line contains the window title (possibly with multiple spaces in the title).  </dd> 
<dt><b>-m</b></dt> 
<dd>Display information about the window manager and the environment.  </dd> 
<dt><b>-n</b><i> N</i></dt> 
<dd>Change the number of desktops to <i>N</i> (a non-negative integer).  </dd> 
<dt><b>-N</b><i> name</i></dt> 
<dd>Set the name (long title) of the window specified by a <b>-r</b> action to <i>name</i>.   </dd> 
<dt><b>-o</b><i> x</i><b>,</b><i>y</i></dt> 
<dd>Change the viewport for the current desktop. The values <i>x</i> and <i>y</i> are numeric offsets that specify the position of the top left corner of the viewport. A window manager may ignore this request.  </dd> 
<dt><b>-r</b><i> &lt;WIN&gt;</i></dt> 
<dd>Specify a target window for an action.  </dd> 
<dt><b>-R</b><i> &lt;WIN&gt;</i></dt> 
<dd>Move the window <i>&lt;WIN&gt;</i> to the current desktop, raise the window, and give it focus.  </dd> 
<dt><b>-s</b><i> &lt;DESK&gt;</i></dt> 
<dd>Switch to the desktop <i>&lt;DESK&gt;</i>.  </dd> 
<dt><b>-t</b><i> &lt;DESK&gt;</i></dt> 
<dd>Move a window that has been specified with the <b>-r</b> action to the desktop <i>&lt;DESK&gt;</i>.  </dd> 
<dt><b>-T</b><i> name</i></dt> 
<dd>Set the both the name (long title) and icon name (short title) of the window specified by a <b>-r</b> action to <i>name</i>. This action is like using the <b>-N</b> and <b>-I</b> actions at the same time (which would otherwise be impossible since <b>wmctrl</b> can execute only one action at a time).   </dd>
</dl> <h2>OPTIONS</h2>
<p>The following options modify the default actions, or they modify the interpretation of arguments.</p>

<dl> 
<dt><b>-F</b></dt> 
<dd>Window name arguments (<i>&lt;WIN&gt;</i>) are to be treated as exact window titles that are case sensitive. Without this options window titles are considered to be case insensitive substrings of the full window title.  </dd> 
<dt><b>-G</b></dt> 
<dd>Include geometry information in the output of the <b>-l</b> action.  </dd> 
<dt><b>-S</b></dt> 
<dd>List windows in stacking order (bottom to top).  </dd> 
<dt><b>-i</b></dt> 
<dd>Interpret window arguments (<i>&lt;WIN&gt;</i>) as a numeric value rather than a string name for the window. If the numeric value starts with the prefix '0x' it is assumed to be a hexadecimal number.  </dd> 
<dt><b>-p</b></dt> 
<dd>Include PIDs in the window list printed by the <b>-l</b> action. Prints a PID of '0' if the application owning the window does not support it.  </dd> 
<dt><b>-u</b></dt> 
<dd>Override auto-detection and force UTF-8 mode.  </dd> 
<dt><b>-v</b></dt> 
<dd>Provide verbose output. This is really useful when debugging <b>wmctrl</b> itself.  </dd> 
<dt><b>-w</b><i> [ &lt;WORKAROUND&gt;[,&lt;WORKAROUND&gt;]... ]</i></dt> 
<dd>Use workarounds specified in the argument.  </dd> 
<dt><b>-x</b></dt> 
<dd>Include WM_CLASS in the window list or interpret &lt;WIN&gt; as the WM_CLASS name.   </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>&lt;DESK&gt;</i></dt> 
<dd>A Desktop is always specified by an integer which represents the desktop numbers. Desktop numbers start at 0.  </dd> 
<dt><i>&lt;MVARG&gt;</i></dt> 
<dd>A move and resize argument has the format <b>'</b><i>g</i><b>,</b><i>x</i><b>,</b><i>y,</i><b>w</b><i>,</i><b>h</b><i>'.</i> All five components are integers. The first value, <i>g</i>, is the gravity of the window, with 0 being the most common value (the default value for the window). Please see the EWMH specification for other values.</dd>
<dd>The four remaining values are a standard geometry specification: <i>x</i><b>,</b><i>y</i> is the position of the top left corner of the window, and <i>w</i><b>,</b><i>h</i> is the width and height of the window, with the exception that the value of -1 in any position is interpreted to mean that the current geometry value should not be modified.   </dd></dl>
<dl> 
<dt><i>&lt;WIN&gt;</i></dt> 
<dd>This argument specifies a window that is the target of an action. By default the argument is treated as if were a string, and windows are examined until one is found with a title that contains the specified string as a substring. The substring matching is done in a case insensitive manner. The <b>-F</b> option may be used to force exact, case sensitive title matching. The option <b>-i</b> may be used to interpret the window target as a numeric window identity instead of a string.</dd>
<dd>The window name string <b>:SELECT:</b> is treated specially. If this window name is used then <b>wmctrl</b> waits for the user to select the target window by clicking on it.</dd> 
 
<dd>The window name string <b>:ACTIVE:</b> may be used to instruct <b>wmctrl</b> to use the currently active window for the action.   </dd></dl>
<dl> 
<dt><i>&lt;WORKAROUND&gt;</i></dt> 
<dd>There is only one work around currently implemented. It is specified by using the string <b>DESKTOP_TITLES_INVALID_UTF8</b> and it causes the printing of non-ASCII desktop tiles correctly when using Window Maker.    </dd>
</dl> <h2>EXAMPLES</h2>
<p>Getting a list of windows managed by the window manager</p>
<dl> 
 
<dd>wmctrl -l</dd>
</dl>
<p>Getting a list of windows with PID and geometry information.</p>
<dl> 
 
<dd>wmctrl -p -G -l</dd>
</dl>
<p>Going to the window with a name containing 'emacs' in it</p>
<dl> 
 
<dd>wmctrl -a emacs</dd>
</dl>
<p>Shade a window with a title that contains the word 'mozilla'</p>
<dl> 
 
<dd>wmctrl -r mozilla -b add,shaded</dd>
</dl>
<p>Close a very specifically titled window sticky</p>
<dl> 
 
<dd>wmctrl -F -c 'Debian bug tracking system - Mozilla'</dd>
</dl>
<p>Set the 'stickiness' of a window with a specific window identity</p>
<dl> 
 
<dd>wmctrl -i -r 0x0120002 -b add,sticky</dd>
</dl>
<p>Change the title of window to a specified string but choose the window by clicking on it</p>
<dl> 
 
<dd>wmctrl -r :SELECT: -T &quot;Selected Window&quot;</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-zenity/">zenity</a></b>(1) is a useful dialog program for building scripts with <b>wmctrl</b>.</p>
<p>Some examples of EWMH/NetWM compatible window managers include recent versions of Enlightenment, Icewm, Kwin, Sawfish and Xfce.</p> <h2>AUTHOR</h2>
<p>wmctrl was written by Tomas Styblo &lt;tripie@cpan.org&gt;.</p>
<p>This manual page was written by Shyamal Prasad &lt;shyamal@member.fsf.org&gt; for the Debian project (but may be used by others).</p>
