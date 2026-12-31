---

title: "gnome-terminal(1)"
name: "gnome-terminal"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-terminal/"
description: "gnome-terminal – A terminal emulator for GNOME"
---

<p>gnome-terminal – A terminal emulator for GNOME</p> <h2>SYNOPSIS</h2>
<pre><code>gnome-terminal [OPTION...] [-- PROGRAM [ARG...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>gnome-terminal</b> is a terminal emulator application for accessing a UNIX shell environment which can be used to run programs available on your system. It supports several profiles, multiple tabs and implements several keyboard shortcuts.</p> <h2>OPTIONS</h2>
<p><b>--help, -h</b></p>
<p>Show a brief overview of all the options.</p>
<p><b>--help-all</b></p>
<p>Show all the options in detail.</p>
<p><b>--help-gtk</b></p>
<p>Show all the GTK options.</p>
<p><b>--help-terminal</b></p>
<p>Show all the options to select between new terminal tabs or windows.</p>
<p><b>--help-terminal-options</b></p>
<p>Show all the options to change the attributes of terminals regardless of whether they are in separate tabs or windows.</p>
<p><b>--help-window-options</b></p>
<p>Show all the options to change the attributes of windows containing terminals.</p>
<p><b>--load-config=FILE</b></p>
<p>Restore the application to a previously saved state by loading it from a configuration file.</p>
<p><b>--preferences</b></p>
<p>Show the preferences window.</p>
<p><b>--print-environment, -p</b></p>
<p>Print the environment variables to interact with newly created terminals.</p>
<p><b>--quiet, -q</b></p>
<p>Suppress diagnostics.</p>
<p><b>--verbose, -v</b></p>
<p>Increase diagnostic verbosity.</p>
<p><b>--tab</b></p>
<p>Open a new tab containing a terminal in the last-opened window with the default profile.</p>
<p><b>--window</b></p>
<p>Open a new window with a tab containing a terminal with the default profile.</p>
<p><b>--command, -e COMMAND</b></p>
<p>Split the argument to this option into a program and arguments in the same way a shell would, and execute the resulting command-line inside the terminal.</p><p>This option is deprecated. Instead, use <b>--</b> to terminate the options, and put the program and arguments to execute after it: for example, instead of <b>gnome-terminal -e &quot;python3 -q&quot;</b>, prefer to use <b>gnome-terminal -- python3 -q</b>.</p>
<p>Note that the <i>COMMAND</i> is not run via a shell: it is split into words and executed as a program. If shell syntax is required, use the form <b>gnome-terminal -- sh -c '...'</b>.</p> <p><b>--execute PROGRAM [ARGS], -x PROGRAM [ARGS]</b></p>
<p>Stop parsing options at this point, and interpret all subsequent options as a program and arguments to execute inside the terminal.</p><p>This option is deprecated: use <b>--</b> instead. For example, instead of <b>gnome-terminal -x python3 -q</b>, prefer to use <b>gnome-terminal -- python3 -q</b>.</p> <p><b>--fd=FD</b></p>
<p>Forward file descriptor.</p>
<p><b>--profile=PROFILE-NAME</b></p>
<p>Use the given profile instead of the default profile.</p>
<p><b>--title, -t TITLE</b></p>
<p>Set the initial terminal title.</p>
<p><b>--wait</b></p>
<p>Wait until the terminal's child exits.</p>
<p><b>--working-directory=DIRNAME</b></p>
<p>Set the terminal's working directory.</p>
<p><b>--zoom=ZOOM</b></p>
<p>Set the terminal's zoom factor. 1.0 is normal size.</p>
<p><b>--active</b></p>
<p>Set the last specified tab as the active one in its window.</p>
<p><b>--full-screen</b></p>
<p>Full-screen the window.</p>
<p><b>--geometry=GEOMETRY</b></p>
<p>Set the window size as COLSxROWS+X+Y. For example, 80x24 or 80x24+200+200.</p>
<p><b>--hide-menubar</b></p>
<p>Turn off the menubar for the window.</p>
<p><b>--show-menubar</b></p>
<p>Turn on the menubar for the window.</p>
<p><b>--maximize</b></p>
<p>Maximize the window.</p>
<p><b>--role=ROLE</b></p>
<p>Set the X window role.</p>
<p><b>--class=CLASS</b></p>
<p>Program class as used by the window manager.</p>
<p><b>--display=DISPLAY</b></p>
<p>X display to use.</p>
<p><b>--g-fatal-warnings</b></p>
<p>Make all warnings fatal.</p>
<p><b>--gdk-debug=FLAGS</b></p>
<p>GDK debugging flags to set.</p>
<p><b>--gdk-no-debug=FLAGS</b></p>
<p>GDK debugging flags to unset.</p>
<p><b>--gtk-debug=FLAGS</b></p>
<p>GTK debugging flags to set.</p>
<p><b>--gtk-no-debug=FLAGS</b></p>
<p>GTK debugging flags to unset.</p>
<p><b>--gtk-module=MODULES</b></p>
<p>Load additional GTK modules.</p>
<p><b>--name=NAME</b></p>
<p>Program name as used by the window manager.</p> <h2>BUGS</h2>
<p>Please read <b>https://wiki.gnome.org/Apps/Terminal/ReportingBugs</b> on how to report bugs.</p> <h2>EXAMPLES</h2>
<p>To run a terminal containing an interactive Python prompt:</p>
 <pre>        gnome-terminal --title=Python -- python3 -q
      </pre> <p>To interpret shell syntax in a terminal, either write it in a separate shell script, or use sh -c:</p>
 <pre>        gnome-terminal -- sh -c 'if [ &quot;$(id -u)&quot; = 0 ]; then ...'
      </pre>  <h2>SEE ALSO</h2>
<p>For further information, visit the website <b>https://wiki.gnome.org/Apps/Terminal</b>. There's a list of frequently asked questions at <b>https://wiki.gnome.org/Apps/Terminal/FAQ</b>.</p>
