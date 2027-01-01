---

title: "terminator(1)"
name: "terminator"
section: "1"
letter: "t"
url: "/docs/linux/man/1-terminator/"
description: "terminator – multiple GNOME terminals in one window"
---

<p>terminator – multiple GNOME terminals in one window</p> <h2>SYNOPSIS</h2>
<pre><code>terminator [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents <b>Terminator</b>, a terminal emulator application.</p>
<p><b>Terminator</b> is a program that allows users to set up flexible arrangements of GNOME terminals. It is aimed at those who normally arrange lots of terminals near each other, but don’t want to use a frame based window manager.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show the version of the Terminator installation.</p>
<p><b>-m</b>, <b>-M</b>, <b>--maximise</b>, <b>--maximize</b></p>
<p>Start with a maximised window.</p>
<p><b>-f</b>, <b>--fullscreen</b></p>
<p>Start with a fullscreen window.</p>
<p><b>-b</b>, <b>--borderless</b></p>
<p>Instruct the window manager not to render borders/decorations on the Terminator window (this works well with --maximise).</p>
<p><b>-H</b>, <b>--hidden</b></p>
<p>Hide the Terminator window by default. Its visibility can be toggled with the <b>hide_window</b> keyboard shortcut (Ctrl+Shift+Alt+A by default).</p>
<p><b>-T</b> <i>FORCEDTITLE</i>, <b>--title</b>=<i>FORCEDTITLE</i></p>
<p>Force the Terminator window to use a specific name rather than updating it dynamically based on the wishes of the child shell.</p>
<p><b>--geometry</b>=<i>GEOMETRY</i></p>
<p>Specify the preferred size and position of Terminator’s window; see <b><a href="/docs/linux/man/7-x/">X</a></b>(7).</p>
<p><b>-e</b> <i>COMMAND</i>, <b>--command</b>=<i>COMMAND</i></p>
<p>Run the specified command instead of the default shell or profile specified command.
<br/>
Note: if Terminator is launched as x-terminal-emulator -e behaves like -x, and the longform becomes --execute2=COMMAND.</p>
<p><b>-x</b> <i>COMMAND</i> [<i>ARGS</i>], <b>--execute</b>=<i>COMMAND</i> [<i>ARGS</i>]</p>
<p>Run <b>the rest of the command line</b> instead of the default shell or profile specified command.</p>
<p><b>--working-directory</b>=<i>DIR</i></p>
<p>Set the terminal’s working directory.</p>
<p><b>-g</b> <i>FILE</i>, <b>--config</b>=<i>FILE</i></p>
<p>Use the specified file for configuration.</p>
<p><b>-r</b> <i>ROLE</i>, <b>--role</b>=<i>ROLE</i></p>
<p>Set a custom WM_WINDOW_ROLE property on the window.</p>
<p><b>-l</b> <i>LAYOUT</i>, <b>--layout</b>=<i>LAYOUT</i></p>
<p>Start Terminator with a specific layout. The argument here is the name of a saved layout.</p>
<p><b>-s</b> <i>LAYOUT</i>, <b>--select-layout</b>=<i>LAYOUT</i></p>
<p>Open the layout launcher window instead of the normal terminal.</p>
<p><b>-p</b>, <b>--profile</b>=<i>PROFILE</i></p>
<p>Use a different profile as the default.</p>
<p><b>-i</b>, <b>--icon</b>=<i>FORCEDICON</i></p>
<p>Set a custom icon for the window (by file or name)</p>
<p><b>-u</b>, <b>--no-dbus</b></p>
<p>Disable DBus.</p>
<p><b>-d</b>, <b>--debug</b></p>
<p>Enable debugging output (please use this when reporting bugs). This can be specified twice to enable a built-in python debugging server.</p>
<p><b>--debug-classes</b>=<i>DEBUG_CLASSES</i></p>
<p>If this is specified as a comma separated list, debugging output will only be printed from the specified classes.</p>
<p><b>--debug-methods</b>=<i>DEBUG_METHODS</i></p>
<p>If this is specified as a comma separated list, debugging output will only be printed from the specified functions. If this is specified in addition to --debug-classes, only the intersection of the two lists will be displayed.</p>
<p><b>--new-tab</b></p>
<p>If this is specified and Terminator is already running, DBus will be used to spawn a new tab in the first Terminator window.</p>
<p><b>--toggle-visibility</b></p>
<p>If this is specified and Terminator is already running, DBus will be used to toggle Terminator window visibility. Usable under Wayland to replace hide keyboad shortcut.</p> <h2>KEYBINDINGS</h2>
<p>The following default keybindings can be used to control Terminator. Most of these keybindings can be changed in the Preferences.</p>
<p><b>F1</b></p>
<p>Launches the full HTML manual.</p> <h3>Creation &amp; Destruction</h3>
<p>The following items relate to creating and destroying terminals.</p>
<p><b>Ctrl+Shift+O</b></p>
<p>Split terminals H<i>o</i>rizontally.</p>
<p><b>Ctrl+Shift+E</b></p>
<p>Split terminals V<i>e</i>rtically.</p>
<p><b>Ctrl+Shift+T</b></p>
<p>Open new <i>t</i>ab.</p>
<p><b>Ctrl+Shift+I</b></p>
<p>Open a new window.
<br/>
(Note: unlike in previous releases, this window is part of the same Terminator process.)</p>
<p><b>Super+I</b></p>
<p>Spawn a new Terminator process.</p>
<p><b>Alt+L</b></p>
<p>Open <i>l</i>ayout launcher.</p>
<p><b>Ctrl+Shift+W</b></p>
<p>Close the current terminal.</p>
<p><b>Ctrl+Shift+Q</b></p>
<p>Close the current window.</p> <h3>Navigation</h3>
<p>The following items relate to moving between and around terminals.</p>
<p><b>Alt+Up</b></p>
<p>Move to the terminal <b>above</b> the current one.</p>
<p><b>Alt+Down</b></p>
<p>Move to the terminal <b>below</b> the current one.</p>
<p><b>Alt+Left</b></p>
<p>Move to the terminal <b>left of</b> the current one.</p>
<p><b>Alt+Right</b></p>
<p>Move to the terminal <b>right of</b> the current one.</p>
<p><b>Ctrl+PageDown</b></p>
<p>Move to next tab.</p>
<p><b>Ctrl+PageUp</b></p>
<p>Move to previous tab.</p>
<p><b>Ctrl+Shift+N</b> or <b>Ctrl+Tab</b></p>
<p>Move to the <i>n</i>ext terminal within the same tab.
</p>
<p><b>Ctrl+Shift+P</b> or <b>Ctrl+Shift+Tab</b></p>
<p>Move to the <i>p</i>revious terminal within the same tab.
</p> <h3>Organisation</h3>
<p>The following items relate to arranging and resizing terminals.</p>
<p><b>Ctrl+Shift+Right</b></p>
<p>Move parent dragbar <b>right</b>.</p>
<p><b>Ctrl+Shift+Left</b></p>
<p>Move parent dragbar <b>left</b>.</p>
<p><b>Ctrl+Shift+Up</b></p>
<p>Move parent dragbar <b>up</b>.</p>
<p><b>Ctrl+Shift+Down</b></p>
<p>Move parent dragbar <b>down</b>.</p>
<p><b>Super+R</b></p>
<p><i>R</i>otate terminals clockwise.</p>
<p><b>Super+Shift+R</b></p>
<p><i>R</i>otate terminals counter-clockwise.</p>
<p><b>Ctrl+Shift+PageDown</b></p>
<p>Swap tab position with next tab.</p>
<p><b>Ctrl+Shift+PageUp</b></p>
<p>Swap tab position with previous tab.</p>
<p><b>Drag and Drop</b></p>
<p>The layout can be modified by moving terminals with Drag and Drop. To start dragging a terminal, click and hold on its titlebar. Alternatively, hold down <b>Ctrl</b>, click and hold the <b>right</b> mouse button. Then, <b>**release Ctrl**</b>. You can now drag the terminal to the point in the layout you would like it to be. The zone where the terminal would be inserted will be highlighted.</p> <h3>Focus</h3>
<p>The following items relate to helping to focus on a specific terminal.</p>
<p><b>F11</b></p>
<p>Toggle window to fullscreen.</p>
<p><b>Ctrl+Shift+X</b></p>
<p>Toggle between showing all terminals and only showing the current one (maximise).</p>
<p><b>Ctrl+Shift+Z</b></p>
<p>Toggle between showing all terminals and only showing a scaled version of the current one (zoom).</p>
<p><b>Ctrl+Shift+Alt+A</b></p>
<p>Hide the initial window. Note that this is a X11 global binding, and can only be bound once. On Wayland use window manager keyboard shortcuts to call <b>terminator --toggle-visibility</b>.</p> <h3>Grouping &amp; Broadcasting</h3>
<p>The following items relate to grouping and broadcasting.</p>
<p><b>Super+T</b></p>
<p>Group all terminals in the current tab so that any input sent to one of them goes to all of them.</p>
<p><b>Super+Shift+T</b></p>
<p>Remove grouping from all terminals in the current tab.</p>
<p><b>Super+G</b></p>
<p>Group all terminals so that any input sent to one of them goes to all of them.</p>
<p><b>Super+Shift+G</b></p>
<p>Remove grouping from all terminals.</p>
<p><b>Alt+A</b></p>
<p>Broadcast to <i>a</i>ll terminals.</p>
<p><b>Alt+G</b></p>
<p>Broadcast to <i>g</i>rouped terminals.</p>
<p><b>Alt+O</b></p>
<p>Broadcast <i>o</i>ff.</p> <h3>Miscellaneous</h3>
<p>The following items relate to miscellaneous terminal related functions.</p>
<p><b>Ctrl+Shift+C</b></p>
<p>Copy selected text to clipboard.</p>
<p><b>Ctrl+Shift+V</b></p>
<p>Paste clipboard text.</p>
<p><b>Ctrl+Shift+S</b></p>
<p>Toggle <i>s</i>crollbar.</p>
<p><b>Ctrl+Shift+F</b></p>
<p>Search within terminal scrollback.</p>
<p><b>Ctrl+Shift+R</b></p>
<p>Reset terminal state.</p>
<p><b>Ctrl+Shift+G</b></p>
<p>Reset terminal state and clear window.</p>
<p><b>Ctrl+Plus (+)</b></p>
<p>Increase font size.
<br/>
Note: this may require you to press shift, depending on your keyboard.</p>
<p><b>Ctrl+Minus (-)</b></p>
<p>Decrease font size.
<br/>
Note: this may require you to press shift, depending on your keyboard.</p>
<p><b>Ctrl+Zero (0)</b></p>
<p>Restore font size to original setting.</p>
<p><b>Ctrl+Alt+W</b></p>
<p>Rename window title.</p>
<p><b>Ctrl+Alt+A</b></p>
<p>Rename tab title.</p>
<p><b>Ctrl+Alt+X</b></p>
<p>Rename terminal title.</p>
<p><b>Super+1</b></p>
<p>Insert terminal number, i.e. 1 to 12.</p>
<p><b>Super+0</b></p>
<p>Insert padded terminal number, i.e. 01 to 12.</p> <h2>AUTHORS</h2>
<p>Terminator was written by Chris Jones &lt;cmsj@tenshu.net&gt; and others.</p>
<p>This manual page was written by Chris Jones &lt;cmsj@tenshu.net&gt; and others.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-terminator_config/">terminator_config</a></b>(5)</p>
