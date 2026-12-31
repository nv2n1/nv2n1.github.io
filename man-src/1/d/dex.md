---

title: "dex(1)"
name: "dex"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dex/"
description: "dex – DesktopEntry Execution"
---

<p>dex – DesktopEntry Execution</p> <h2>SYNOPSIS</h2>
<pre><code>dex [options] [DesktopEntryFile]...</code></pre><h2>DESCRIPTION</h2>
<p><b>dex</b>, DesktopEntry Execution, is a program to generate and execute DesktopEntry files of the Application type.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Show this help message and exit</dd> 
<dt><b>--action</b><i> ACTION</i></dt> 
<dd>Identifier of an &quot;additional application action&quot; to operate on. Also known as a quicklist/jumplist entry.</dd> 
<dt><b>-a<b>,</b><b> --autostart</b></b></dt> 
<dd>Autostart programs</dd> 
<dt><b>-c</b><i> PATH,<b></b></i><b><b> --create</b></b><i><b> PATH</b></i></dt> 
<dd>Create a DesktopEntry file for the program at the given path. An optional second argument is used to specify the filename of the created DesktopEntry file, or specify the filename - to print the file to stdout. By default a new file is created with the .desktop file extension.</dd> 
<dt><b>-d<b>,</b><b> --dry-run</b></b></dt> 
<dd>Dry run, don't execute any command</dd> 
<dt><b>-e</b><i> ENVIRONMENT,<b></b></i><b><b> --environment</b></b><i><b> ENVIRONMENT</b></i></dt> 
<dd>Specify the Desktop Environment an autostart should be performed for; works only in combination with --autostart</dd> 
<dt><b>-p</b><i> PROPERTY,<b></b></i><b><b> --property</b></b><i><b> PROPERTY</b></i></dt> 
<dd>Display DesktopEntry property value. Supported properties are: Type, Version, Name, NoDisplay, Hidden, OnlyShowIn, NotShowIn, TryExec, Exec, Path, Terminal, Actions, StartupNotify, StartupWMClass, URL. For ACTIONs, only Name and Exec are supported.</dd> 
<dt><b>-s</b><i> SEARCHPATHS,<b></b></i><b><b> --search-paths</b></b><i><b> SEARCHPATHS</b></i></dt> 
<dd>Colon separated list of paths to search for desktop files, overriding the default search list</dd> 
<dt><b>-t</b><i> DIRECTORY,<b></b></i><b><b> --target-directory</b></b><i><b> DIRECTORY</b></i></dt> 
<dd>Create files in target directory</dd> 
<dt><b>--term</b><i> TERM</i></dt> 
<dd>The terminal emulator that will be used to run the program if Terminal=true is set in the desktop file, defaults to x-terminal-emulator</dd> 
<dt><b>-w<b>,</b><b> --wait</b></b></dt> 
<dd>Block until the program exits</dd> 
<dt><b>--test</b></dt> 
<dd>Perform a self-test</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Verbose output</dd> 
<dt><b>-V<b>,</b><b> --version</b></b></dt> 
<dd>Display version information</dd>
</dl><h2>EXAMPLES</h2>
<p>Perform an autostart/execute all programs in the autostart folders.</p> <p><b>dex -a</b></p><p>Perform an autostart/execute all programs in the specified folders.</p> <p><b>dex -a -s /etc/xdg/autostart/:~/.config/autostart/</b></p><p>Preview the programs would be executed in a regular autostart.</p> <p><b>dex -ad</b></p><p>Preview the programs would be executed in a GNOME specific autostart.</p> <p><b>dex -ad -e GNOME</b></p><p>Preview the value of DesktopEntry property Name.</p> <p><b>dex -p Name htop.desktop</b></p><p>Create a DesktopEntry for a program in the current directory.</p> <p><b>dex -c /usr/bin/skype</b></p><p>Create a DesktopEntry for a programs in autostart directory.</p> <p><b>dex -t ~/.config/autostart -c /usr/bin/skype /usr/bin/nm-applet</b></p><p>Execute a single program from command line and enable verbose output.</p> <p><b>dex -v skype.desktop</b></p><p>Execute a single program (with Terminal=true in the desktop file) in gnome-terminal.</p> <p><b>dex --term gnome-terminal nvim.desktop</b></p><p>Execute a single program and block until it exits.</p> <p><b>dex --wait nvim.desktop</b></p><p>Execute a specifified application action.</p> <p><b>dex --action new-private-window firefox.desktop</b></p><h2>Author</h2>
<p>Jan Christoph Ebersbach, Johannes Löthberg</p>
