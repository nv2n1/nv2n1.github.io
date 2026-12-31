---

title: "urxvtd(1)"
name: "urxvtd"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvtd/"
description: "urxvtd – urxvt terminal daemon"
---

<p>urxvtd – urxvt terminal daemon</p> <h2>SYNOPSIS</h2>
<p>urxvtd [-q|--quiet] [-o|--opendisplay] [-f|--fork] [-m|--mlock] [-e|--eval perlstring]</p><p>urxvtd -q -o -f # for .xsession use</p><h2>DESCRIPTION</h2>
<p>This manpage describes the urxvtd daemon, which is the same vt102 terminal emulator as urxvt, but runs as a daemon that can open multiple terminal windows within the same process.</p>
<p>You can run it from your X startup scripts, for example, although it is not dependent on a working DISPLAY and, in fact, can open windows on multiple X displays on the same time.</p>
<p>Advantages of running a urxvt daemon include faster creation time for terminal windows and a lot of saved memory.</p>
<p>The disadvantage is a possible impact on stability - if the main program crashes, all processes in the terminal windows are terminated. For example, as there is no way to cleanly react to abnormal connection closes, &quot;xkill&quot; and server resets/restarts will kill the <b>urxvtd</b> instance including all windows it has opened.</p> <h2>OPTIONS</h2>
<p><b>urxvtd</b> currently understands a few options only. Bundling of options is not yet supported.</p>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Normally, <b>urxvtd</b> outputs the message &quot;rxvt-unicode daemon listening on &lt;path&gt;&quot; after binding to its control socket. This option will suppress this message (errors and warnings will still be logged).</dd> 
<dt><b>-o</b>, <b>--opendisplay</b></dt> 
<dd>This forces <b>urxvtd</b> to open a connection to the current $DISPLAY and keep it open. <p>This is useful if you want to bind an instance of <b>urxvtd</b> to the lifetime of a specific display/server. If the server does a reset, <b>urxvtd</b> will be killed automatically.</p> </dd> 
<dt><b>-f</b>, <b>--fork</b></dt> 
<dd>This makes <b>urxvtd</b> fork after it has bound itself to its control socket.</dd> 
<dt><b>-m</b>, <b>--mlock</b></dt> 
<dd>This makes <b>urxvtd</b> call <b><a href="/docs/linux/man/2-mlockall/">mlockall</a></b>(2) on itself. This locks <b>urxvtd</b> in RAM and prevents it from being swapped out to disk, at the cost of consuming a lot more memory on most operating systems. <p>Note: In order to use this feature, your system administrator must have set your user's RLIMIT_MEMLOCK to a size greater than or equal to the size of the <b>urxvtd</b> binary (or to unlimited). See <i>/etc/security/limits.conf</i>.</p> <p>Note 2: There is a known bug in glibc (possibly fixed in 2.8 and later versions) where calloc returns non-zeroed memory when mlockall is in effect. If you experience crashes or other odd behaviour while using --mlock, try it without it.</p> </dd> 
<dt><b>-e</b>, <b>--eval</b> <i>perlstring</i></dt> 
<dd>Evaluate the given perl code after basic initialisation (requires perl support to be enabled when compiling <b>urxvtd</b>). <p>This can be used for example to configure the internal perl interpreter, which is shared between all terminal instances, or create additional listening sockets for additional protocols.</p> <p>The code is currently executed <i>before</i> creating the normal listening sockets: this might change in future versions.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>This is a useful invocation of <b>urxvtd</b> in a <i>.xsession</i>-style script:</p>

<pre>   urxvtd -q -f -o
</pre>
<p>This waits till the control socket is available, opens the current display and forks into the background. When you log-out, the server is reset and <b>urxvtd</b> is killed.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>RXVT_SOCKET</b></dt> 
<dd>Both <b>urxvtc</b> and <b>urxvtd</b> use the environment variable <i>RXVT_SOCKET</i> to create a listening socket and to contact the urxvtd, respectively. If the variable is missing then <i></i><i>$HOME</i><i>/.urxvt/urxvtd-</i><i>&lt;nodename&gt;</i><i></i> is used.</dd> 
<dt><b>LISTEN_PID</b>, <b>LISTEN_FDS</b>, <b>LISTEN_FDNAMES</b></dt> 
<dd>if these environment variables are set, urxvtd checks for a file descriptor passed by the service manager via systemd native interface. If one is provided, urxvtd uses it as its listening socket instead of creating one as specified above.</dd> 
<dt><b>DISPLAY</b></dt> 
<dd>Only used when the &quot;--opendisplay&quot; option is specified. Must contain a valid X display name.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-urxvt/">urxvt</a>(7), <a href="/docs/linux/man/1-urxvtc/">urxvtc</a>(1)</p>
