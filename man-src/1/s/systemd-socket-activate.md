---

title: "systemd-socket-activate(1)"
name: "systemd-socket-activate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-socket-activate/"
description: "systemd-socket-activate – Test socket activation of daemons"
---

<p>systemd-socket-activate – Test socket activation of daemons</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-socket-activate [OPTIONS...]
    COMMAND [ARGS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-socket-activate</b> may be used to launch a socket-activated service program from the command line for testing purposes. It may also be used to launch individual instances of the service program per connection.</p>
<p>The daemon to launch and its options should be specified after options intended for <b>systemd-socket-activate</b>.</p>
<p>If the <b>--inetd</b> option is given, the socket file descriptor will be used as the standard input and output of the launched process. Otherwise, standard input and output will be inherited, and sockets will be passed through file descriptors 3 and higher. Sockets passed through <i>$LISTEN_FDS</i> to <b>systemd-socket-activate</b> will be passed through to the daemon, in the original positions. Other sockets specified with <b>--listen=</b> will use consecutive descriptors. By default, <b>systemd-socket-activate</b> listens on a stream socket, use <b>--datagram</b> and <b>--seqpacket</b> to listen on datagram or sequential packet sockets instead (see below).</p> <h2>OPTIONS</h2>
<p><b>-l </b><b></b><i>address</i>, <b>--listen=</b><b></b><i>address</i></p>
<p>Listen on this <i>address</i>. Takes a string like &quot;2000&quot; or &quot;127.0.0.1:2001&quot;.</p><p>Added in version 230.</p> <p><b>-a</b>, <b>--accept</b></p>
<p>Launch an instance of the service program for each connection and pass the connection socket. May not be combined with <b>--now</b>.</p><p>Added in version 230.</p> <p><b>-d</b>, <b>--datagram</b></p>
<p>Listen on a datagram socket (<b>SOCK_DGRAM</b>), instead of a stream socket (<b>SOCK_STREAM</b>). May not be combined with <b>--seqpacket</b>.</p><p>Added in version 230.</p> <p><b>--seqpacket</b></p>
<p>Listen on a sequential packet socket (<b>SOCK_SEQPACKET</b>), instead of a stream socket (<b>SOCK_STREAM</b>). May not be combined with <b>--datagram</b>.</p><p>Added in version 230.</p> <p><b>--inetd</b></p>
<p>Use the inetd protocol for passing file descriptors, i.e. as standard input and standard output, instead of the new-style protocol for passing file descriptors using <i>$LISTEN_FDS</i> (see above).</p><p>Added in version 230.</p> <p><b>-E </b><b></b><i>VAR</i><b>[=</b><i>VALUE</i>], <b>--setenv=</b><b></b><i>VAR</i><b>[=</b><i>VALUE</i>]</p>
<p>Add this variable to the environment of the launched process. If <i>VAR</i> is followed by &quot;=&quot;, assume that it is a variable–value pair. Otherwise, obtain the value from the environment of <b>systemd-socket-activate</b> itself.</p><p>Added in version 230.</p> <p><b>--fdname=</b><b></b><i>NAME</i><b>[:</b><i>NAME</i>...]</p>
<p>Specify names for the file descriptors passed. This is equivalent to setting <i>FileDescriptorName=</i> in socket unit files, and enables use of <b>sd_listen_fds_with_names</b>(3). Multiple entries may be specifies using separate options or by separating names with colons (&quot;:&quot;) in one option. In case more names are given than descriptors, superfluous ones will be ignored. In case less names are given than descriptors, the remaining file descriptors will be unnamed.</p><p>Added in version 230.</p> <p><b>--now</b></p>
<p>Start the service program instantly, instead of waiting for a connection on the socket(s). May not be combined with <b>--accept</b>.</p><p>Added in version 258.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><i>$LISTEN_FDS</i>, <i>$LISTEN_PID</i>, <i>$LISTEN_PIDFDID</i>, <i>$LISTEN_FDNAMES</i></p>
<p>See <b><a href="/docs/linux/man/3-sd_listen_fds/">sd_listen_fds</a></b>(3).</p><p>Added in version 230.</p> <p><i>$SYSTEMD_LOG_TARGET</i>, <i>$SYSTEMD_LOG_LEVEL</i>, <i>$SYSTEMD_LOG_TIME</i>, <i>$SYSTEMD_LOG_COLOR</i>, <i>$SYSTEMD_LOG_LOCATION</i></p>
<p>Same as in <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1).</p><p>Added in version 230.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Run an echo server on port 2000</b></p>
 <pre>$ systemd-socket-activate -l 2000 --inetd -a cat</pre> <p><b>Example 2. Run a socket-activated instance of <a href="/docs/linux/man/8-systemd-journal-gatewayd/">systemd-journal-gatewayd</a>(8)</b></p>
 <pre>$ systemd-socket-activate -l 19531 /usr/lib/systemd/systemd-journal-gatewayd</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd.socket</b>(5), <b>systemd.service</b>(5), <b><a href="/docs/linux/man/1-systemd-run/">systemd-run</a></b>(1), <b><a href="/docs/linux/man/3-sd_listen_fds/">sd_listen_fds</a></b>(3), <b>sd_listen_fds_with_names</b>(3), <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1)</p>
