---
title: "ssh1(1)"
name: "ssh1"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh1/"
description: "ssh – OpenSSH SSH client (remote login program)"
---

<p><code>ssh</code> – OpenSSH SSH client (remote login program)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ssh</code></td> <td>[<code>-1246AaCfGgKkMNnqsTtVvXxYy</code>] [<code>-b</code> <var>bind_address</var>] [<code>-c</code> <var>cipher_spec</var>] [<code>-D</code> [<var>bind_address</var>:]<var>port</var>] [<code>-E</code> <var>log_file</var>] [<code>-e</code> <var>escape_char</var>] [<code>-F</code> <var>configfile</var>] [<code>-I</code> <var>pkcs11</var>] [<code>-i</code> <var>identity_file</var>] [<code>-J</code> [<var>user</var>@]<var>host</var>[:<var>port</var>]] [<code>-L</code> <var>address</var>] [<code>-l</code> <var>login_name</var>] [<code>-m</code> <var>mac_spec</var>] [<code>-O</code> <var>ctl_cmd</var>] [<code>-o</code> <var>option</var>] [<code>-p</code> <var>port</var>] [<code>-Q</code> <var>query_option</var>] [<code>-R</code> <var>address</var>] [<code>-S</code> <var>ctl_path</var>] [<code>-W</code> <var>host</var>:<var>port</var>] [<code>-w</code> <var>local_tun</var>[:<var>remote_tun</var>]] [<var>user</var>@]<var>hostname</var> [<var>command</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ssh</code> (SSH client) is a program for logging into a remote machine and for executing commands on a remote machine. It is intended to provide secure encrypted communications between two untrusted hosts over an insecure network. X11 connections, arbitrary TCP ports and UNIX-domain sockets can also be forwarded over the secure channel.</p>
<p><code>ssh</code> connects and logs into the specified <var>hostname</var> (with optional <var>user</var> name). The user must prove his/her identity to the remote machine using one of several methods (see below).</p>
<p>If <var>command</var> is specified, it is executed on the remote host instead of a login shell.</p>
<p>The options are as follows:</p>

<dl> 
<dt><code>-1</code></dt> 
<dd>Forces <code>ssh</code> to try protocol version 1 only.  </dd> 
<dt><code>-2</code></dt> 
<dd>Forces <code>ssh</code> to try protocol version 2 only.  </dd> 
<dt><code>-4</code></dt> 
<dd>Forces <code>ssh</code> to use IPv4 addresses only.  </dd> 
<dt><code>-6</code></dt> 
<dd>Forces <code>ssh</code> to use IPv6 addresses only.  </dd> 
<dt><code>-A</code></dt> 
<dd>Enables forwarding of the authentication agent connection. This can also be specified on a per-host basis in a configuration file. <p>Agent forwarding should be enabled with caution. Users with the ability to bypass file permissions on the remote host (for the agent's UNIX-domain socket) can access the local agent through the forwarded connection. An attacker cannot obtain key material from the agent, however they can perform operations on the keys that enable them to authenticate using the identities loaded into the agent.</p>  </dd> 
<dt><code>-a</code></dt> 
<dd>Disables forwarding of the authentication agent connection.  </dd> 
<dt><code>-b</code> <var>bind_address</var></dt> 
<dd>Use <var>bind_address</var> on the local machine as the source address of the connection. Only useful on systems with more than one address.  </dd> 
<dt><code>-C</code></dt> 
<dd>Requests compression of all data (including stdin, stdout, stderr, and data for forwarded X11, TCP and UNIX-domain connections). The compression algorithm is the same used by <a href="/docs/linux/man/1-gzip/">gzip</a>(1), and the “level” can be controlled by the <code>CompressionLevel</code> option for protocol version 1. Compression is desirable on modem lines and other slow connections, but will only slow down things on fast networks. The default value can be set on a host-by-host basis in the configuration files; see the <code>Compression</code> option.  </dd> 
<dt><code>-c</code> <var>cipher_spec</var></dt> 
<dd>Selects the cipher specification for encrypting the session. <p>Protocol version 1 allows specification of a single cipher. The supported values are “3des”, “blowfish”, and “des”. For protocol version 2, <var>cipher_spec</var> is a comma-separated list of ciphers listed in order of preference. See the <code>Ciphers</code> keyword in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for more information.</p>  </dd> 
<dt><code>-D</code> [<var>bind_address</var>:]<var>port</var></dt> 
<dd>Specifies a local “dynamic” application-level port forwarding. This works by allocating a socket to listen to <var>port</var> on the local side, optionally bound to the specified <var>bind_address</var>. Whenever a connection is made to this port, the connection is forwarded over the secure channel, and the application protocol is then used to determine where to connect to from the remote machine. Currently the SOCKS4 and SOCKS5 protocols are supported, and <code>ssh</code> will act as a SOCKS server. Only root can forward privileged ports. Dynamic port forwardings can also be specified in the configuration file. <p>IPv6 addresses can be specified by enclosing the address in square brackets. Only the superuser can forward privileged ports. By default, the local port is bound in accordance with the <code>GatewayPorts</code> setting. However, an explicit <var>bind_address</var> may be used to bind the connection to a specific address. The <var>bind_address</var> of “localhost” indicates that the listening port be bound for local use only, while an empty address or ‘*’ indicates that the port should be available from all interfaces.</p>  </dd> 
<dt><code>-E</code> <var>log_file</var></dt> 
<dd>Append debug logs to <var>log_file</var> instead of standard error.  </dd> 
<dt><code>-e</code> <var>escape_char</var></dt> 
<dd>Sets the escape character for sessions with a pty (default: ‘<code>~</code>’). The escape character is only recognized at the beginning of a line. The escape character followed by a dot (‘<code>.</code>’) closes the connection; followed by control-Z suspends the connection; and followed by itself sends the escape character once. Setting the character to “none” disables any escapes and makes the session fully transparent.  </dd> 
<dt><code>-F</code> <var>configfile</var></dt> 
<dd>Specifies an alternative per-user configuration file. If a configuration file is given on the command line, the system-wide configuration file (/etc/ssh/ssh_config) will be ignored. The default for the per-user configuration file is ~/.ssh/config.  </dd> 
<dt><code>-f</code></dt> 
<dd>Requests <code>ssh</code> to go to background just before command execution. This is useful if <code>ssh</code> is going to ask for passwords or passphrases, but the user wants it in the background. This implies <code>-n</code>. The recommended way to start X11 programs at a remote site is with something like <code>ssh -f host xterm</code>. <p>If the <code>ExitOnForwardFailure</code> configuration option is set to “yes”, then a client started with <code>-f</code> will wait for all remote port forwards to be successfully established before placing itself in the background.</p>  </dd> 
<dt><code>-G</code></dt> 
<dd>Causes <code>ssh</code> to print its configuration after evaluating <code>Host</code> and <code>Match</code> blocks and exit.  </dd> 
<dt><code>-g</code></dt> 
<dd>Allows remote hosts to connect to local forwarded ports. If used on a multiplexed connection, then this option must be specified on the master process.  </dd> 
<dt><code>-I</code> <var>pkcs11</var></dt> 
<dd>Specify the PKCS#11 shared library <code>ssh</code> should use to communicate with a PKCS#11 token providing the user's private RSA key.  </dd> 
<dt><code>-i</code> <var>identity_file</var></dt> 
<dd>Selects a file from which the identity (private key) for public key authentication is read. The default is ~/.ssh/identity for protocol version 1, and ~/.ssh/id_dsa, ~/.ssh/id_ecdsa, ~/.ssh/id_ed25519 and ~/.ssh/id_rsa for protocol version 2. Identity files may also be specified on a per-host basis in the configuration file. It is possible to have multiple <code>-i</code> options (and multiple identities specified in configuration files). If no certificates have been explicitly specified by the <code>CertificateFile</code> directive, <code>ssh</code> will also try to load certificate information from the filename obtained by appending -cert.pub to identity filenames.  </dd> 
<dt><code>-J</code> [<var>user</var>@]<var>host</var>[:<var>port</var>]</dt> 
<dd>Connect to the target host by first making a <code>ssh</code> connection to the jump <var>host</var> and then establishing a TCP forwarding to the ultimate destination from there. Multiple jump hops may be specified separated by comma characters. This is a shortcut to specify a <code>ProxyJump</code> configuration directive.  </dd> 
<dt><code>-K</code></dt> 
<dd>Enables GSSAPI-based authentication and forwarding (delegation) of GSSAPI credentials to the server.  </dd> 
<dt><code>-k</code></dt> 
<dd>Disables forwarding (delegation) of GSSAPI credentials to the server.  </dd> 
<dt><code>-L</code> [<var>bind_address</var>:]<var>port</var>:<var>host</var>:<var>hostport</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-L</code> [<var>bind_address</var>:]<var>port</var>:<var>remote_socket</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-L</code> <var>local_socket</var>:<var>host</var>:<var>hostport</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-L</code> <var>local_socket</var>:<var>remote_socket</var></dt> 
<dd>Specifies that connections to the given TCP port or Unix socket on the local (client) host are to be forwarded to the given host and port, or Unix socket, on the remote side. This works by allocating a socket to listen to either a TCP <var>port</var> on the local side, optionally bound to the specified <var>bind_address</var>, or to a Unix socket. Whenever a connection is made to the local port or socket, the connection is forwarded over the secure channel, and a connection is made to either <var>host</var> port <var>hostport</var>, or the Unix socket <var>remote_socket</var>, from the remote machine. <p>Port forwardings can also be specified in the configuration file. Only the superuser can forward privileged ports. IPv6 addresses can be specified by enclosing the address in square brackets.</p> <p>By default, the local port is bound in accordance with the <code>GatewayPorts</code> setting. However, an explicit <var>bind_address</var> may be used to bind the connection to a specific address. The <var>bind_address</var> of “localhost” indicates that the listening port be bound for local use only, while an empty address or ‘*’ indicates that the port should be available from all interfaces.</p>  </dd> 
<dt><code>-l</code> <var>login_name</var></dt> 
<dd>Specifies the user to log in as on the remote machine. This also may be specified on a per-host basis in the configuration file.  </dd> 
<dt><code>-M</code></dt> 
<dd>Places the <code>ssh</code> client into “master” mode for connection sharing. Multiple <code>-M</code> options places <code>ssh</code> into “master” mode with confirmation required before slave connections are accepted. Refer to the description of <code>ControlMaster</code> in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for details.  </dd> 
<dt><code>-m</code> <var>mac_spec</var></dt> 
<dd>A comma-separated list of MAC (message authentication code) algorithms, specified in order of preference. See the <code>MACs</code> keyword for more information.  </dd> 
<dt><code>-N</code></dt> 
<dd>Do not execute a remote command. This is useful for just forwarding ports.  </dd> 
<dt><code>-n</code></dt> 
<dd>Redirects stdin from /dev/null (actually, prevents reading from stdin). This must be used when <code>ssh</code> is run in the background. A common trick is to use this to run X11 programs on a remote machine. For example, <code>ssh -n shadows.cs.hut.fi emacs &amp;</code> will start an emacs on shadows.cs.hut.fi, and the X11 connection will be automatically forwarded over an encrypted channel. The <code>ssh</code> program will be put in the background. (This does not work if <code>ssh</code> needs to ask for a password or passphrase; see also the <code>-f</code> option.)  </dd> 
<dt><code>-O</code> <var>ctl_cmd</var></dt> 
<dd>Control an active connection multiplexing master process. When the <code>-O</code> option is specified, the <var>ctl_cmd</var> argument is interpreted and passed to the master process. Valid commands are: “check” (check that the master process is running), “forward” (request forwardings without command execution), “cancel” (cancel forwardings), “exit” (request the master to exit), and “stop” (request the master to stop accepting further multiplexing requests).  </dd> 
<dt><code>-o</code> <var>option</var></dt> 
<dd>Can be used to give options in the format used in the configuration file. This is useful for specifying options for which there is no separate command-line flag. For full details of the options listed below, and their possible values, see <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5).  <dl> 
<dt>AddKeysToAgent</dt> <dd style="width: auto;"> </dd> 
<dt>AddressFamily</dt> <dd style="width: auto;"> </dd> 
<dt>BatchMode</dt> <dd style="width: auto;"> </dd> 
<dt>BindAddress</dt> <dd style="width: auto;"> </dd> 
<dt>CanonicalDomains</dt> <dd style="width: auto;"> </dd> 
<dt>CanonicalizeFallbackLocal</dt> <dd style="width: auto;"> </dd> 
<dt>CanonicalizeHostname</dt> <dd style="width: auto;"> </dd> 
<dt>CanonicalizeMaxDots</dt> <dd style="width: auto;"> </dd> 
<dt>CanonicalizePermittedCNAMEs</dt> <dd style="width: auto;"> </dd> 
<dt>CertificateFile</dt> <dd style="width: auto;"> </dd> 
<dt>ChallengeResponseAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>CheckHostIP</dt> <dd style="width: auto;"> </dd> 
<dt>Cipher</dt> <dd style="width: auto;"> </dd> 
<dt>Ciphers</dt> <dd style="width: auto;"> </dd> 
<dt>ClearAllForwardings</dt> <dd style="width: auto;"> </dd> 
<dt>Compression</dt> <dd style="width: auto;"> </dd> 
<dt>CompressionLevel</dt> <dd style="width: auto;"> </dd> 
<dt>ConnectionAttempts</dt> <dd style="width: auto;"> </dd> 
<dt>ConnectTimeout</dt> <dd style="width: auto;"> </dd> 
<dt>ControlMaster</dt> <dd style="width: auto;"> </dd> 
<dt>ControlPath</dt> <dd style="width: auto;"> </dd> 
<dt>ControlPersist</dt> <dd style="width: auto;"> </dd> 
<dt>DynamicForward</dt> <dd style="width: auto;"> </dd> 
<dt>EscapeChar</dt> <dd style="width: auto;"> </dd> 
<dt>ExitOnForwardFailure</dt> <dd style="width: auto;"> </dd> 
<dt>FingerprintHash</dt> <dd style="width: auto;"> </dd> 
<dt>ForwardAgent</dt> <dd style="width: auto;"> </dd> 
<dt>ForwardX11</dt> <dd style="width: auto;"> </dd> 
<dt>ForwardX11Timeout</dt> <dd style="width: auto;"> </dd> 
<dt>ForwardX11Trusted</dt> <dd style="width: auto;"> </dd> 
<dt>GatewayPorts</dt> <dd style="width: auto;"> </dd> 
<dt>GlobalKnownHostsFile</dt> <dd style="width: auto;"> </dd> 
<dt>GSSAPIAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>GSSAPIDelegateCredentials</dt> <dd style="width: auto;"> </dd> 
<dt>HashKnownHosts</dt> <dd style="width: auto;"> </dd> 
<dt>Host</dt> <dd style="width: auto;"> </dd> 
<dt>HostbasedAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>HostbasedKeyTypes</dt> <dd style="width: auto;"> </dd> 
<dt>HostKeyAlgorithms</dt> <dd style="width: auto;"> </dd> 
<dt>HostKeyAlias</dt> <dd style="width: auto;"> </dd> 
<dt>HostName</dt> <dd style="width: auto;"> </dd> 
<dt>IdentitiesOnly</dt> <dd style="width: auto;"> </dd> 
<dt>IdentityAgent</dt> <dd style="width: auto;"> </dd> 
<dt>IdentityFile</dt> <dd style="width: auto;"> </dd> 
<dt>Include</dt> <dd style="width: auto;"> </dd> 
<dt>IPQoS</dt> <dd style="width: auto;"> </dd> 
<dt>KbdInteractiveAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>KbdInteractiveDevices</dt> <dd style="width: auto;"> </dd> 
<dt>KexAlgorithms</dt> <dd style="width: auto;"> </dd> 
<dt>LocalCommand</dt> <dd style="width: auto;"> </dd> 
<dt>LocalForward</dt> <dd style="width: auto;"> </dd> 
<dt>LogLevel</dt> <dd style="width: auto;"> </dd> 
<dt>MACs</dt> <dd style="width: auto;"> </dd> 
<dt>Match</dt> <dd style="width: auto;"> </dd> 
<dt>NoHostAuthenticationForLocalhost</dt> <dd style="width: auto;"> </dd> 
<dt>NumberOfPasswordPrompts</dt> <dd style="width: auto;"> </dd> 
<dt>PasswordAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>PermitLocalCommand</dt> <dd style="width: auto;"> </dd> 
<dt>PKCS11Provider</dt> <dd style="width: auto;"> </dd> 
<dt>Port</dt> <dd style="width: auto;"> </dd> 
<dt>PreferredAuthentications</dt> <dd style="width: auto;"> </dd> 
<dt>Protocol</dt> <dd style="width: auto;"> </dd> 
<dt>ProxyCommand</dt> <dd style="width: auto;"> </dd> 
<dt>ProxyJump</dt> <dd style="width: auto;"> </dd> 
<dt>ProxyUseFdpass</dt> <dd style="width: auto;"> </dd> 
<dt>PubkeyAcceptedKeyTypes</dt> <dd style="width: auto;"> </dd> 
<dt>PubkeyAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>RekeyLimit</dt> <dd style="width: auto;"> </dd> 
<dt>RemoteForward</dt> <dd style="width: auto;"> </dd> 
<dt>RequestTTY</dt> <dd style="width: auto;"> </dd> 
<dt>RhostsRSAAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>RSAAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>SendEnv</dt> <dd style="width: auto;"> </dd> 
<dt>ServerAliveInterval</dt> <dd style="width: auto;"> </dd> 
<dt>ServerAliveCountMax</dt> <dd style="width: auto;"> </dd> 
<dt>StreamLocalBindMask</dt> <dd style="width: auto;"> </dd> 
<dt>StreamLocalBindUnlink</dt> <dd style="width: auto;"> </dd> 
<dt>StrictHostKeyChecking</dt> <dd style="width: auto;"> </dd> 
<dt>TCPKeepAlive</dt> <dd style="width: auto;"> </dd> 
<dt>Tunnel</dt> <dd style="width: auto;"> </dd> 
<dt>TunnelDevice</dt> <dd style="width: auto;"> </dd> 
<dt>UpdateHostKeys</dt> <dd style="width: auto;"> </dd> 
<dt>UsePrivilegedPort</dt> <dd style="width: auto;"> </dd> 
<dt>User</dt> <dd style="width: auto;"> </dd> 
<dt>UserKnownHostsFile</dt> <dd style="width: auto;"> </dd> 
<dt>VerifyHostKeyDNS</dt> <dd style="width: auto;"> </dd> 
<dt>VisualHostKey</dt> <dd style="width: auto;"> </dd> 
<dt>XAuthLocation</dt> <dd style="width: auto;"> </dd> </dl>  </dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>Port to connect to on the remote host. This can be specified on a per-host basis in the configuration file.  </dd> 
<dt><code>-Q</code> <var>query_option</var></dt> 
<dd>Queries <code>ssh</code> for the algorithms supported for the specified version 2. The available features are: <var>cipher</var> (supported symmetric ciphers), <var>cipher-auth</var> (supported symmetric ciphers that support authenticated encryption), <var>mac</var> (supported message integrity codes), <var>kex</var> (key exchange algorithms), <var>key</var> (key types), <var>key-cert</var> (certificate key types), <var>key-plain</var> (non-certificate key types), and <var>protocol-version</var> (supported SSH protocol versions).  </dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode. Causes most warning and diagnostic messages to be suppressed.  </dd> 
<dt><code>-R</code> [<var>bind_address</var>:]<var>port</var>:<var>host</var>:<var>hostport</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-R</code> [<var>bind_address</var>:]<var>port</var>:<var>local_socket</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-R</code> <var>remote_socket</var>:<var>host</var>:<var>hostport</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-R</code> <var>remote_socket</var>:<var>local_socket</var></dt> 
<dd>Specifies that connections to the given TCP port or Unix socket on the remote (server) host are to be forwarded to the given host and port, or Unix socket, on the local side. This works by allocating a socket to listen to either a TCP <var>port</var> or to a Unix socket on the remote side. Whenever a connection is made to this port or Unix socket, the connection is forwarded over the secure channel, and a connection is made to either <var>host</var> port <var>hostport</var>, or <var>local_socket</var>, from the local machine. <p>Port forwardings can also be specified in the configuration file. Privileged ports can be forwarded only when logging in as root on the remote machine. IPv6 addresses can be specified by enclosing the address in square brackets.</p> <p>By default, TCP listening sockets on the server will be bound to the loopback interface only. This may be overridden by specifying a <var>bind_address</var>. An empty <var>bind_address</var>, or the address ‘<code>*</code>’, indicates that the remote socket should listen on all interfaces. Specifying a remote <var>bind_address</var> will only succeed if the server's <code>GatewayPorts</code> option is enabled (see <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5)).</p> <p>If the <var>port</var> argument is ‘<code>0</code>’, the listen port will be dynamically allocated on the server and reported to the client at run time. When used together with <code>-O forward</code> the allocated port will be printed to the standard output.</p>  </dd> 
<dt><code>-S</code> <var>ctl_path</var></dt> 
<dd>Specifies the location of a control socket for connection sharing, or the string “none” to disable connection sharing. Refer to the description of <code>ControlPath</code> and <code>ControlMaster</code> in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for details.  </dd> 
<dt><code>-s</code></dt> 
<dd>May be used to request invocation of a subsystem on the remote system. Subsystems facilitate the use of SSH as a secure transport for other applications (e.g. <a href="/docs/linux/man/1-sftp/">sftp</a>(1)). The subsystem is specified as the remote command.  </dd> 
<dt><code>-T</code></dt> 
<dd>Disable pseudo-terminal allocation.  </dd> 
<dt><code>-t</code></dt> 
<dd>Force pseudo-terminal allocation. This can be used to execute arbitrary screen-based programs on a remote machine, which can be very useful, e.g. when implementing menu services. Multiple <code>-t</code> options force tty allocation, even if <code>ssh</code> has no local tty.  </dd> 
<dt><code>-V</code></dt> 
<dd>Display the version number and exit.  </dd> 
<dt><code>-v</code></dt> 
<dd>Verbose mode. Causes <code>ssh</code> to print debugging messages about its progress. This is helpful in debugging connection, authentication, and configuration problems. Multiple <code>-v</code> options increase the verbosity. The maximum is 3.  </dd> 
<dt><code>-W</code> <var>host</var>:<var>port</var></dt> 
<dd>Requests that standard input and output on the client be forwarded to <var>host</var> on <var>port</var> over the secure channel. Implies <code>-N</code>, <code>-T</code>, <code>ExitOnForwardFailure</code> and <code>ClearAllForwardings</code>, though these can be overridden in the configuration file or using <code>-o</code> command line options.  </dd> 
<dt><code>-w</code> <var>local_tun</var>[:<var>remote_tun</var>]</dt> 
<dd>Requests tunnel device forwarding with the specified <a href="/docs/linux/man/4-tun/">tun</a>(4) devices between the client (<var>local_tun</var>) and the server (<var>remote_tun</var>). <p>The devices may be specified by numerical ID or the keyword “any”, which uses the next available tunnel device. If <var>remote_tun</var> is not specified, it defaults to “any”. See also the <code>Tunnel</code> and <code>TunnelDevice</code> directives in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5). If the <code>Tunnel</code> directive is unset, it is set to the default tunnel mode, which is “point-to-point”.</p>  </dd> 
<dt><code>-X</code></dt> 
<dd>Enables X11 forwarding. This can also be specified on a per-host basis in a configuration file. <p>X11 forwarding should be enabled with caution. Users with the ability to bypass file permissions on the remote host (for the user's X authorization database) can access the local X11 display through the forwarded connection. An attacker may then be able to perform activities such as keystroke monitoring.</p> <p>For this reason, X11 forwarding is subjected to X11 SECURITY extension restrictions by default. Please refer to the <code>ssh</code> <code>-Y</code> option and the <code>ForwardX11Trusted</code> directive in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for more information.</p> <p>(Debian-specific: X11 forwarding is not subjected to X11 SECURITY extension restrictions by default, because too many programs currently crash in this mode. Set the <code>ForwardX11Trusted</code> option to “no” to restore the upstream behaviour. This may change in future depending on client-side improvements.)</p>  </dd> 
<dt><code>-x</code></dt> 
<dd>Disables X11 forwarding.  </dd> 
<dt><code>-Y</code></dt> 
<dd>Enables trusted X11 forwarding. Trusted X11 forwardings are not subjected to the X11 SECURITY extension controls. <p>(Debian-specific: This option does nothing in the default configuration: it is equivalent to “<code>ForwardX11Trusted</code> yes”, which is the default as described above. Set the <code>ForwardX11Trusted</code> option to “no” to restore the upstream behaviour. This may change in future depending on client-side improvements.)</p>  </dd> 
<dt><code>-y</code></dt> 
<dd>Send log information using the <a href="/docs/linux/man/3-syslog/">syslog</a>(3) system module. By default this information is sent to stderr.</dd>
</dl>
<p><code>ssh</code> may additionally obtain configuration data from a per-user configuration file and a system-wide configuration file. The file format and configuration options are described in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5).</p> <h2>AUTHENTICATION</h2>
<p>The OpenSSH SSH client supports SSH protocols 1 and 2. The default is to use protocol 2 only, though this can be changed via the <code>Protocol</code> option in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) or the <code>-1</code> and <code>-2</code> options (see above). Protocol 1 should not be used and is only offered to support legacy devices. It suffers from a number of cryptographic weaknesses and doesn't support many of the advanced features available for protocol 2.</p>
<p>The methods available for authentication are: GSSAPI-based authentication, host-based authentication, public key authentication, challenge-response authentication, and password authentication. Authentication methods are tried in the order specified above, though <code>PreferredAuthentications</code> can be used to change the default order.</p>
<p>Host-based authentication works as follows: If the machine the user logs in from is listed in /etc/hosts.equiv or /etc/ssh/shosts.equiv on the remote machine, and the user names are the same on both sides, or if the files ~/.rhosts or ~/.shosts exist in the user's home directory on the remote machine and contain a line containing the name of the client machine and the name of the user on that machine, the user is considered for login. Additionally, the server <i>must</i> be able to verify the client's host key (see the description of /etc/ssh/ssh_known_hosts and ~/.ssh/known_hosts, below) for login to be permitted. This authentication method closes security holes due to IP spoofing, DNS spoofing, and routing spoofing. [Note to the administrator: /etc/hosts.equiv, ~/.rhosts, and the rlogin/rsh protocol in general, are inherently insecure and should be disabled if security is desired.]</p>
<p>Public key authentication works as follows: The scheme is based on public-key cryptography, using cryptosystems where encryption and decryption are done using separate keys, and it is unfeasible to derive the decryption key from the encryption key. The idea is that each user creates a public/private key pair for authentication purposes. The server knows the public key, and only the user knows the private key. <code>ssh</code> implements public key authentication protocol automatically, using one of the DSA, ECDSA, Ed25519 or RSA algorithms. The HISTORY section of ssl(8) (on non-OpenBSD systems, see http://www.openbsd.org/cgi-bin/man.cgi?query=ssl&amp;sektion=8#HISTORY) contains a brief discussion of the DSA and RSA algorithms.</p>
<p>The file ~/.ssh/authorized_keys lists the public keys that are permitted for logging in. When the user logs in, the <code>ssh</code> program tells the server which key pair it would like to use for authentication. The client proves that it has access to the private key and the server checks that the corresponding public key is authorized to accept the account.</p>
<p>The user creates his/her key pair by running <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1). This stores the private key in ~/.ssh/identity (protocol 1), ~/.ssh/id_dsa (DSA), ~/.ssh/id_ecdsa (ECDSA), ~/.ssh/id_ed25519 (Ed25519), or ~/.ssh/id_rsa (RSA) and stores the public key in ~/.ssh/identity.pub (protocol 1), ~/.ssh/id_dsa.pub (DSA), ~/.ssh/id_ecdsa.pub (ECDSA), ~/.ssh/id_ed25519.pub (Ed25519), or ~/.ssh/id_rsa.pub (RSA) in the user's home directory. The user should then copy the public key to ~/.ssh/authorized_keys in his/her home directory on the remote machine. The authorized_keys file corresponds to the conventional ~/.rhosts file, and has one key per line, though the lines can be very long. After this, the user can log in without giving the password.</p>
<p>A variation on public key authentication is available in the form of certificate authentication: instead of a set of public/private keys, signed certificates are used. This has the advantage that a single trusted certification authority can be used in place of many public/private keys. See the CERTIFICATES section of <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) for more information.</p>
<p>The most convenient way to use public key or certificate authentication may be with an authentication agent. See <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) and (optionally) the <code>AddKeysToAgent</code> directive in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for more information.</p>
<p>Challenge-response authentication works as follows: The server sends an arbitrary &quot;challenge&quot; text, and prompts for a response. Examples of challenge-response authentication include BSD Authentication (see login.conf(5)) and PAM (some non-OpenBSD systems).</p>
<p>Finally, if other authentication methods fail, <code>ssh</code> prompts the user for a password. The password is sent to the remote host for checking; however, since all communications are encrypted, the password cannot be seen by someone listening on the network.</p>
<p><code>ssh</code> automatically maintains and checks a database containing identification for all hosts it has ever been used with. Host keys are stored in ~/.ssh/known_hosts in the user's home directory. Additionally, the file /etc/ssh/ssh_known_hosts is automatically checked for known hosts. Any new hosts are automatically added to the user's file. If a host's identification ever changes, <code>ssh</code> warns about this and disables password authentication to prevent server spoofing or man-in-the-middle attacks, which could otherwise be used to circumvent the encryption. The <code>StrictHostKeyChecking</code> option can be used to control logins to machines whose host key is not known or has changed.</p>
<p>When the user's identity has been accepted by the server, the server either executes the given command in a non-interactive session or, if no command has been specified, logs into the machine and gives the user a normal shell as an interactive session. All communication with the remote command or shell will be automatically encrypted.</p>
<p>If an interactive session is requested <code>ssh</code> by default will only request a pseudo-terminal (pty) for interactive sessions when the client has one. The flags <code>-T</code> and <code>-t</code> can be used to override this behaviour.</p>
<p>If a pseudo-terminal has been allocated the user may use the escape characters noted below.</p>
<p>If no pseudo-terminal has been allocated, the session is transparent and can be used to reliably transfer binary data. On most systems, setting the escape character to “none” will also make the session transparent even if a tty is used.</p>
<p>The session terminates when the command or shell on the remote machine exits and all X11 and TCP connections have been closed.</p> <h2>ESCAPE CHARACTERS</h2>
<p>When a pseudo-terminal has been requested, <code>ssh</code> supports a number of functions through the use of an escape character.</p>
<p>A single tilde character can be sent as <code>~~</code> or by following the tilde by a character other than those described below. The escape character must always follow a newline to be interpreted as special. The escape character can be changed in configuration files using the <code>EscapeChar</code> configuration directive or on the command line by the <code>-e</code> option.</p>
<p>The supported escapes (assuming the default ‘<code>~</code>’) are:</p>
<dl> 
<dt><code>~.</code></dt> 
<dd>Disconnect.</dd> 
<dt><code>~^Z</code></dt> 
<dd>Background <code>ssh</code>.</dd> 
<dt><code>~#</code></dt> 
<dd>List forwarded connections.</dd> 
<dt><code>~&amp;</code></dt> 
<dd>Background <code>ssh</code> at logout when waiting for forwarded connection / X11 sessions to terminate.</dd> 
<dt><code>~?</code></dt> 
<dd>Display a list of escape characters.</dd> 
<dt><code>~B</code></dt> 
<dd>Send a BREAK to the remote system (only useful if the peer supports it).</dd> 
<dt><code>~C</code></dt> 
<dd>Open command line. Currently this allows the addition of port forwardings using the <code>-L</code>, <code>-R</code> and <code>-D</code> options (see above). It also allows the cancellation of existing port-forwardings with <code>-KL</code>[<var>bind_address</var>:]<var>port</var> for local, <code>-KR</code>[<var>bind_address</var>:]<var>port</var> for remote and <code>-KD</code>[<var>bind_address</var>:]<var>port</var> for dynamic port-forwardings. <code>!</code><var>command</var> allows the user to execute a local command if the <code>PermitLocalCommand</code> option is enabled in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5). Basic help is available, using the <code>-h</code> option.</dd> 
<dt><code>~R</code></dt> 
<dd>Request rekeying of the connection (only useful if the peer supports it).</dd> 
<dt><code>~V</code></dt> 
<dd>Decrease the verbosity (<code>LogLevel</code>) when errors are being written to stderr.</dd> 
<dt><code>~v</code></dt> 
<dd>Increase the verbosity (<code>LogLevel</code>) when errors are being written to stderr.</dd>
</dl> <h2>TCP FORWARDING</h2>
<p>Forwarding of arbitrary TCP connections over the secure channel can be specified either on the command line or in a configuration file. One possible application of TCP forwarding is a secure connection to a mail server; another is going through firewalls.</p>
<p>In the example below, we look at encrypting communication between an IRC client and server, even though the IRC server does not directly support encrypted communications. This works as follows: the user connects to the remote host using <code>ssh</code>, specifying a port to be used to forward connections to the remote server. After that it is possible to start the service which is to be encrypted on the client machine, connecting to the same local port, and <code>ssh</code> will encrypt and forward the connection.</p>
<p>The following example tunnels an IRC session from client machine “127.0.0.1” (localhost) to remote server “server.example.com”:</p> <pre>$ ssh -f -L 1234:localhost:6667 server.example.com sleep 10
$ irc -c '#users' -p 1234 pinky 127.0.0.1</pre> <p>This tunnels a connection to IRC server “server.example.com”, joining channel “#users”, nickname “pinky”, using port 1234. It doesn't matter which port is used, as long as it's greater than 1023 (remember, only root can open sockets on privileged ports) and doesn't conflict with any ports already in use. The connection is forwarded to port 6667 on the remote server, since that's the standard port for IRC services.</p>
<p>The <code>-f</code> option backgrounds <code>ssh</code> and the remote command “sleep 10” is specified to allow an amount of time (10 seconds, in the example) to start the service which is to be tunnelled. If no connections are made within the time specified, <code>ssh</code> will exit.</p> <h2>X11 FORWARDING</h2>
<p>If the <code>ForwardX11</code> variable is set to “yes” (or see the description of the <code>-X</code>, <code>-x</code>, and <code>-Y</code> options above) and the user is using X11 (the <code>DISPLAY</code> environment variable is set), the connection to the X11 display is automatically forwarded to the remote side in such a way that any X11 programs started from the shell (or command) will go through the encrypted channel, and the connection to the real X server will be made from the local machine. The user should not manually set <code>DISPLAY</code>. Forwarding of X11 connections can be configured on the command line or in configuration files.</p>
<p>The <code>DISPLAY</code> value set by <code>ssh</code> will point to the server machine, but with a display number greater than zero. This is normal, and happens because <code>ssh</code> creates a “proxy” X server on the server machine for forwarding the connections over the encrypted channel.</p>
<p><code>ssh</code> will also automatically set up Xauthority data on the server machine. For this purpose, it will generate a random authorization cookie, store it in Xauthority on the server, and verify that any forwarded connections carry this cookie and replace it by the real cookie when the connection is opened. The real authentication cookie is never sent to the server machine (and no cookies are sent in the plain).</p>
<p>If the <code>ForwardAgent</code> variable is set to “yes” (or see the description of the <code>-A</code> and <code>-a</code> options above) and the user is using an authentication agent, the connection to the agent is automatically forwarded to the remote side.</p> <h2>VERIFYING HOST KEYS</h2>
<p>When connecting to a server for the first time, a fingerprint of the server's public key is presented to the user (unless the option <code>StrictHostKeyChecking</code> has been disabled). Fingerprints can be determined using <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1):</p>

