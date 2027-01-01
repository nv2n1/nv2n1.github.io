---
title: "mate-terminal.wrapper(1)"
name: "mate-terminal-wrapper"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mate-terminal-wrapper/"
description: "mate-terminal – manual page for MATE Terminal Emulator"
---

<p>mate-terminal – manual page for MATE Terminal Emulator</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>mate-terminal [OPTION...]</dd>
</dl> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-terminal</b></dt> 
<dd>Show terminal options</dd> 
<dt><b>--help-window-options</b></dt> 
<dd>Show per-window options</dd> 
<dt><b>--help-terminal-options</b></dt> 
<dd>Show per-terminal options</dd> 
<dt><b>--help-gtk</b></dt> 
<dd>Show GTK+ Options</dd> 
<dt><b>--help-sm-client</b></dt> 
<dd>Show session management options</dd>
</dl> <h3>Options to open new windows or terminal tabs; more than one of these may be specified:</h3>
<dl> 
<dt><b>--window</b></dt> 
<dd>Open a new window containing a tab with the default profile</dd> 
<dt><b>--tab</b></dt> 
<dd>Open a new tab in the last-opened window with the default profile</dd>
</dl> <h3>Window options; if used before the first --window or --tab argument, sets the default for all windows:</h3>
<dl> 
<dt><b>--show-menubar</b></dt> 
<dd>Turn on the menubar</dd> 
<dt><b>--hide-menubar</b></dt> 
<dd>Turn off the menubar</dd> 
<dt><b>--maximize</b></dt> 
<dd>Maximize the window</dd> 
<dt><b>--full-screen</b></dt> 
<dd>Full-screen the window</dd> 
<dt><b>--geometry</b>=<i>GEOMETRY</i></dt> 
<dd>Set the window size; for example: 80x24, or 80x24+200+200 (COLSxROWS+X+Y)</dd> 
<dt><b>--role</b>=<i>ROLE</i></dt> 
<dd>Set the window role</dd> 
<dt><b>--icon</b>=<i>ICON</i></dt> 
<dd>Set the window icon</dd> 
<dt><b>--active</b></dt> 
<dd>Set the last specified tab as the active one in its window</dd>
</dl> <h3>Terminal options; if used before the first --window or --tab argument, sets the default for all terminals:</h3>
<dl> 
<dt><b>-e</b>, <b>--command</b></dt> 
<dd>Execute the argument to this option inside the terminal</dd> 
<dt><b>-x</b>, <b>--execute</b></dt> 
<dd>Execute the remainder of the command line inside the terminal</dd> 
<dt><b>--profile</b>=<i>PROFILE-NAME</i></dt> 
<dd>Use the given profile instead of the default profile</dd> 
<dt><b>-t</b>, <b>--title</b>=<i>TITLE</i></dt> 
<dd>Set the terminal title</dd> 
<dt><b>--working-directory</b>=<i>DIRNAME</i></dt> 
<dd>Set the working directory</dd> 
<dt><b>--zoom</b>=<i>ZOOM</i></dt> 
<dd>Set the terminal's zoom factor (1.0 = normal size)</dd>
</dl>
<p>GTK+ Options</p>
<dl> 
<dt><b>--class</b>=<i>CLASS</i></dt> 
<dd>Program class as used by the window manager</dd> 
<dt><b>--name</b>=<i>NAME</i></dt> 
<dd>Program name as used by the window manager</dd> 
<dt><b>--screen</b>=<i>SCREEN</i></dt> 
<dd>X screen to use</dd> 
<dt><b>--sync</b></dt> 
<dd>Make X calls synchronous</dd> 
<dt><b>--gtk-module</b>=<i>MODULES</i></dt> 
<dd>Load additional GTK+ modules</dd> 
<dt><b>--g-fatal-warnings</b></dt> 
<dd>Make all warnings fatal</dd>
</dl> <h3>Session management options:</h3>
<dl> 
<dt><b>--sm-client-disable</b></dt> 
<dd>Disable connection to session manager</dd> 
<dt><b>--sm-client-state-file</b>=<i>FILE</i></dt> 
<dd>Specify file containing saved configuration</dd> 
<dt><b>--sm-client-id</b>=<i>ID</i></dt> 
<dd>Specify session management ID</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>--disable-factory</b></dt> 
<dd>Do not register with the activation nameserver, do not re-use an active terminal</dd> 
<dt><b>--load-config</b>=<i>FILE</i></dt> 
<dd>Load a terminal configuration file</dd> 
<dt><b>--save-config</b>=<i>FILE</i></dt> 
<dd>Save the terminal configuration to a file</dd> 
<dt><b>--display</b>=<i>DISPLAY</i></dt> 
<dd>X display to use</dd>
</dl> <h2>Author</h2>
<p>Adam Erdman &lt;hekel@archlinux.info&gt; (2014) and Abel McClendon &lt;hcmmac@hosscomm.com&gt; (2014)</p>
<p>for the <b>Mate Documentation Team.</b></p> <h2>See Also</h2>
<p>The full documentation for <b>mate-terminal</b> is maintained as a Texinfo manual.</p>
<p>If the <b>info</b> and <b>mate-terminal</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info mate-terminal</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
<p>More <b>MATE Terminal</b> documentation can be found from the <b>Help</b> menu, or by pressing the <b>F1</b> key.</p>
<p>Further information may also be available at: <b>http://wiki.mate-desktop.org/docs</b></p>
