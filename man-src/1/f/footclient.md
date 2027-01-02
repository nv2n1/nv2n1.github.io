---
title: "footclient(1)"
name: "footclient"
section: "1"
letter: "f"
url: "/docs/linux/man/1-footclient/"
description: "footclient – start new terminals in a foot server"
---

<p>footclient – start new terminals in a foot server</p> <h2>SYNOPSIS</h2>
<p>footclient [OPTIONS] footclient [OPTIONS] &lt;command&gt; [COMMAND OPTIONS]</p><p>All trailing (non-option) arguments are treated as a command, and its arguments, to execute (instead of the default shell).</p><h2>DESCRIPTION</h2>
<p><b>footclient</b> is used together with <b>foot</b>(1) in <b>--server</b> mode.</p>
<p>Running it without arguments will open a new terminal window (hosted in the foot server), with your default shell. The exit code will be that of the terminal. I.e <b>footclient</b> does not exit until the terminal has terminated.</p> <h2>OPTIONS</h2>
<p><b>-t</b>,<b>--term</b>=<i>TERM</i></p>
<p>Value to set the environment variable <b>TERM</b> to (see <b>TERMINFO</b> and <b>ENVIRONMENT</b>). Default: <i>foot</i>.</p>
<p><b>-T</b>,<b>--title</b>=<i>TITLE</i></p>
<p>Initial window title. Default: <i>foot</i>.</p>
<p><b>-a</b>,<b>--app-id</b>=<i>ID</i></p>
<p>Value to set the <b>app-id</b> property on the Wayland window to. Default: <i>foot</i> (normal mode), or <i>footclient</i> (server mode).</p>
<p><b>toplevel-tag</b>=<i>TAG</i></p>
<p>Value to set the <b>toplevel-tag</b> property on the Wayland window to. The compositor can use this value for session management, window rules etc. Default: <i>not set</i></p>
<p><b>-w</b>,<b>--window-size-pixels</b>=<i>WIDTHxHEIGHT</i></p>
<p>Set initial window width and height, in pixels. Default: <i>700x500</i>.</p>
<p><b>-W</b>,<b>--window-size-chars</b>=<i>WIDTHxHEIGHT</i></p>
<p>Set initial window width and height, in characters. Default: <i>not set</i>.</p>
<p><b>-m</b>,<b>--maximized</b></p>
<p>Start in maximized mode. If both <b>--maximized</b> and <b>--fullscreen</b> are specified, the <i>last</i> one takes precedence.</p>
<p><b>-F</b>,<b>--fullscreen</b></p>
<p>Start in fullscreen mode. If both <b>--maximized</b> and <b>--fullscreen</b> are specified, the <i>last</i> one takes precedence.</p>
<p><b>-L</b>,<b>--login-shell</b></p>
<p>Start a login shell, by prepending a '-' to argv[0].</p>
<p><b>-D</b>,<b>--working-directory</b>=<i>DIR</i></p>
<p>Initial working directory for the client application. Default: <i>CWD of footclient</i>.</p>
<p><b>-s</b>,<b>--server-socket</b>=<i>PATH</i></p>
<p>Connect to <i>PATH</i> instead of <b>$XDG_RUNTIME_DIR/foot-$WAYLAND_DISPLAY.sock</b>.</p>
<p><b>-H</b>,<b>--hold</b></p>
<p>Remain open after child process exits.</p>
<p><b>-N</b>,<b>--no-wait</b></p>
<p>Detach the client process from the running terminal, exiting immediately.</p>
<p><b>-o</b>,<b>--override</b>=[<i>SECTION</i>.]<i>KEY</i>=<i>VALUE</i></p>
<p>Override an option set in the configuration file. If <i>SECTION</i> is not given, defaults to <i>main</i>.</p>
<p><b>-E</b>,<b>--client-environment</b></p>
<p>The child process in the new terminal instance will use footclient's environment, instead of the server's.</p><p>Environment variables listed in the <b>Variables set in the child</b> <b>process</b> section will be overwritten by the foot server. For example, the new terminal will use <b>TERM</b> from the configuration, not footclient's environment.</p> <p><b>-d</b>,<b>--log-level</b>={<b>info</b>,<b>warning</b>,<b>error</b>,<b>none</b>}</p>
<p>Log level, used both for log output on stderr as well as syslog. Default: <i>warning</i>.</p>
<p><b>-l</b>,<b>--log-colorize</b>=[{<b>never</b>,<b>always</b>,<b>auto</b>}]</p>
<p>Enables or disables colorization of log output on stderr.</p>
<p><b>-v</b>,<b>--version</b></p>
<p>Show the version number and quit</p>
<p><b>-e</b></p>
<p>Ignored; for compatibility with <b>xterm -e</b>. See <b>foot</b>(1) for more details.</p> <h2>EXIT STATUS</h2>
<p>Footclient will exit with code 220 if there is a failure in footclient itself (for example, the server socket does not exist).</p>
<p>If <b>-N</b>,<b>--no-wait</b> is used, footclient exits with code 0 as soon as the foot server has been instructed to open a new window.</p>
<p>If not, footclient may also exit with code 230. This indicates a failure in the foot server.</p>
<p>In all other cases the exit code is that of the client application (i.e. the shell).</p> <h2>TERMINFO</h2>
<p>Client applications use the terminfo identifier specified by the environment variable <b>TERM</b> (set by foot) to determine terminal capabilities.</p>
<p>Foot has two terminfo definitions: <b>foot</b> and <b>foot-direct</b>, with <b>foot</b> being the default.</p>
<p>The difference between the two is in the number of colors they describe; <b>foot</b> describes 256 colors and <b>foot-direct</b> 16.7 million colors (24-bit truecolor).</p>
<p>Note that using the <b>foot</b> terminfo does not limit the number of usable colors to 256; applications can still use 24-bit RGB colors. In fact, most applications work best with <b>foot</b> (including 24-bit colors)). Using <b>*-direct</b> terminfo entries has been known to crash some ncurses applications even.</p>
<p>There are however applications that need a <b>*-direct</b> terminfo entry for 24-bit support. Emacs is one such example.</p>
<p>While using either <b>foot</b> or <b>foot-direct</b> is strongly recommended, it is possible to use e.g. <b>xterm-256color</b> as well. This can be useful when remoting to a system where foot's terminfo entries cannot easily be installed.</p>
<p>Note that terminfo entries can be installed in the user's home directory. I.e. if you do not have root access, or if there is no distro package for foot's terminfo entries, you can install foot's terminfo entries manually, by copying <b>foot</b> and <b>foot-direct</b> to <b>~/.terminfo/f/</b>.</p> <h2>ENVIRONMENT</h2> <h3>Variables used by footclient</h3>
<p><b>XDG_RUNTIME_DIR</b></p>
<p>Used to construct the default <i>PATH</i> for the <b>--server-socket</b> option, when no explicit argument is given (see above).</p>
<p><b>WAYLAND_DISPLAY</b></p>
<p>Used to construct the default <i>PATH</i> for the <b>--server-socket</b> option, when no explicit argument is given (see above).</p>
<p>If the socket at default <i>PATH</i> does not exist, <b>footclient</b> will fallback to the less specific path, with the following priority: <b>$XDG_RUNTIME_DIR/foot-$WAYLAND_DISPLAY.sock</b>, <b>$XDG_RUNTIME_DIR/foot.sock</b>, <b>/tmp/foot.sock</b>.</p> <h3>Variables set in the child process</h3>
<p><b>TERM</b></p>
<p>terminfo/termcap identifier. This is used by client applications to determine which capabilities a terminal supports. The value is set according to either the <b>--term</b> command-line option or the <b>term</b> config option in <b>foot.ini</b>(5).</p>
<p><b>COLORTERM</b></p>
<p>This variable is set to <b>truecolor</b>, to indicate to client applications that 24-bit RGB colors are supported.</p>
<p><b>PWD</b></p>
<p>Current working directory (at the time of launching foot)</p>
<p><b>SHELL</b></p>
<p>Set to the launched shell, if the shell is valid (it is listed in <b>/etc/shells</b>).</p>
<p>In addition to the variables listed above, custom environment variables may be defined in <b>foot.ini</b>(5).</p> <h3>Variables *unset* in the child process</h3>
<p><b>TERM_PROGRAM</b> <b>TERM_PROGRAM_VERSION</b></p>
<p>These environment variables are set by certain other terminal emulators. We unset them, to prevent applications from misdetecting foot.</p>
<p>In addition to the variables listed above, custom environment variables to unset may be defined in <b>foot.ini</b>(5).</p> <h2>Signals</h2>
<p>The following signals have special meaning in footclient:</p>

<ul> <li>SIGUSR1: switch to the dark color theme (<b>[colors-dark]</b>).</li> <li>SIGUSR2: switch to the light color theme (<b>[colors-light]</b>).</li>
</ul>
<p>When sending SIGUSR1/SIGUSR2 to a footclient instance, the theme is changed in that instance only. This is different from when you send SIGUSR1/SIGUSR2 to the server process, where all instances change the theme.</p>
<p>Note: for obvious reasons, this is not supported when footclient is started with <b>--no-wait</b>.</p> <h2>SEE ALSO</h2>
<p><b>foot</b>(1)</p>