<p><code>$ ssh-keygen -l -f /etc/ssh/ssh_host_rsa_key</code></p>
<p>If the fingerprint is already known, it can be matched and the key can be accepted or rejected. If only legacy (MD5) fingerprints for the server are available, the <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) <code>-E</code> option may be used to downgrade the fingerprint algorithm to match.</p>
<p>Because of the difficulty of comparing host keys just by looking at fingerprint strings, there is also support to compare host keys visually, using <i>random art</i>. By setting the <code>VisualHostKey</code> option to “yes”, a small ASCII graphic gets displayed on every login to a server, no matter if the session itself is interactive or not. By learning the pattern a known server produces, a user can easily find out that the host key has changed when a completely different pattern is displayed. Because these patterns are not unambiguous however, a pattern that looks similar to the pattern remembered only gives a good probability that the host key is the same, not guaranteed proof.</p>
<p>To get a listing of the fingerprints along with their random art for all known hosts, the following command line can be used:</p>

<p><code>$ ssh-keygen -lv -f ~/.ssh/known_hosts</code></p>
<p>If the fingerprint is unknown, an alternative method of verification is available: SSH fingerprints verified by DNS. An additional resource record (RR), SSHFP, is added to a zonefile and the connecting client is able to match the fingerprint with that of the key presented.</p>
<p>In this example, we are connecting a client to a server, “host.example.com”. The SSHFP resource records should first be added to the zonefile for host.example.com:</p> <pre>$ ssh-keygen -r host.example.com.</pre> <p>The output lines will have to be added to the zonefile. To check that the zone is answering fingerprint queries:</p>

