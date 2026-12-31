---

title: "plink(1)"
name: "plink"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plink/"
description: "plink – PuTTY link, command line network connection tool"
---

<p><b>plink</b> - PuTTY link, command line network connection tool</p> <h2>SYNOPSIS</h2>
<pre><code>plink [options] [user@]host [command]</code></pre><h2>DESCRIPTION</h2>
<p><b>plink</b> is a network connection tool supporting several protocols.</p> <h2>OPTIONS</h2>
<p>The command-line options supported by <b>plink</b> are:</p>
<dl> 
<dt><b>-V</b></dt> 
<dd>Show version information and exit.</dd> 
<dt><b>-pgpfp</b></dt> 
<dd>Display the fingerprints of the PuTTY PGP Master Keys and exit, to aid in verifying new files released by the PuTTY team.</dd> 
<dt><b>-v</b></dt> 
<dd>Show verbose messages.</dd> 
<dt><b>-load</b> <i>session</i></dt> 
<dd>Load settings from saved session.</dd> 
<dt><b>-ssh</b></dt> 
<dd>Force use of SSH protocol (default).</dd> 
<dt><b>-telnet</b></dt> 
<dd>Force use of Telnet protocol.</dd> 
<dt><b>-rlogin</b></dt> 
<dd>Force use of rlogin protocol.</dd> 
<dt><b>-raw</b></dt> 
<dd>Force raw mode.</dd> 
<dt><b>-serial</b></dt> 
<dd>Force serial mode.</dd> 
<dt><b>-ssh-connection</b></dt> 
<dd>Force use of the `bare <b>ssh-connection</b>' protocol. This is only likely to be useful when connecting to a <b>psusan</b>(<i>1</i>) server, most likely with an absolute path to a Unix-domain socket in place of <i>host</i>.</dd> 
<dt><b>-proxycmd</b> <i>command</i></dt> 
<dd>Instead of making a TCP connection, use <i>command</i> as a proxy; network traffic will be redirected to the standard input and output of <i>command</i>. <i>command</i> must be a single word, so is likely to need quoting by the shell.</dd>
</dl> <p>The special strings <b>%host</b> and <b>%port</b> in <i>command</i> will be replaced by the hostname and port number you want to connect to; to get a literal <b>%</b> sign, enter <b>%%</b>.</p>
<p>Backslash escapes are also supported, such as sequences like <b>\n</b> being replaced by a literal newline; to get a literal backslash, enter <b>\\</b>. (Further escaping may be required by the shell.)</p>
<p>(See the main PuTTY manual for full details of the supported <b>%</b>- and backslash-delimited tokens, although most of them are probably not very useful in this context.)</p> <dl> 
<dt><b>-preconnectcommand</b> <i>command</i></dt> 
<dd>Specify an external command to run just before making the main network connection. The syntax of <i>command</i> is similar to that for <b>-proxycmd</b>.</dd> 
<dt><b>-P</b> <i>port</i></dt> 
<dd>Connect to port <i>port</i>.</dd> 
<dt><b>-l</b> <i>user</i></dt> 
<dd>Set remote username to <i>user</i>.</dd> 
<dt><b>-m</b> <i>path</i></dt> 
<dd>Read remote command(s) from local file <i>path</i>.</dd> 
<dt><b>-batch</b></dt> 
<dd>Disable interactive prompts.</dd> 
<dt><b>-sanitise-stderr</b></dt> 
 
<dt><b>-sanitise-stdout</b></dt> 
 
<dt><b>-no-sanitise-stderr</b></dt> 
 
<dt><b>-no-sanitise-stdout</b></dt> 
<dd>By default, Plink can choose to filter control characters if that seems appropriate, to prevent remote processes sending confusing escape sequences. These options override Plink's default behaviour to enable or disabling such filtering on the standard error and standard output channels.</dd> 
<dt><b>-pwfile</b> <i>filename</i></dt> 
<dd>Open the specified file, and use the first line of text read from it as the remote password.</dd> 
<dt><b>-pw</b> <i>password</i></dt> 
<dd>Set remote password to <i>password</i>. <i>CAUTION:</i> this will likely make the password visible to other users of the local machine (via commands such as `<b>ps</b>' or `<b>w</b>'). Use <b>-pwfile</b> instead.</dd> 
<dt><b>-L</b> <b>[</b><i>srcaddr</i><b>:]</b><i>srcport</i><b>:</b><i>desthost</i><b>:</b><i>destport</i></dt> 
<dd>Set up a local port forwarding: listen on <i>srcport</i> (or <i>srcaddr</i>:<i>srcport</i> if specified), and forward any connections over the SSH connection to the destination address <i>desthost</i>:<i>destport</i>. Only works in SSH.</dd> 
<dt><b>-R</b> <b>[</b><i>srcaddr</i><b>:]</b><i>srcport</i><b>:</b><i>desthost</i><b>:</b><i>destport</i></dt> 
<dd>Set up a remote port forwarding: ask the SSH server to listen on <i>srcport</i> (or <i>srcaddr</i>:<i>srcport</i> if specified), and to forward any connections back over the SSH connection where the client will pass them on to the destination address <i>desthost</i>:<i>destport</i>. Only works in SSH.</dd> 
<dt><b>-D</b> [<i>srcaddr</i>:]<i>srcport</i></dt> 
<dd>Set up dynamic port forwarding. The client listens on <i>srcport</i> (or <i>srcaddr</i>:<i>srcport</i> if specified), and implements a SOCKS server. So you can point SOCKS-aware applications at this port and they will automatically use the SSH connection to tunnel all their connections. Only works in SSH.</dd> 
<dt><b>-X</b></dt> 
<dd>Enable X11 forwarding.</dd> 
<dt><b>-x</b></dt> 
<dd>Disable X11 forwarding (default).</dd> 
<dt><b>-A</b></dt> 
<dd>Enable agent forwarding.</dd> 
<dt><b>-a</b></dt> 
<dd>Disable agent forwarding (default).</dd> 
<dt><b>-t</b></dt> 
<dd>Enable pty allocation (default if a command is NOT specified).</dd> 
<dt><b>-T</b></dt> 
<dd>Disable pty allocation (default if a command is specified).</dd> 
<dt><b>-1</b></dt> 
<dd>Force use of SSH protocol version 1.</dd> 
<dt><b>-2</b></dt> 
<dd>Force use of SSH protocol version 2.</dd> 
<dt><b>-4</b>, <b>-6</b></dt> 
<dd>Force use of IPv4 or IPv6 for network connections.</dd> 
<dt><b>-C</b></dt> 
<dd>Enable SSH compression.</dd> 
<dt><b>-i</b> <i>keyfile</i></dt> 
<dd>Private key file for user authentication. For SSH-2 keys, this key file must be in PuTTY's PPK format, not OpenSSH's format or anyone else's.</dd>
</dl> <p>If you are using an authentication agent, you can also specify a <i>public</i> key here (in RFC 4716 or OpenSSH format), to identify which of the agent's keys to use.</p> <dl> 
<dt><b>-noagent</b></dt> 
<dd>Don't try to use an authentication agent for local authentication. (This doesn't affect agent forwarding.)</dd> 
<dt><b>-agent</b></dt> 
<dd>Allow use of an authentication agent. (This option is only necessary to override a setting in a saved session.)</dd> 
<dt><b>-no-trivial-auth</b></dt> 
<dd>Disconnect from any SSH server which accepts authentication without ever having asked for any kind of password or signature or token. (You might want to enable this for a server you always expect to challenge you, for instance to ensure you don't accidentally type your key file's passphrase into a compromised server spoofing Plink's passphrase prompt.)</dd> 
<dt><b>-noshare</b></dt> 
<dd>Don't test and try to share an existing connection, always make a new connection.</dd> 
<dt><b>-share</b></dt> 
<dd>Test and try to share an existing connection.</dd> 
<dt><b>-hostkey</b> <i>key</i></dt> 
<dd>Specify an acceptable host public key. This option may be specified multiple times; each key can be either a fingerprint (<b>SHA256:AbCdE...</b>, <b>99:aa:bb:...</b>, etc) or a base64-encoded blob in OpenSSH's one-line format.</dd>
</dl> <p>Specifying this option overrides automated host key management; <i>only</i> the key(s) specified on the command-line will be accepted (unless a saved session also overrides host keys, in which case those will be added to), and the host key cache will not be written.</p> <dl> 
<dt><b>-s</b></dt> 
<dd>Remote command is SSH subsystem (SSH-2 only).</dd> 
<dt><b>-N</b></dt> 
<dd>Don't start a remote command or shell at all (SSH-2 only).</dd> 
<dt><b>-nc</b> <i>host</i>:<i>port</i></dt> 
<dd>Make a remote network connection from the server instead of starting a shell or command.</dd> 
<dt><b>-sercfg</b> <i>configuration-string</i></dt> 
<dd>Specify the configuration parameters for the serial port, in <b>-serial</b> mode. <i>configuration-string</i> should be a comma-separated list of configuration parameters as follows:</dd>
</dl> <dl> 
<dt><b>•</b></dt> 
<dd>Any single digit from 5 to 9 sets the number of data bits.</dd> 
<dt><b>•</b></dt> 
<dd>`<b>1</b>', `<b>1.5</b>' or `<b>2</b>' sets the number of stop bits.</dd> 
<dt><b>•</b></dt> 
<dd>Any other numeric string is interpreted as a baud rate.</dd> 
<dt><b>•</b></dt> 
<dd>A single lower-case letter specifies the parity: `<b>n</b>' for none, `<b>o</b>' for odd, `<b>e</b>' for even, `<b>m</b>' for mark and `<b>s</b>' for space.</dd> 
<dt><b>•</b></dt> 
<dd>A single upper-case letter specifies the flow control: `<b>N</b>' for none, `<b>X</b>' for XON/XOFF, `<b>R</b>' for RTS/CTS and `<b>D</b>' for DSR/DTR.</dd>
</dl> <dl> 
<dt><b>-sshlog</b> <i>logfile</i></dt> 
 
<dt><b>-sshrawlog</b> <i>logfile</i></dt> 
<dd>For SSH connections, these options make <b>plink</b> log protocol details to a file. (Some of these may be sensitive, although by default an effort is made to suppress obvious passwords.)</dd>
</dl> <p><b>-sshlog</b> logs decoded SSH packets and other events (those that <b>-v</b> would print). <b>-sshrawlog</b> additionally logs the raw encrypted packet data.</p> <dl> 
<dt><b>-logoverwrite</b></dt> 
<dd>If Plink is configured to write to a log file that already exists, discard the existing file.</dd> 
<dt><b>-logappend</b></dt> 
<dd>If Plink is configured to write to a log file that already exists, append new log data to the existing file.</dd> 
<dt><b>-shareexists</b></dt> 
<dd>Instead of making a new connection, test for the presence of an existing connection that can be shared. The desired session can be specified in any of the usual ways.</dd>
</dl> <p>Returns immediately with a zero exit status if a suitable `upstream' exists, nonzero otherwise.</p> <h2>MORE INFORMATION</h2>
<p>For more information on plink, it's probably best to go and look at the manual on the PuTTY web page:</p>
<p><b>https://www.chiark.greenend.org.uk/~sgtatham/putty/</b></p> <h2>BUGS</h2>
<p>This man page isn't terribly complete. See the above web link for better documentation.</p>
