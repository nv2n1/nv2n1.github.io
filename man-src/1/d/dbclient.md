---

title: "dbclient(1)"
name: "dbclient"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbclient/"
description: "dbclient – lightweight SSH client"
---

<p><code>dbclient</code> – lightweight SSH client</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dbclient</code></td> <td>[<var>flag arguments</var>] [<code>-p</code> <var>port</var>] [<code>-i</code> <var>id</var>] [<code>-L</code> <var>l:h:p</var>] [<code>-R</code> <var>l:h:p</var>] [<code>-l</code> <var>user</var>] <var>host</var> [<var>more flags</var>] [<var>command</var>]</td> </tr>
</table><table> <tr> <td><code>dbclient</code></td> <td>[<var>args</var>] <var>[user1]@host1[^port1],[user2]@host2[^port2],...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dbclient</code> is the client part of Dropbear SSH</p> <h2>OPTIONS</h2>
<dl> 
<dt><var>command</var></dt> 
<dd>A command to run on the remote host. This will normally be run by the remote host using the user's shell. The command begins at the first hyphen argument after the host argument. If no command is specified an interactive terminal will be opened (see <code>-t</code> and <code>-T</code>).</dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>Connect to <var>port</var> on the remote host. Alternatively a port can be specified as <var>hostname</var>^<var>port</var>. Default is 22.</dd> 
<dt><code>-i</code> <var>idfile</var></dt> 
<dd>Identity file. Read the identity key from file <var>idfile</var> (multiple allowed). This file is created with <a href="/docs/linux/man/1-dropbearkey/">dropbearkey</a>(1) or converted from OpenSSH with <a href="/docs/linux/man/1-dropbearconvert/">dropbearconvert</a>(1). The default path ~/.ssh/id_dropbear is used.</dd> 
<dt><code>-L</code> <var>[listenaddress]:listenport:host:port</var></dt> 
<dd>Local port forwarding. Forward <var>listenport</var> on the local host through the SSH connection to <var>port</var> on <var>host</var>.</dd> 
<dt><code>-R</code> <var>[listenaddress]:listenport:host:port</var></dt> 
<dd>Remote port forwarding. Forward <var>listenport</var> on the remote host through the SSH connection to <var>port</var> on <var>host</var>.</dd> 
<dt><code>-l</code> <var>user</var></dt> 
<dd>Username. Login as <var>user</var> on the remote host. An alternative is to specify <var>user</var>@<var>host</var>.</dd> 
<dt><code>-t</code></dt> 
<dd>Allocate a PTY. This is the default when no command is given, it gives a full interactive remote session. The main effect is that keystrokes are sent remotely immediately as opposed to local line-based editing.</dd> 
<dt><code>-T</code></dt> 
<dd>Don't allocate a PTY. This is the default when a command is given. See <code>-t</code>.</dd> 
<dt><code>-N</code></dt> 
<dd>Don't request a remote shell or run any commands. Any command arguments are ignored.</dd> 
<dt><code>-f</code></dt> 
<dd>Fork into the background after authentication. A command argument (or <code>-N</code>) is required. This is useful when using password authentication.</dd> 
<dt><code>-g</code></dt> 
<dd>Allow non-local hosts to connect to forwarded ports. Applies to <code>-L</code> and <code>-R</code> forwarded ports, though remote connections to <code>-R</code> forwarded ports may be limited by the ssh server.</dd> 
<dt><code>-y</code></dt> 
<dd>Always accept hostkeys if they are unknown. If a hostkey mismatch occurs the connection will abort as normal. If specified a second time no host key checking is performed at all, this is usually undesirable.</dd> 
<dt><code>-A</code></dt> 
<dd>Forward agent connections to the remote host. dbclient will use any OpenSSH-style agent program if available (<code>SSH_AUTH_SOCK</code> will be set) for public key authentication. Forwarding is only enabled if <code>-A</code> is specified. <p>Beware that a forwarded agent connection will allow the remote server to have the same authentication credentials as you have used locally. A compromised remote server could use that to log in to other servers.</p> <p>In many situations Dropbear's multi-hop mode is a better and more secure alternative to agent forwarding, avoiding having to trust the intermediate server.</p> <p>If the SSH agent program is set to prompt when a key is used, the <code>-o</code> <var>DisableTrivialAuth</var> option can prevent UI confusion.</p> </dd> 
<dt><code>-W</code> <var>windowsize</var></dt> 
<dd>Specify the per-channel receive window buffer size. Increasing this may improve network performance at the expense of memory use. Use -h to see the default buffer size.</dd> 
<dt><code>-K</code> <var>timeout_seconds</var></dt> 
<dd>Ensure that traffic is transmitted at a certain interval in seconds. This is useful for working around firewalls or routers that drop connections after a certain period of inactivity. The trade-off is that a session may be closed if there is a temporary lapse of network connectivity. A setting if 0 disables keepalives. If no response is received for 3 consecutive keepalives the connection will be closed.</dd> 
<dt><code>-I</code> <var>idle_timeout</var></dt> 
<dd>Disconnect the session if no traffic is transmitted or received for <var>idle_timeout</var> seconds.</dd> 
<dt><code>-z</code></dt> 
<dd>By default Dropbear will send network traffic with the <code>AF21</code> setting for QoS, letting network devices give it higher priority. Some devices may have problems with that, <code>-z</code> can be used to disable it.</dd> 
<dt><code>-J</code> <var>proxy_command</var> | <code>-J</code> <code>&amp;</code><var>fd</var></dt> 
<dd>Use the standard input/output of the program <var>proxy_command</var> rather than using a normal TCP connection. A hostname should be still be provided, as this is used for comparing saved hostkeys. This command will be executed as ‘<code>exec proxy_command ...</code>’ with the default shell. <p>The second form <code>&amp;</code><var>fd</var> will make dbclient use the numeric file descriptor as a socket. This can be used for more complex tunnelling scenarios. Example usage with socat is</p> <pre>socat EXEC:'dbclient -J &amp;38 ev',fdin=38,fdout=38 TCP4:host.example.com:22</pre> </dd> 
<dt><code>-B</code> <var>endhost:endport</var></dt> 
<dd>“Netcat-alike” mode, where Dropbear will connect to the given host, then create a forwarded connection to <var>endhost</var>. This will then be presented as dbclient's standard input/output.</dd> 
<dt><code>-c</code> <var>cipherlist</var></dt> 
<dd>Specify a comma separated list of ciphers to enable. Use <code>-c</code> <code>help</code> to list possibilities.</dd> 
<dt><code>-m</code> <var>MAClist</var></dt> 
<dd>Specify a comma separated list of authentication MACs to enable. Use <code>-m</code> <code>help</code> to list possibilities.</dd> 
<dt><code>-o</code> <var>option</var></dt> 
<dd>Can be used to give options in the format used by OpenSSH config file. This is useful for specifying options for which there is no separate command-line flag. For full details of the options listed below, and their possible values, see <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5). <code>yes</code>/<code>no</code> arguments also accept <code>y</code>/<code>n</code>. <p>The following options have currently been implemented:</p> <dl> 
<dt><code>BatchMode</code></dt> 
<dd>Disable interactive prompts e.g. password prompts and host key confirmation. The argument must be <code>yes</code> or <code>no</code> (the default).</dd> 
<dt><code>BindAddress</code></dt> 
<dd>Specify address and port on the local machine as the source address of the connection.</dd> 
<dt><code>Compression</code></dt> 
<dd>Can be set to <code>yes</code> or <code>no</code>. Default is no compression (with default build options). Enabling compression can be a security weakness in some circumstances, as the size of network traffic may leak information about the encrypted data. <p>Compression will only be used when the server also supports it.</p> </dd> 
<dt><code>DisableTrivialAuth</code></dt> 
<dd>Disallow a server immediately giving successful authentication (without presenting any password/pubkey prompt). This avoids a UI confusion issue where it may appear that the user is accepting a SSH agent prompt from their local machine, but are actually accepting a prompt sent immediately by the remote server.</dd> 
<dt><code>ExitOnForwardFailure</code></dt> 
<dd>Specifies whether dbclient should terminate the connection if it cannot set up all requested local and remote port forwardings. The argument must be <code>yes</code> or <code>no</code> (the default).</dd> 
<dt><code>ForwardAgent</code></dt> 
<dd>Forward the authentication agent to the remote machine. The argument must be <code>yes</code> or <code>no</code> (the default).</dd> 
<dt><code>GatewayPorts</code></dt> 
<dd>Allow to remote host to connect to local forwarded ports. The argument must be <code>yes</code> or <code>no</code> (the default).</dd> 
<dt><code>IdentityFile</code></dt> 
<dd>Specify an authentication identity file path.</dd> 
<dt><code>PasswordAuthentication</code></dt> 
<dd>Allow to prompt a user for a password. If the <code>DROPBEAR_PASSWORD</code> env is specified then it still will be used. The argument must be <code>yes</code> (the default) or <code>no</code>.</dd> 
<dt><code>Port</code></dt> 
<dd>Specify a listening port, like the <code>-p</code> argument.</dd> 
<dt><code>ProxyCommand</code></dt> 
<dd>Specify the proxy command to use to connect to the server.</dd> 
<dt><code>ServerAliveInterval</code></dt> 
<dd>Sets a timeout interval in seconds between keep-alive messages through the encrypted channel. The default is 0 e.g. disabled.</dd> 
<dt><code>StrictHostKeyChecking</code></dt> 
<dd>Use <code>yes</code> to refuse connection to hosts where the host key is not already correct in known_hosts. Entries must be added to known_hosts manually. <p>Use <code>no</code> to skip the known_hosts key checking.</p> <p>Use <code>accept-new</code> to add new host keys to the known_hosts and refuse to connect if the host key has changed.</p> <p><code>ask</code> is the default.</p> </dd> 
<dt><code>UseSyslog</code></dt> 
<dd>Send dbclient log messages to syslog in addition to stderr.</dd> </dl> </dd> 
<dt><code>-s</code></dt> 
<dd>The specified command will be requested as a subsystem, used for sftp. Dropbear doesn't implement sftp itself but the OpenSSH sftp client can be used eg <p><code>sftp -S dbclient user@host</code></p> </dd> 
<dt><code>-b</code> <var>[address][:port]</var></dt> 
<dd>Bind to a specific local address when connecting to the remote host. This can be used to choose from multiple outgoing interfaces. Either address or port (or both) can be given.</dd> 
<dt><code>-Q</code> <var>algo</var></dt> 
<dd>Query supported algorithms. Options are kex, sig, cipher, mac, compress.</dd> 
<dt><code>-V</code></dt> 
<dd>Print the version</dd>
</dl> <h2>MULTI-HOP</h2>
<p>Dropbear will also allow multiple &quot;hops&quot; to be specified, separated by commas. In this case a connection will be made to the first host, then a TCP forwarded connection will be made through that to the second host, and so on. Hosts other than the final destination will not see anything other than the encrypted SSH stream. A port for a host can be specified with a caret (eg <var>matt</var>@<var>martello</var>^<var>44</var>). This syntax can also be used with scp or rsync (specifying dbclient as the ssh/rsh command). A file can be &quot;bounced&quot; through multiple SSH hops, eg</p> <pre>scp -S dbclient matt@martello,root@wrt,canyons:/tmp/dump .</pre> <p>Note that hostnames are resolved by the prior hop (so &quot;canyons&quot; would be resolved by the host &quot;wrt&quot;) in the example above, the same way as other -L TCP forwarded hosts are. Host keys are checked locally based on the given hostname.</p> <h2>ESCAPE CHARACTERS</h2>
<p>Typing a newline followed by the key sequence ‘<code>~.</code>’ (tilde, dot) will terminate a connection. The sequence ‘<code>~^Z</code>’ (tilde, ctrl-z) will background the connection. This behaviour only applies when a PTY is used.</p>
<p>‘<code>~R</code>’ will perform a key re-exchange of ephemeral session keys.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>DROPBEAR_PASSWORD</code></dt> 
<dd>A password to use for remote authentication can be specified in the environment variable <code>DROPBEAR_PASSWORD</code>. Care should be taken that the password is not exposed to other users on a multi-user system, or stored in accessible files.</dd> 
<dt><code>SSH_ASKPASS</code></dt> 
<dd>dbclient can use an external program to request a password from a user. <code>SSH_ASKPASS</code> should be set to the path of a program that will return a password on standard output. This program will only be used if either <code>DISPLAY</code> is set and standard input is not a TTY, or the environment variable <code>SSH_ASKPASS_ALWAYS</code> is set.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.ssh/dropbear_config</dt> 
<dd>This is the per user configuration file. A very limited subset of the keywords for <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) is supported, and none of the advanced features. The file contains key value pairs on a single line separated with space or ‘<code>=</code>’. Empty lines are ignored. Text starting with ‘<code>#</code>’ is a comment, and also ignored. <p>The file is not considered if multi-hop connection is used. Values on the command line override the respective values in the file.</p> <p>The recognized keywords are as follows. Keywords are case insensitive and values are case insensitive.</p> <dl> 
<dt><code>Host</code></dt> 
<dd>Defines the options that would be applied if this value matches the host specified on the command line. The next <code>Host</code> entry or <code>EOF</code> determine the list of applicable options.</dd> 
<dt><code>HostName</code></dt> 
<dd>Specifies the actual host name to connect to. Can be DNS name or IP address.</dd> 
<dt><code>Port</code></dt> 
<dd>Specifies the port number to use to connect to the remote host.</dd> 
<dt><code>User</code></dt> 
<dd>Specifies the user name to login in as.</dd> 
<dt><code>IdentityFile</code></dt> 
<dd>Specifies the file with the private key used for public key authentication with the remote host. The file must be in the Dropbear format. See <a href="/docs/linux/man/1-dropbearkey/">dropbearkey</a>(1) to generate one. ~/ at the start of the path will expanded to the executing user's home directory. A path that does not start with / will be treated relative to this configuration file's directory. Otherwise the path will be used as is.</dd> </dl> <p>Because this file contains a secret it must have strict permissions to prevent abuse attempts - read/write for the executing user, and no access to anyone else.</p> </dd>
</dl> <h2>NOTES</h2>
<p>If compiled with zlib support and if the server supports it, dbclient will always use compression.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dropbearkey/">dropbearkey</a>(1), <a href="/docs/linux/man/8-dropbear/">dropbear</a>(8)</p>
<p><a href="https://matt.ucc.asn.au/dropbear/dropbear.html">https://matt.ucc.asn.au/dropbear/dropbear.html</a></p> <h2>AUTHORS</h2>
<p>Matt Johnston &lt;<a href="mailto:matt@ucc.asn.au">matt@ucc.asn.au</a>&gt;. <br/> Mihnea Stoenescu wrote initial Dropbear client support. <br/> Gerrit Pape &lt;<a href="mailto:pape@smarden.org">pape@smarden.org</a>&gt; wrote this manual page.</p>