<p><code>$ dig -t SSHFP host.example.com</code></p>
<p>Finally the client connects:</p> <pre>$ ssh -o &quot;VerifyHostKeyDNS ask&quot; host.example.com
[...]
Matching host key fingerprint found in DNS.
Are you sure you want to continue connecting (yes/no)?</pre> <p>See the <code>VerifyHostKeyDNS</code> option in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for more information.</p> <h2>SSH-BASED VIRTUAL PRIVATE NETWORKS</h2>
<p><code>ssh</code> contains support for Virtual Private Network (VPN) tunnelling using the <a href="/docs/linux/man/4-tun/">tun</a>(4) network pseudo-device, allowing two networks to be joined securely. The <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5) configuration option <code>PermitTunnel</code> controls whether the server supports this, and at what level (layer 2 or 3 traffic).</p>
<p>The following example would connect client network 10.0.50.0/24 with remote network 10.0.99.0/24 using a point-to-point connection from 10.1.1.1 to 10.1.1.2, provided that the SSH server running on the gateway to the remote network, at 192.168.1.15, allows it.</p>
<p>On the client:</p> <pre># ssh -f -w 0:1 192.168.1.15 true
# ifconfig tun0 10.1.1.1 10.1.1.2 netmask 255.255.255.252
# route add 10.0.99.0/24 10.1.1.2</pre> <p>On the server:</p> <pre># ifconfig tun1 10.1.1.2 10.1.1.1 netmask 255.255.255.252
# route add 10.0.50.0/24 10.1.1.1</pre> <p>Client access may be more finely tuned via the /root/.ssh/authorized_keys file (see below) and the <code>PermitRootLogin</code> server option. The following entry would permit connections on <a href="/docs/linux/man/4-tun/">tun</a>(4) device 1 from user “jane” and on tun device 2 from user “john”, if <code>PermitRootLogin</code> is set to “forced-commands-only”:</p> <pre>tunnel=&quot;1&quot;,command=&quot;sh /etc/netstart tun1&quot; ssh-rsa ... jane
tunnel=&quot;2&quot;,command=&quot;sh /etc/netstart tun2&quot; ssh-rsa ... john</pre> <p>Since an SSH-based setup entails a fair amount of overhead, it may be more suited to temporary setups, such as for wireless VPNs. More permanent VPNs are better provided by tools such as ipsecctl(8) and isakmpd(8).</p> <h2>ENVIRONMENT</h2>
<p><code>ssh</code> will normally set the following environment variables:</p>
<dl> 
<dt><code>DISPLAY</code></dt> 
<dd>The <code>DISPLAY</code> variable indicates the location of the X11 server. It is automatically set by <code>ssh</code> to point to a value of the form “hostname:n”, where “hostname” indicates the host where the shell runs, and ‘n’ is an integer ≥ 1. <code>ssh</code> uses this special value to forward X11 connections over the secure channel. The user should normally not set <code>DISPLAY</code> explicitly, as that will render the X11 connection insecure (and will require the user to manually copy any required authorization cookies).</dd> 
<dt><code>HOME</code></dt> 
<dd>Set to the path of the user's home directory.</dd> 
<dt><code>LOGNAME</code></dt> 
<dd>Synonym for <code>USER</code>; set for compatibility with systems that use this variable.</dd> 
<dt><code>MAIL</code></dt> 
<dd>Set to the path of the user's mailbox.</dd> 
<dt><code>PATH</code></dt> 
<dd>Set to the default <code>PATH</code>, as specified when compiling <code>ssh</code>.</dd> 
<dt><code>SSH_ASKPASS</code></dt> 
<dd>If <code>ssh</code> needs a passphrase, it will read the passphrase from the current terminal if it was run from a terminal. If <code>ssh</code> does not have a terminal associated with it but <code>DISPLAY</code> and <code>SSH_ASKPASS</code> are set, it will execute the program specified by <code>SSH_ASKPASS</code> and open an X11 window to read the passphrase. This is particularly useful when calling <code>ssh</code> from a .xsession or related script. (Note that on some machines it may be necessary to redirect the input from /dev/null to make this work.)</dd> 
<dt><code>SSH_AUTH_SOCK</code></dt> 
<dd>Identifies the path of a UNIX-domain socket used to communicate with the agent.</dd> 
<dt><code>SSH_CONNECTION</code></dt> 
<dd>Identifies the client and server ends of the connection. The variable contains four space-separated values: client IP address, client port number, server IP address, and server port number.</dd> 
<dt><code>SSH_ORIGINAL_COMMAND</code></dt> 
<dd>This variable contains the original command line if a forced command is executed. It can be used to extract the original arguments.</dd> 
<dt><code>SSH_TTY</code></dt> 
<dd>This is set to the name of the tty (path to the device) associated with the current shell or command. If the current session has no tty, this variable is not set.</dd> 
<dt><code>TZ</code></dt> 
<dd>This variable is set to indicate the present time zone if it was set when the daemon was started (i.e. the daemon passes the value on to new connections).</dd> 
<dt><code>USER</code></dt> 
<dd>Set to the name of the user logging in.</dd>
</dl>
<p>Additionally, <code>ssh</code> reads ~/.ssh/environment, and adds lines of the format “VARNAME=value” to the environment if the file exists and users are allowed to change their environment. For more information, see the <code>PermitUserEnvironment</code> option in <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5).</p> <h2>FILES</h2>
<dl> 
<dt>~/.rhosts</dt> 
<dd>This file is used for host-based authentication (see above). On some machines this file may need to be world-readable if the user's home directory is on an NFS partition, because <a href="/docs/linux/man/8-sshd/">sshd</a>(8) reads it as root. Additionally, this file must be owned by the user, and must not have write permissions for anyone else. The recommended permission for most machines is read/write for the user, and not accessible by others.  </dd> 
<dt>~/.shosts</dt> 
<dd>This file is used in exactly the same way as .rhosts, but allows host-based authentication without permitting login with rlogin/rsh.  </dd> 
<dt>~/.ssh/</dt> 
<dd>This directory is the default location for all user-specific configuration and authentication information. There is no general requirement to keep the entire contents of this directory secret, but the recommended permissions are read/write/execute for the user, and not accessible by others.  </dd> 
<dt>~/.ssh/authorized_keys</dt> 
<dd>Lists the public keys (DSA, ECDSA, Ed25519, RSA) that can be used for logging in as this user. The format of this file is described in the <a href="/docs/linux/man/8-sshd/">sshd</a>(8) manual page. This file is not highly sensitive, but the recommended permissions are read/write for the user, and not accessible by others.  </dd> 
<dt>~/.ssh/config</dt> 
<dd>This is the per-user configuration file. The file format and configuration options are described in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5). Because of the potential for abuse, this file must have strict permissions: read/write for the user, and not writable by others. It may be group-writable provided that the group in question contains only the user.  </dd> 
<dt>~/.ssh/environment</dt> 
<dd>Contains additional definitions for environment variables; see ENVIRONMENT, above.  </dd> 
<dt>~/.ssh/identity</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_dsa</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ecdsa</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ed25519</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_rsa</dt> 
<dd>Contains the private key for authentication. These files contain sensitive data and should be readable by the user but not accessible by others (read/write/execute). <code>ssh</code> will simply ignore a private key file if it is accessible by others. It is possible to specify a passphrase when generating the key which will be used to encrypt the sensitive part of this file using 3DES.  </dd> 
<dt>~/.ssh/identity.pub</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_dsa.pub</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ecdsa.pub</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_ed25519.pub</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ssh/id_rsa.pub</dt> 
<dd>Contains the public key for authentication. These files are not sensitive and can (but need not) be readable by anyone.  </dd> 
<dt>~/.ssh/known_hosts</dt> 
<dd>Contains a list of host keys for all hosts the user has logged into that are not already in the systemwide list of known host keys. See <a href="/docs/linux/man/8-sshd/">sshd</a>(8) for further details of the format of this file.  </dd> 
<dt>~/.ssh/rc</dt> 
<dd>Commands in this file are executed by <code>ssh</code> when the user logs in, just before the user's shell (or command) is started. See the <a href="/docs/linux/man/8-sshd/">sshd</a>(8) manual page for more information.  </dd> 
<dt>/etc/hosts.equiv</dt> 
<dd>This file is for host-based authentication (see above). It should only be writable by root.  </dd> 
<dt>/etc/ssh/shosts.equiv</dt> 
<dd>This file is used in exactly the same way as hosts.equiv, but allows host-based authentication without permitting login with rlogin/rsh.  </dd> 
<dt>/etc/ssh/ssh_config</dt> 
<dd>Systemwide configuration file. The file format and configuration options are described in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5).  </dd> 
<dt>/etc/ssh/ssh_host_key</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_dsa_key</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_ecdsa_key</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_ed25519_key</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_rsa_key</dt> 
<dd>These files contain the private parts of the host keys and are used for host-based authentication.  </dd> 
<dt>/etc/ssh/ssh_known_hosts</dt> 
<dd>Systemwide list of known host keys. This file should be prepared by the system administrator to contain the public host keys of all machines in the organization. It should be world-readable. See <a href="/docs/linux/man/8-sshd/">sshd</a>(8) for further details of the format of this file.  </dd> 
<dt>/etc/ssh/sshrc</dt> 
<dd>Commands in this file are executed by <code>ssh</code> when the user logs in, just before the user's shell (or command) is started. See the <a href="/docs/linux/man/8-sshd/">sshd</a>(8) manual page for more information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>ssh</code> exits with the exit status of the remote command or with 255 if an error occurred.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-scp/">scp</a>(1), <a href="/docs/linux/man/1-sftp/">sftp</a>(1), <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), <a href="/docs/linux/man/1-ssh-argv0/">ssh-argv0</a>(1), <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1), <a href="/docs/linux/man/1-ssh-keyscan/">ssh-keyscan</a>(1), <a href="/docs/linux/man/4-tun/">tun</a>(4), <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5), <a href="/docs/linux/man/8-ssh-keysign/">ssh-keysign</a>(8), <a href="/docs/linux/man/8-sshd/">sshd</a>(8)</p> <h2>STANDARDS</h2>
<p><cite>S. Lehtinen and C. Lonvick, The Secure Shell (SSH) Protocol Assigned Numbers, RFC 4250, January 2006.</cite></p>
<p><cite>T. Ylonen and C. Lonvick, The Secure Shell (SSH) Protocol Architecture, RFC 4251, January 2006.</cite></p>
<p><cite>T. Ylonen and C. Lonvick, The Secure Shell (SSH) Authentication Protocol, RFC 4252, January 2006.</cite></p>
<p><cite>T. Ylonen and C. Lonvick, The Secure Shell (SSH) Transport Layer Protocol, RFC 4253, January 2006.</cite></p>
<p><cite>T. Ylonen and C. Lonvick, The Secure Shell (SSH) Connection Protocol, RFC 4254, January 2006.</cite></p>
<p><cite>J. Schlyter and W. Griffin, Using DNS to Securely Publish Secure Shell (SSH) Key Fingerprints, RFC 4255, January 2006.</cite></p>
<p><cite>F. Cusack and M. Forssen, Generic Message Exchange Authentication for the Secure Shell Protocol (SSH), RFC 4256, January 2006.</cite></p>
<p><cite>J. Galbraith and P. Remaker, The Secure Shell (SSH) Session Channel Break Extension, RFC 4335, January 2006.</cite></p>
<p><cite>M. Bellare, T. Kohno, and C. Namprempre, The Secure Shell (SSH) Transport Layer Encryption Modes, RFC 4344, January 2006.</cite></p>
<p><cite>B. Harris, Improved Arcfour Modes for the Secure Shell (SSH) Transport Layer Protocol, RFC 4345, January 2006.</cite></p>
<p><cite>M. Friedl, N. Provos, and W. Simpson, Diffie-Hellman Group Exchange for the Secure Shell (SSH) Transport Layer Protocol, RFC 4419, March 2006.</cite></p>
<p><cite>J. Galbraith and R. Thayer, The Secure Shell (SSH) Public Key File Format, RFC 4716, November 2006.</cite></p>
<p><cite>D. Stebila and J. Green, Elliptic Curve Algorithm Integration in the Secure Shell Transport Layer, RFC 5656, December 2009.</cite></p>
<p><cite>A. Perrig and D. Song, Hash Visualization: a New Technique to improve Real-World Security, 1999, International Workshop on Cryptographic Techniques and E-Commerce (CrypTEC '99).</cite></p> <h2>AUTHORS</h2>
<p>OpenSSH is a derivative of the original and free ssh 1.2.12 release by Tatu Ylonen. Aaron Campbell, Bob Beck, Markus Friedl, Niels Provos, Theo de Raadt and Dug Song removed many bugs, re-added newer features and created OpenSSH. Markus Friedl contributed the support for SSH protocol versions 1.5 and 2.0.</p>
