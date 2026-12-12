---

title: "gnome-terminal(1)"
name: "gnome-terminal"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-terminal/"
description: "gnome-terminal – A terminal emulator for GNOME"
---

<p> gnome-terminal &#8211; A terminal emulator for GNOME </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>gnome-terminal</code> [<i>OPTION</i>&#8230;] [&#8211; <i>PROGRAM</i> [<i>ARG</i>&#8230;]]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>gnome-terminal</code></p>
<dd>is a terminal emulator application for accessing a UNIX shell environment which can be used to run programs available on your system. It supports several profiles, multiple tabs and implements several keyboard shortcuts.</dd>
<h2>OPTIONS</h2>
<p> <code>--help, -h</code></p>
<dl>
<dd> Show a brief overview of all the options.</dd></dl>
<p> <code>--help-all</code></p>
<dl>
<dd> Show all the options in detail.</dd></dl>
<p> <code>--help-gtk</code></p>
<dl>
<dd> Show all the GTK options.</dd></dl>
<p> <code>--help-terminal</code></p>
<dl>
<dd> Show all the options to select between new terminal tabs or windows.</dd></dl>
<p> <code>--help-terminal-options</code></p>
<dl>
<dd> Show all the options to change the attributes of terminals regardless of whether they are in separate tabs or windows.</dd></dl>
<p> <code>--help-window-options</code></p>
<dl>
<dd> Show all the options to change the attributes of windows containing terminals.</dd></dl>
<p> <code>--load-config=FILE</code></p>
<dl>
<dd> Restore the application to a previously saved state by loading it from a configuration file.</dd></dl>
<p> <code>--preferences</code></p>
<dl>
<dd> Show the preferences window.</dd></dl>
<p> <code>--print-environment, -p</code></p>
<dl>
<dd> Print the environment variables to interact with newly created terminals.</dd></dl>
<p> <code>--quiet, -q</code></p>
<dl>
<dd> Suppress diagnostics.</dd></dl>
<p> <code>--verbose, -v</code></p>
<dl>
<dd> Increase diagnostic verbosity.</dd></dl>
<p> <code>--tab</code></p>
<dl>
<dd> Open a new tab containing a terminal in the last-opened window with the default profile.</dd></dl>
<p> <code>--window</code></p>
<dl>
<dd> Open a new window with a tab containing a terminal with the default profile.</dd></dl>
<p> <code>--command, -e=COMMAND</code></p>
<dl>
<dd> Split the argument to this option into a program and arguments in the same way a shell would, and execute the resulting command-line inside the terminal. </dd>
<p> This option is deprecated. Instead, use <code>&#8212;</code> to terminate the options, and put the program and arguments to execute after it: for example, instead of <code>gnome-terminal -e &quot;python3 -q&quot;</code>, prefer to use <code>gnome-terminal &#8212; python3 -q</code>. </p>
<p> Note that the <i>COMMAND</i> is not run via a shell: it is split into words and executed as a program. If shell syntax is required, use the form <code>gnome-terminal &#8212; sh -c &#8216;&#8230;&#8217;</code>.</dl>
<p> <code>--execute PROGRAM [ARGS], -x PROGRAM [ARGS]</code></p>
<dl>
<dd> Stop parsing options at this point, and interpret all subsequent options as a program and arguments to execute inside the terminal. </dd>
<p> This option is deprecated: use <code>&#8212;</code> instead. For example, instead of <code>gnome-terminal -x python3 -q</code>, prefer to use <code>gnome-terminal &#8212; python3 -q</code>.</dl>
<p> <code>--fd=FD</code></p>
<dl>
<dd> Forward file descriptor.</dd></dl>
<p> <code>--profile=PROFILE-NAME</code></p>
<dl>
<dd> Use the given profile instead of the default profile.</dd></dl>
<p> <code>--title, -t=TITLE</code></p>
<dl>
<dd> Set the initial terminal title.</dd></dl>
<p> <code>--wait</code></p>
<dl>
<dd> Wait until the terminal&#8217;s child exits.</dd></dl>
<p> <code>--working-directory=DIRNAME</code></p>
<dl>
<dd> Set the terminal&#8217;s working directory.</dd></dl>
<p> <code>--zoom=ZOOM</code></p>
<dl>
<dd> Set the terminal&#8217;s zoom factor. 1.0 is normal size.</dd></dl>
<p> <code>--active</code></p>
<dl>
<dd> Set the last specified tab as the active one in its window.</dd></dl>
<p> <code>--full-screen</code></p>
<dl>
<dd> Full-screen the window.</dd></dl>
<p> <code>--geometry=GEOMETRY</code></p>
<dl>
<dd> Set the window size as COLSxROWS+X+Y. For example, 80&#215;24 or 80&#215;24+200+200.</dd></dl>
<p> <code>--hide-menubar</code></p>
<dl>
<dd> Turn off the menubar for the window.</dd></dl>
<p> <code>--show-menubar</code></p>
<dl>
<dd> Turn on the menubar for the window.</dd></dl>
<p> <code>--maximize</code></p>
<dl>
<dd> Maximize the window.</dd></dl>
<p> <code>--role=ROLE</code></p>
<dl>
<dd> Set the X window role.</dd></dl>
<p> <code>--class=CLASS</code></p>
<dl>
<dd> Program class as used by the window manager.</dd></dl>
<p> <code>--display=DISPLAY</code></p>
<dl>
<dd> X display to use.</dd></dl>
<p> <code>--g-fatal-warnings</code></p>
<dl>
<dd> Make all warnings fatal.</dd></dl>
<p> <code>--gdk-debug=FLAGS</code></p>
<dl>
<dd> GDK debugging flags to set.</dd></dl>
<p> <code>--gdk-no-debug=FLAGS</code></p>
<dl>
<dd> GDK debugging flags to unset.</dd></dl>
<p> <code>--gtk-debug=FLAGS</code></p>
<dl>
<dd> GTK debugging flags to set.</dd></dl>
<p> <code>--gtk-no-debug=FLAGS</code></p>
<dl>
<dd> GTK debugging flags to unset.</dd></dl>
<p> <code>--gtk-module=MODULES</code></p>
<dl>
<dd> Load additional GTK modules.</dd></dl>
<p> <code>--name=NAME</code></p>
<dl>
<dd> Program name as used by the window manager.</dd></dl>
<h2>BUGS</h2>
<p> Please read m[blue]<code><a rel="nofollow" href="https://wiki.gnome.org/Apps/Terminal/ReportingBugs">https://wiki.gnome.org/Apps/Terminal/ReportingBugs</a></code>m[] on how to report bugs.</p>
<h2>EXAMPLES</h2>
<p> To run a terminal containing an interactive Python prompt: </p>
<dl>
<dd>
<pre>
        gnome-terminal --title=Python -- python3 -q
</pre>
</dd></dl>
<p> To interpret shell syntax in a terminal, either write it in a separate shell script, or use sh -c: </p>
<dl>
<dd>
<pre><code>
gnome - terminal-- sh - c 'if [ "$(id -u)" = 0 ]; then ...'
</code></pre>
</dd></dl>
<h2>SEE ALSO</h2>
<p> For further information, visit the website m[blue]<code><a rel="nofollow" href="https://wiki.gnome.org/Apps/Terminal">https://wiki.gnome.org/Apps/Terminal</a></code>m[]. There&#8217;s a list of frequently asked questions at m[blue]<code><a rel="nofollow" href="https://wiki.gnome.org/Apps/Terminal/FAQ">https://wiki.gnome.org/Apps/Terminal/FAQ</a></code>m[]. </p>
