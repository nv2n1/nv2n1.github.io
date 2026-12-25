---

title: "mosh(1)"
name: "mosh"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mosh/"
description: "mosh – mobile shell with roaming and intelligent local echo"
---

<p>mosh – mobile shell with roaming and intelligent local echo</p> <h2>SYNOPSIS</h2>
<pre><code>mosh [options] [--] [user@]host [command...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mosh</b> (mobile shell) is a remote terminal application that supports intermittent connectivity, allows roaming, and provides speculative local echo and line editing of user keystrokes.</p>
<p>Compared with <b>ssh</b>, <b>mosh</b> is more robust — its connections stay up across sleeps and changes in the client's IP address — and more responsive, because the protocol is tolerant of packet loss and the client can echo most keystrokes immediately, without waiting for a network round-trip.</p>
<p><b>mosh</b> uses <b>ssh</b> to establish a connection to the remote host and authenticate with existing means (e.g., public-key authentication or a password). <b>mosh</b> executes the unprivileged <b>mosh-server</b> helper program on the server, then closes the SSH connection and starts the <b>mosh-client</b>, which establishes a long-lived datagram connection over UDP.</p>
<p>To improve responsiveness, <b>mosh</b> runs a predictive model of the server's behavior in the background, trying to guess the effect of each keystroke on the screen. It makes predictions for normal typing, backspace, and the left- and right-arrow keys. When it is confident, <b>mosh</b> displays the predictions without waiting for the server. The predictive model must prove itself anew on each row of the terminal and after each control character, so <b>mosh</b> avoids echoing passwords or non-echoing editor commands.</p>
<p>By default, <b>mosh</b> shows its predictions only on high-latency connections and to smooth out network glitches. (On longer-latency links, the predicted cells are underlined until confirmed by the server.) Occasional echo mistakes are corrected within a network round-trip and do not cause lasting effect.</p>
<p><b>mosh</b> does not support X forwarding or the non-interactive uses of SSH, including port forwarding or sshfs. <b>mosh</b> works through typical client-side network address translators but requires UDP to pass between client and server. By default, <b>mosh</b> uses the ports between 60000 and 61000, but allows the user to request a particular UDP port instead.</p>
<p>Currently, <b>mosh</b> has limited support for IPv6, dual-stack networks, and servers with multiple addresses. At session start, it will select a single IPv4 or IPv6 server address to connect to for the lifetime of the session.</p>
<p><b>mosh</b> will do its best to arrange a UTF-8 character set locale on the client and server. The client must have locale-related environment variables that specify UTF-8. <b>mosh</b> will pass these client variables to the <b>mosh-server</b> on its command line, but in most cases they will not need to be used. <b>mosh-server</b> first attempts to use its own locale-related environment variables, which come from the system default configuration (sometimes /etc/default/locale) or from having been passed over the SSH connection. But if these variables don't call for the use of UTF-8, <b>mosh-server</b> will apply the locale-related environment variables from the client and try again.</p>
 <h2>OPTIONS</h2>
<p>Options named <b> --experimental-*</b> are subject to change or removal in future versions of Mosh; their design or function is not yet final.</p>

<dl> 
<dt><b><i>command</i></b></dt> 
<dd>Command to run on remote host. By default, <b>mosh</b> executes a login shell.  </dd> 
<dt><b>--client=<i>PATH</i></b></dt> 
<dd>path to client helper on local machine (default: &quot;mosh-client&quot;)  </dd> 
<dt><b>--server=<i>COMMAND</i></b></dt> 
<dd>command to run server helper on remote machine (default: &quot;mosh-server&quot;) <p>The server helper is unprivileged and can be installed in the user's home directory.</p> <p>This option can be used to set environment variables for the server by using the <b><a href="/docs/linux/man/1-env/">env</a></b>(1) command to wrap the actual server command. See <b><a href="/docs/linux/man/1-mosh-server/">mosh-server</a></b>(1) for available environment variables.</p>  </dd> 
<dt><b>--ssh=<i>COMMAND</i></b></dt> 
<dd>OpenSSH command to remotely execute mosh-server on remote machine (default: &quot;ssh&quot;) <p>An alternate ssh port can be specified with, <i>e.g.</i>, --ssh=&quot;ssh -p 2222&quot;.</p>  </dd> 
<dt><b>--ssh-pty<i></i></b></dt> 
<dd><b>--no-ssh-pty<i></i></b> <i>Enable or disable ssh's use of a pty when connecting to a remote host.</i> <i>The default is enabled.</i>  </dd> 
<dt><b>--predict=<i>WHEN</i></b></dt> 
<dd>Controls use of speculative local echo. WHEN defaults to `adaptive' (show predictions on slower links and to smooth out network glitches) and can also be `always` or `never'. <p>The MOSH_PREDICTION_DISPLAY environment variable controls this setting permanently and can adopt the same three values.</p> <p>Even on `always', <b>mosh</b> will only show predictions when it is confident. This generally means a previous prediction on the same row of the terminal has been confirmed by the server, without any intervening control character keystrokes.</p>  </dd> 
<dt><b>-a</b></dt> 
<dd>Synonym for --predict=always  </dd> 
<dt><b>-n</b></dt> 
<dd>Synonym for --predict=never  </dd> 
<dt><b>--predict-overwrite<b></b></b></dt> 
<dd>When prediction is enabled, do not insert speculative local echo before existing text, but overwrite it instead. <p>The MOSH_PREDICTION_OVERWRITE environment variable also enables this if its value is 'yes'.</p>  </dd> 
<dt><b>-o</b></dt> 
<dd>Synonym for --predict-overwrite  </dd> 
<dt><b>--family=inet</b></dt> 
<dd>Only use IPv4 for the SSH connection and Mosh session.  </dd> 
<dt><b>--family=inet6</b></dt> 
<dd>Only use IPv6 for the SSH connection and Mosh session. This and the following modes require Perl's IO::Socket::IP or IO::Socket::INET6 modules.  </dd> 
<dt><b>--family=auto</b></dt> 
<dd>Autodetect IPv4 or IPv6 for hosts that only have addresses in a single family. Hosts with both IPv4 and IPv6 addresses will raise an error, and require re-invocation of <b>mosh</b> with another <b>--family</b> option.  </dd> 
<dt><b>--family=all</b></dt> 
<dd>Choose an address from all available IPv4 or IPv6 address, even for dual-stack hosts. This is the most convenient option, but requires dual-stack connectivity, and Mosh 1.2.5 or later on the server, when roaming with dual-stack servers.  </dd> 
<dt><b>--family=prefer-inet</b></dt> 
<dd>Similar to <b>--family=all</b>, but attempt connects to the IPv4 addresses first. This is the default.  </dd> 
<dt><b>--family=prefer-inet6</b></dt> 
<dd>Similar to <b>--family=all</b>, but attempt connects to the IPv6 addresses first.  </dd> 
<dt><b>-4</b></dt> 
<dd>Synonym for --family=inet  </dd> 
<dt><b>-6</b></dt> 
<dd>Synonym for --family=inet6  </dd> 
<dt><b>-p <i>PORT</i>[:<i>PORT2</i>], --port=<i>PORT</i>[:<i>PORT2</i>]</b></dt> 
<dd>Use a particular server-side UDP port or port range, for example, if this is the only port that is forwarded through a firewall to the server. With <b>-p 0</b>, the server will let the operating system pick an available UDP port. Otherwise, <b>mosh</b> will choose a port between 60000 and 61000. Please note that this option does not affect the server-side port used by SSH.  </dd> 
<dt><b>--bind-server={ssh|any|<i>IP</i>}</b></dt> 
<dd>Control the IP address that the <b>mosh-server</b> binds to. <p>The default is `ssh', in which case the server will reply from the IP address that the SSH connection came from (as found in the <b>SSH_CONNECTION</b> environment variable). This is useful for multihomed servers.</p> <p>With --bind-server=any, the server will reply on the default interface and will not bind to a particular IP address. This can be useful if the connection is made through <b>sslh</b> or another tool that makes the SSH connection appear to come from localhost.</p> <p>With --bind-server=<i>IP</i>, the server will attempt to bind to the specified IP address.</p>  </dd> 
<dt><b>--no-init</b></dt> 
<dd>Do not send the <b>smcup</b> initialization string and <b>rmcup</b> deinitialization string to the client's terminal. On many terminals this disables alternate screen mode.  </dd> 
<dt><b>--local</b></dt> 
<dd>Invoke <b>mosh-server</b> locally, without using <b>ssh</b>. This option requires the <b>host</b> argument to be a local, numeric IPv4/IPv6 address. This option is useful for testing.  </dd> 
<dt><b>--experimental-remote-ip={proxy|local|remote}</b></dt> 
<dd>Select the method used to discover the IP address that the <b>mosh-client</b> connects to. <p>The default is <b>proxy</b>, which uses SSH's <b>--ssh-proxy-command</b> option to generate and report the exact address that <b>ssh</b> uses to connect to the remote host. This option is generally the most compatible with hosts and other options configured in <b>ssh</b> configuration files. However, this may not work for some configurations, or for environments where a <b>ssh</b> bastion host forwards to a remote machine. It only works with <b>OpenSSH</b>.</p> <p>With <b>remote</b>, the server's <b>SSH_CONNECTION</b> environment variable will be used. This is useful for environments where <b>ssh</b> forwarding is used, or the <b>--ssh-proxy-command</b> option is used for other purposes.</p> <p>With <b>local</b>, Mosh resolves the hostname given on its command line, and uses that address for both <b>ssh</b> and Mosh connections. This option ignores any configuration in <b>ssh_config</b> for the same hostname.</p>  </dd>
</dl> <h2>ESCAPE SEQUENCES</h2>
<p>The default escape character used by Mosh is ASCII RS (decimal 30). This is typically typed as <b>Ctrl-^</b> or <b>Ctrl-Shift-6</b>, on US English keyboards. Users of non-English keyboards may find it difficult or impossible to type the default escape character, and may need to change the escape character. See the description of MOSH_ESCAPE_KEY, below. In this description, the configured escape character is represented as <b>Esc</b>.</p>
<p>There are two slightly different modes for escape sequences, depending whether the escape character is printable or not.</p>
<p>If the escape character is a printable character, it must be prefixed with a newline, similar to <b>OpenSSH</b>. To send the escape character itself, type it twice. If the escape character is set to <b>~</b>, <b>mosh</b> will behave much like <b>OpenSSH</b>.</p>
<p>If the escape character is a non-printable control character, no prefix is used and the escape character is recognized at any time. To send the escape character itself, type the escape character, then its corresponding ASCII character (for <b>Ctrl-^</b> you would type <b>^</b>, for <b>Ctrl-B</b> you would type <b>B</b>).</p>
<p>The escape sequence to shut down the connection is <b>Esc .</b>. The sequence <b>Esc Ctrl-Z</b> suspends the client. Any other sequence passes both characters through to the server.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>These variables are not actually interpreted by <b><a href="/docs/linux/man/1-mosh/">mosh</a></b>(1) itself, but are passed through to <b><a href="/docs/linux/man/1-mosh-server/">mosh-server</a></b>(1). They are described here for ease of use.</p>

<dl> 
<dt><b>MOSH_ESCAPE_KEY</b></dt> 
<dd>When set, this configures the escape character used for local commands. The escape character may be set to any ASCII character in the range 1-127. The variable must be set with a single literal ASCII character. Control characters are set with the actual ASCII control character, not with a printable representation such as &quot;^B&quot;.  </dd> 
<dt><b>MOSH_PREDICTION_DISPLAY</b></dt> 
<dd>Controls local echo as described above. The command-line flag overrides this variable.  </dd> 
<dt><b>MOSH_TITLE_NOPREFIX</b></dt> 
<dd>When set, inhibits prepending &quot;[mosh]&quot; to window title.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mosh-client/">mosh-client</a></b>(1), <b><a href="/docs/linux/man/1-mosh-server/">mosh-server</a></b>(1).</p>
<p>Project home page: <i>https://mosh.org</i></p>
 <h2>AUTHOR</h2>
<p>mosh was written by Keith Winstein &lt;mosh-devel@mit.edu&gt;.</p> <h2>BUGS</h2>
<p>Please report bugs to <i>mosh-devel@mit.edu</i>. Users may also subscribe to the <i>mosh-users@mit.edu</i> mailing list, at <br/> <i>http://mailman.mit.edu/mailman/listinfo/mosh-users</i></p>
