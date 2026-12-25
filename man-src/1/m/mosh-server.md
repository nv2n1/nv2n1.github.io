---

title: "mosh-server(1)"
name: "mosh-server"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mosh-server/"
description: "mosh-server – server-side helper for mosh"
---

<p>mosh-server – server-side helper for mosh</p> <h2>SYNOPSIS</h2>
<pre><code>mosh-server new [-s] [-v] [-i IP] [-p
    PORT[:PORT2]] [-c COLORS] [-- command...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mosh-server</b> is a helper program for the <b><a href="/docs/linux/man/1-mosh/">mosh</a>(1)</b> remote terminal application.</p>
<p><b>mosh-server</b> binds to a high UDP port and chooses an encryption key to protect the session. It prints both on standard output, detaches from the terminal, and waits for the <b>mosh-client</b> to establish a connection. It will exit if no client has contacted it within 60 seconds.</p>
<p>By default, <b>mosh-server</b> binds to a port between 60000 and 61000 and executes the user's login shell.</p>
<p>On platforms with <b>utempter</b>, <b>mosh-server</b> maintains an entry in the <b><a href="/docs/linux/man/5-utmp/">utmp</a>(5)</b> file to indicate its process ID, whether the session is connected, and the client's current IP address.</p>
<p><b>mosh-server</b> exits when the client terminates the connection.</p>
 <h2>OPTIONS</h2>
<p>The argument &quot;new&quot; must be first on the command line to use command-line options.</p>

<dl> 
<dt><b>-s</b></dt> 
<dd>bind to the local interface used for an incoming SSH connection, given in the <b>SSH_CONNECTION</b> environment variable (for multihomed hosts)  </dd> 
<dt><b>-v</b></dt> 
<dd>Print some debugging information even after detaching. More instances of this flag will result in more debugging information.  </dd> 
<dt><b>-i <i>IP</i></b></dt> 
<dd>IP address of the local interface to bind (for multihomed hosts)  </dd> 
<dt><b>-p <i>PORT</i>[:<i>PORT2</i>]</b></dt> 
<dd>UDP port number or port-range to bind. <b>-p 0</b> will let the operating system pick an available UDP port.  </dd> 
<dt><b>-c <i>COLORS</i></b></dt> 
<dd>Number of colors to advertise to applications through TERM (e.g. 8, 256)  </dd> 
<dt><b>-l <i>NAME=VALUE</i></b></dt> 
<dd>Locale-related environment variable to try as part of a fallback environment, if the startup environment does not specify a character set of UTF-8.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>These variables allow server-side configuration of Mosh's behavior. They may be set by administrators in system login/rc files, /etc/login.conf, or similar mechanisms, or users in their shell's login/rc files. <b>mosh-server</b> passes these variables to the login session and shell that it starts, but changing them there will have no effect.</p>

<dl> 
<dt><b>MOSH_SERVER_NETWORK_TMOUT</b></dt> 
<dd>If this variable is set to a positive integer number, it specifies how long (in seconds) <b>mosh-server</b> will wait to receive an update from the client before exiting. Since <b>mosh</b> is very useful for mobile clients with intermittent operation and connectivity, we suggest setting this variable to a high value, such as 604800 (one week) or 2592000 (30 days). Otherwise, <b>mosh-server</b> will wait indefinitely for a client to reappear. This variable is somewhat similar to the <b>TMOUT</b> variable found in many Bourne shells. However, it is not a login-session inactivity timeout; it only applies to network connectivity.  </dd> 
<dt><b>MOSH_SERVER_SIGNAL_TMOUT</b></dt> 
<dd>If this variable is set to a positive integer number, it specifies how long (in seconds) <b>mosh-server</b> will ignore SIGUSR1 while waiting to receive an update from the client. Otherwise, <b>SIGUSR1</b> will always terminate <b>mosh-server</b>. Users and administrators may implement scripts to clean up disconnected Mosh sessions. With this variable set, a user or administrator can issue  <pre>$ pkill -SIGUSR1 mosh-server</pre> <p>to kill disconnected sessions without killing connected login sessions.</p>  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ mosh-server
MOSH CONNECT 60001 UAkFedSsVJs2LfMeKyQB5g
mosh-server (mosh 1.1)
[...] (copyright notice omitted)
[mosh-server detached, pid = 20443]</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mosh/">mosh</a></b>(1), <b><a href="/docs/linux/man/1-mosh-client/">mosh-client</a></b>(1).</p>
<p>Project home page: <i>https://mosh.org</i></p>
 <h2>AUTHOR</h2>
<p>mosh was written by Keith Winstein &lt;mosh-devel@mit.edu&gt;.</p> <h2>BUGS</h2>
<p>Please report bugs to <i>mosh-devel@mit.edu</i>. Users may also subscribe to the <i>mosh-users@mit.edu</i> mailing list, at <br/> <i>http://mailman.mit.edu/mailman/listinfo/mosh-users</i></p>
