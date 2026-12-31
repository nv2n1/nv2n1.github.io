---

title: "tilix(1)"
name: "tilix"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tilix/"
description: "tilix – Tiling GTK3 terminal emulator for GNOME"
---

<p><b>tilix</b> - Tiling GTK3 terminal emulator for GNOME</p> <h2>SYNOPSIS</h2>
<pre><code>tilix [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>tilix</b> is an advanced GTK3 tiling terminal emulator designed to adhere to GNOME Human Interface Guidelines.</p> <h2>OPTIONS</h2>
<p>The <b>tilix</b> application accepts the following command line parameters:</p>
<dl> 
<dt><b>-h --help</b></dt> 
<dd>Show help options.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Show the version of Tilix as well as the versions of dependent components.</dd> 
<dt><b>-w --working-directory=DIRECTORY</b></dt> 
<dd>Set the working directory of the terminal.</dd> 
<dt><b>-p --profile=PROFILE_NAME</b></dt> 
<dd>Set the starting profile using the name of one of the existing profiles. If it matches none of those, the default profile will be used.</dd> 
<dt><b>-t --title=TITLE</b></dt> 
<dd>Set the title of the new terminal.</dd> 
<dt><b>-s --session=SESSION_NAME</b></dt> 
<dd>Specify a previously saved session to re-load the layout and layout options from. This will not restore the terminal to where it was left off, rather new terminals are created.</dd> 
<dt><b>-a --action=ACTION_NAME</b></dt> 
<dd>Perform one of the following actions in the current Tilix instance:</dd>
<dd><b>session-add-right</b> Add a new terminal rightwards of the current one.</dd> 
 
<dd><b>session-add-down</b> Add a new terminal below the current terminal.</dd> 
 
<dd><b>app-new-session</b> Create a new Tilix session within the current window.</dd> 
 
<dd><b>app-new-window</b> Create a new Tilix window.</dd></dl>
<dl> 
<dt><b>-e --command=COMMAND</b></dt> 
<dd>Execute all text after this parameter as a command, thus this parameter must be the last parameter.</dd> 
<dt><b>--maximize</b></dt> 
<dd>Maximize the terminal window.</dd> 
<dt><b>--minimize</b></dt> 
<dd>Minimize the terminal window.</dd> 
<dt><b>--full-screen</b></dt> 
<dd>Full-screen the terminal window.</dd> 
<dt><b>--focus-window</b></dt> 
<dd>Focus the existing window.</dd> 
<dt><b>--window-style=WINDOW_STYLE</b></dt> 
<dd>Override the preferred window style, the following styles are supported:</dd>
<dd><b>normal</b> Normal window look.</dd> 
 
<dd><b>disable-csd</b> Do not show client side decorations.</dd> 
 
<dd><b>disable-csd-hide-toolbar</b> Do not show client side decorations and toolbar.</dd> 
 
<dd><b>borderless</b> Do not show window borders.</dd></dl>
<dl> 
<dt><b>--new-process</b></dt> 
<dd>Start an additional Tilix instance as a new process. By default and as per GTK+ version 3 guidelines, Tilix maintains a single process that all windows belong to. This option forces Tilix to start as a separate process. This is not recommended and only intended for debugging purposes. Its use will prevent different Tilix windows from communicating with each other.</dd> 
<dt><b>--geometry=GEOMETRY</b></dt> 
<dd>Set the window size; for example: 80x24, or 80x24+200+200 (COLSxROWS+X+Y).</dd> 
<dt><b>-q --quake</b></dt> 
<dd>Open a window in Quake mode or toggle existing Quake mode window visibility.</dd> 
<dt><b>--preferences</b></dt> 
<dd>Show the Tilix preferences dialog directly.</dd> 
<dt><b>--display=DISPLAY</b></dt> 
<dd>Use the specified X display.</dd>
</dl> <h2>SEE ALSO</h2>
<p>None</p> <h2>BUGS</h2>
<p>See bugs at https://github.com/gnunn1/tilix/issues</p> <h2>AUTHOR</h2>
<p>Gerald Nunn and other contributors.</p>
