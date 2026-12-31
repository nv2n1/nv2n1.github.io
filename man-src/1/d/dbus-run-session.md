---

title: "dbus-run-session(1)"
name: "dbus-run-session"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbus-run-session/"
description: "dbus-run-session – start a process as a new D-Bus session"
---

<p>dbus-run-session – start a process as a new D-Bus session</p> <h2>SYNOPSIS</h2>
<p>dbus-run-session [--config-file FILENAME] [--dbus-daemon BINARY] [--] PROGRAM [ARGUMENTS...]</p><p>dbus-run-session --help</p><p>dbus-run-session --version</p><h2>DESCRIPTION</h2>
<p><b>dbus-run-session</b> is used to start a session bus instance of <b>dbus-daemon</b> from a shell script, and start a specified program in that session. The <b>dbus-daemon</b> will run for as long as the program does, after which it will terminate.</p>
<p>One use is to run a shell with its own <b>dbus-daemon</b> in a text-mode or SSH session, and have the <b>dbus-daemon</b> terminate automatically on leaving the sub-shell, like this:</p>
<p>dbus-run-session -- bash</p>
<p>or to replace the login shell altogether, by combining <b>dbus-run-session</b> with the <b>exec</b> builtin:</p>
<p>exec dbus-run-session -- bash</p>
<p>Another use is to run regression tests and similar things in an isolated D-Bus session, to avoid either interfering with the &quot;real&quot; D-Bus session or relying on there already being a D-Bus session active, for instance:</p>
<p>dbus-run-session -- make check</p>
<p>or (in <b><a href="/docs/linux/man/1-automake/">automake</a></b>(1)):</p>
 <pre>  AM_TESTS_ENVIRONMENT = export MY_DEBUG=all;
  LOG_COMPILER = dbus-run-session
  AM_LOG_FLAGS = --</pre> <h2>OPTIONS</h2>
<p><b>--config-file=</b><i>FILENAME</i>, <b>--config-file</b> <i>FILENAME</i></p>
<p>Pass <b>--config-file=</b><i>FILENAME</i> to the bus daemon, instead of passing it the <b>--session</b> argument. See <b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1).</p>
<p><b>--dbus-daemon=</b><i>BINARY</i>, <b>--dbus-daemon</b> <i>BINARY</i></p>
<p>Run <i>BINARY</i> as <b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1), instead of searching the <b>PATH</b> in the usual way for an executable called <b>dbus-daemon</b>.</p>
<p><b>--help</b></p>
<p>Print usage information and exit.</p>
<p><b>--version</b></p>
<p>Print the version of dbus-run-session and exit.</p> <h2>EXIT STATUS</h2>
<p><b>dbus-run-session</b> exits with the exit status of <i>PROGRAM</i>, 0 if the <b>--help</b> or <b>--version</b> options were used, 127 on an error within <b>dbus-run-session</b> itself, or 128+<i>n</i> if the <i>PROGRAM</i> was killed by signal <i>n</i>.</p> <h2>ENVIRONMENT</h2>
<p><b>PATH</b> is searched to find <i>PROGRAM</i>, and (if the --dbus-daemon option is not used or its argument does not contain a <b>/</b> character) to find <b>dbus-daemon</b>.</p>
<p>The session bus' address is made available to <i>PROGRAM</i> in the environment variable <b>DBUS_SESSION_BUS_ADDRESS</b>.</p>
<p>The variables <b>DBUS_SESSION_BUS_PID</b>, <b>DBUS_SESSION_BUS_WINDOWID</b>, <b>DBUS_STARTER_BUS_TYPE</b> and <b>DBUS_STARTER_ADDRESS</b> are removed from the environment, if present.</p> <h2>BUGS</h2>
<p>Please send bug reports to the D-Bus mailing list or bug tracker, see <b>https://www.freedesktop.org/wiki/Software/dbus/</b></p> <h2>AUTHOR</h2>
<p>See <b>https://dbus.freedesktop.org/doc/AUTHORS</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1), <b><a href="/docs/linux/man/1-dbus-launch/">dbus-launch</a></b>(1)</p>
