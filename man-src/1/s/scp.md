---

title: "scp(1)"
name: "scp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scp/"
description: "scp – OpenSSH secure file copy"
---

<p><code>scp</code> – OpenSSH secure file copy</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>scp</code></td> <td>[<code>-346ABCOpqRrsTv</code>] [<code>-c</code> <var>cipher</var>] [<code>-D</code> <var>sftp_server_path</var>] [<code>-F</code> <var>ssh_config</var>] [<code>-i</code> <var>identity_file</var>] [<code>-J</code> <var>destination</var>] [<code>-l</code> <var>limit</var>] [<code>-o</code> <var>ssh_option</var>] [<code>-P</code> <var>port</var>] [<code>-S</code> <var>program</var>] [<code>-X</code> <var>sftp_option</var>] <var>source ... target</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>scp</code> copies files between hosts on a network.</p>
<p><code>scp</code> uses the SFTP protocol over an <a href="/docs/linux/man/1-ssh/">ssh</a>(1) connection for data transfer, and uses the same authentication and provides the same security as a login session.</p>
<p><code>scp</code> will ask for passwords or passphrases if they are needed for authentication.</p>
<p>The <var>source</var> and <var>target</var> may be specified as a local pathname, a remote host with optional path in the form [user@]host:[path], or a URI in the form scp://[user@]host[:port][/path]. Local file names can be made explicit using absolute or relative pathnames to avoid <code>scp</code> treating file names containing ‘:’ as host specifiers.</p>
<p>When copying between two remote hosts, if the URI format is used, a <var>port</var> cannot be specified on the <var>target</var> if the <code>-R</code> option is used.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-3</code></dt> 
<dd>Copies between two remote hosts are transferred through the local host. This mode is the default, but see also the <code>-R</code> option for copying data directly between two remote hosts. Note that when using the legacy SCP protocol (via the <code>-O</code> flag), this option selects batch mode for the second host as <code>scp</code> cannot ask for passwords or passphrases for both hosts.</dd> 
<dt><code>-4</code></dt> 
<dd>Forces <code>scp</code> to use IPv4 addresses only.</dd> 
<dt><code>-6</code></dt> 
<dd>Forces <code>scp</code> to use IPv6 addresses only.</dd> 
<dt><code>-A</code></dt> 
<dd>Allows forwarding of <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) to the remote system. The default is not to forward an authentication agent.</dd> 
<dt><code>-B</code></dt> 
<dd>Selects batch mode (prevents asking for passwords or passphrases).</dd> 
<dt><code>-C</code></dt> 
<dd>Compression enable. Passes the <code>-C</code> flag to <a href="/docs/linux/man/1-ssh/">ssh</a>(1) to enable compression.</dd> 
<dt><code>-c</code> <var>cipher</var></dt> 
<dd>Selects the cipher to use for encrypting the data transfer. This option is directly passed to <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</dd> 
<dt><code>-D</code> <var>sftp_server_path</var></dt> 
<dd>Connect directly to a local SFTP server program rather than a remote one via <a href="/docs/linux/man/1-ssh/">ssh</a>(1). This option may be useful in debugging the client and server.</dd> 
<dt><code>-F</code> <var>ssh_config</var></dt> 
<dd>Specifies an alternative per-user configuration file for <code>ssh</code>. This option is directly passed to <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</dd> 
<dt><code>-i</code> <var>identity_file</var></dt> 
<dd>Selects the file from which the identity (private key) for public key authentication is read. This option is directly passed to <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</dd> 
<dt><code>-J</code> <var>destination</var></dt> 
<dd>Connect to the target host by first making an <code>scp</code> connection to the jump host described by <var>destination</var> and then establishing a TCP forwarding to the ultimate destination from there. Multiple jump hops may be specified separated by comma characters. This is a shortcut to specify a <code>ProxyJump</code> configuration directive. This option is directly passed to <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</dd> 
<dt><code>-l</code> <var>limit</var></dt> 
<dd>Limits the used bandwidth, specified in Kbit/s.</dd> 
<dt><code>-O</code></dt> 
<dd>Use the legacy SCP protocol for file transfers instead of the SFTP protocol. Forcing the use of the SCP protocol may be necessary for servers that do not implement SFTP, for backwards-compatibility for particular filename wildcard patterns and for expanding paths with a ‘~’ prefix for older SFTP servers.</dd> 
<dt><code>-o</code> <var>ssh_option</var></dt> 
<dd>Can be used to pass options to <code>ssh</code> in the format used in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5). This is useful for specifying options for which there is no separate <code>scp</code> command-line flag. For full details of the options listed below, and their possible values, see <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5).  <dl> 
<dt>AddKeysToAgent</dt> <dd style="width: auto;"> </dd> 
<dt>AddressFamily</dt> <dd style="width: auto;"> </dd> 
<dt>BatchMode</dt> <dd style="width: auto;"> </dd> 
<dt>BindAddress</dt> <dd style="width: auto;"> </dd> 
<dt>BindInterface</dt> <dd style="width: auto;"> </dd> 
<dt>CASignatureAlgorithms</dt> <dd style="width: auto;"> </dd> 
<dt>CanonicalDomains</dt> <dd style="width: auto;"> </dd> 
<dt>CanonicalizeFallbackLocal</dt> <dd style="width: auto;"> </dd> 
<dt>CanonicalizeHostname</dt> <dd style="width: auto;"> </dd> 
<dt>CanonicalizeMaxDots</dt> <dd style="width: auto;"> </dd> 
<dt>CanonicalizePermittedCNAMEs</dt> <dd style="width: auto;"> </dd> 
<dt>CertificateFile</dt> <dd style="width: auto;"> </dd> 
<dt>ChannelTimeout</dt> <dd style="width: auto;"> </dd> 
<dt>CheckHostIP</dt> <dd style="width: auto;"> </dd> 
<dt>Ciphers</dt> <dd style="width: auto;"> </dd> 
<dt>ClearAllForwardings</dt> <dd style="width: auto;"> </dd> 
<dt>Compression</dt> <dd style="width: auto;"> </dd> 
<dt>ConnectTimeout</dt> <dd style="width: auto;"> </dd> 
<dt>ConnectionAttempts</dt> <dd style="width: auto;"> </dd> 
<dt>ControlMaster</dt> <dd style="width: auto;"> </dd> 
<dt>ControlPath</dt> <dd style="width: auto;"> </dd> 
<dt>ControlPersist</dt> <dd style="width: auto;"> </dd> 
<dt>DynamicForward</dt> <dd style="width: auto;"> </dd> 
<dt>EnableEscapeCommandline</dt> <dd style="width: auto;"> </dd> 
<dt>EnableSSHKeysign</dt> <dd style="width: auto;"> </dd> 
<dt>EscapeChar</dt> <dd style="width: auto;"> </dd> 
<dt>ExitOnForwardFailure</dt> <dd style="width: auto;"> </dd> 
<dt>FingerprintHash</dt> <dd style="width: auto;"> </dd> 
<dt>ForkAfterAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>ForwardAgent</dt> <dd style="width: auto;"> </dd> 
<dt>ForwardX11</dt> <dd style="width: auto;"> </dd> 
<dt>ForwardX11Timeout</dt> <dd style="width: auto;"> </dd> 
<dt>ForwardX11Trusted</dt> <dd style="width: auto;"> </dd> 
<dt>GSSAPIAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>GSSAPIDelegateCredentials</dt> <dd style="width: auto;"> </dd> 
<dt>GatewayPorts</dt> <dd style="width: auto;"> </dd> 
<dt>GlobalKnownHostsFile</dt> <dd style="width: auto;"> </dd> 
<dt>HashKnownHosts</dt> <dd style="width: auto;"> </dd> 
<dt>Host</dt> <dd style="width: auto;"> </dd> 
<dt>HostKeyAlgorithms</dt> <dd style="width: auto;"> </dd> 
<dt>HostKeyAlias</dt> <dd style="width: auto;"> </dd> 
<dt>HostbasedAcceptedAlgorithms</dt> <dd style="width: auto;"> </dd> 
<dt>HostbasedAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>Hostname</dt> <dd style="width: auto;"> </dd> 
<dt>IPQoS</dt> <dd style="width: auto;"> </dd> 
<dt>IdentitiesOnly</dt> <dd style="width: auto;"> </dd> 
<dt>IdentityAgent</dt> <dd style="width: auto;"> </dd> 
<dt>IdentityFile</dt> <dd style="width: auto;"> </dd> 
<dt>IgnoreUnknown</dt> <dd style="width: auto;"> </dd> 
<dt>Include</dt> <dd style="width: auto;"> </dd> 
<dt>KbdInteractiveAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>KbdInteractiveDevices</dt> <dd style="width: auto;"> </dd> 
<dt>KexAlgorithms</dt> <dd style="width: auto;"> </dd> 
<dt>KnownHostsCommand</dt> <dd style="width: auto;"> </dd> 
<dt>LocalCommand</dt> <dd style="width: auto;"> </dd> 
<dt>LocalForward</dt> <dd style="width: auto;"> </dd> 
<dt>LogLevel</dt> <dd style="width: auto;"> </dd> 
<dt>LogVerbose</dt> <dd style="width: auto;"> </dd> 
<dt>MACs</dt> <dd style="width: auto;"> </dd> 
<dt>NoHostAuthenticationForLocalhost</dt> <dd style="width: auto;"> </dd> 
<dt>NumberOfPasswordPrompts</dt> <dd style="width: auto;"> </dd> 
<dt>ObscureKeystrokeTiming</dt> <dd style="width: auto;"> </dd> 
<dt>PKCS11Provider</dt> <dd style="width: auto;"> </dd> 
<dt>PasswordAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>PermitLocalCommand</dt> <dd style="width: auto;"> </dd> 
<dt>PermitRemoteOpen</dt> <dd style="width: auto;"> </dd> 
<dt>Port</dt> <dd style="width: auto;"> </dd> 
<dt>PreferredAuthentications</dt> <dd style="width: auto;"> </dd> 
<dt>ProxyCommand</dt> <dd style="width: auto;"> </dd> 
<dt>ProxyJump</dt> <dd style="width: auto;"> </dd> 
<dt>ProxyUseFdpass</dt> <dd style="width: auto;"> </dd> 
<dt>PubkeyAcceptedAlgorithms</dt> <dd style="width: auto;"> </dd> 
<dt>PubkeyAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>RekeyLimit</dt> <dd style="width: auto;"> </dd> 
<dt>RemoteCommand</dt> <dd style="width: auto;"> </dd> 
<dt>RemoteForward</dt> <dd style="width: auto;"> </dd> 
<dt>RequestTTY</dt> <dd style="width: auto;"> </dd> 
<dt>RequiredRSASize</dt> <dd style="width: auto;"> </dd> 
<dt>RevokedHostKeys</dt> <dd style="width: auto;"> </dd> 
<dt>SecurityKeyProvider</dt> <dd style="width: auto;"> </dd> 
<dt>SendEnv</dt> <dd style="width: auto;"> </dd> 
<dt>ServerAliveCountMax</dt> <dd style="width: auto;"> </dd> 
<dt>ServerAliveInterval</dt> <dd style="width: auto;"> </dd> 
<dt>SessionType</dt> <dd style="width: auto;"> </dd> 
<dt>SetEnv</dt> <dd style="width: auto;"> </dd> 
<dt>StdinNull</dt> <dd style="width: auto;"> </dd> 
<dt>StreamLocalBindMask</dt> <dd style="width: auto;"> </dd> 
<dt>StreamLocalBindUnlink</dt> <dd style="width: auto;"> </dd> 
<dt>StrictHostKeyChecking</dt> <dd style="width: auto;"> </dd> 
<dt>SyslogFacility</dt> <dd style="width: auto;"> </dd> 
<dt>TCPKeepAlive</dt> <dd style="width: auto;"> </dd> 
<dt>Tag</dt> <dd style="width: auto;"> </dd> 
<dt>Tunnel</dt> <dd style="width: auto;"> </dd> 
<dt>TunnelDevice</dt> <dd style="width: auto;"> </dd> 
<dt>UpdateHostKeys</dt> <dd style="width: auto;"> </dd> 
<dt>User</dt> <dd style="width: auto;"> </dd> 
<dt>UserKnownHostsFile</dt> <dd style="width: auto;"> </dd> 
<dt>VerifyHostKeyDNS</dt> <dd style="width: auto;"> </dd> 
<dt>VisualHostKey</dt> <dd style="width: auto;"> </dd> 
<dt>XAuthLocation</dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt><code>-P</code> <var>port</var></dt> 
<dd>Specifies the port to connect to on the remote host. Note that this option is written with a capital ‘P’, because <code>-p</code> is already reserved for preserving the times and mode bits of the file.</dd> 
<dt><code>-p</code></dt> 
<dd>Preserves modification times, access times, and file mode bits from the source file.</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode: disables the progress meter as well as warning and diagnostic messages from <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</dd> 
<dt><code>-R</code></dt> 
<dd>Copies between two remote hosts are transferred through the local host by default. This option instead copies between two remote hosts by connecting to the origin host and executing <code>scp</code> there. This requires that <code>scp</code> running on the origin host can authenticate to the destination host without requiring a password.</dd> 
<dt><code>-r</code></dt> 
<dd>Recursively copy entire directories. Note that <code>scp</code> follows symbolic links encountered in the tree traversal.</dd> 
<dt><code>-S</code> <var>program</var></dt> 
<dd>Name of <var>program</var> to use for the encrypted connection. The program must understand <a href="/docs/linux/man/1-ssh/">ssh</a>(1) options.</dd> 
<dt><code>-T</code></dt> 
<dd>Disable strict filename checking. By default when copying files from a remote host to a local directory <code>scp</code> checks that the received filenames match those requested on the command-line to prevent the remote end from sending unexpected or unwanted files. Because of differences in how various operating systems and shells interpret filename wildcards, these checks may cause wanted files to be rejected. This option disables these checks at the expense of fully trusting that the server will not send unexpected filenames.</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose mode. Causes <code>scp</code> and <a href="/docs/linux/man/1-ssh/">ssh</a>(1) to print debugging messages about their progress. This is helpful in debugging connection, authentication, and configuration problems.</dd> 
<dt><code>-X</code> <var>sftp_option</var></dt> 
<dd>Specify an option that controls aspects of SFTP protocol behaviour. The valid options are: <dl> 
<dt><code>nrequests</code>=<var>value</var></dt> 
<dd>Controls how many concurrent SFTP read or write requests may be in progress at any point in time during a download or upload. By default 64 requests may be active concurrently.</dd> 
<dt><code>buffer</code>=<var>value</var></dt> 
<dd>Controls the maximum buffer size for a single SFTP read/write operation used during download or upload. By default a 32KB buffer is used.</dd> </dl> </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>scp</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sftp/">sftp</a>(1), <a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1), <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5), <a href="/docs/linux/man/8-sftp-server/">sftp-server</a>(8), <a href="/docs/linux/man/8-sshd/">sshd</a>(8)</p> <h2>HISTORY</h2>
<p><code>scp</code> is based on the rcp program in BSD source code from the Regents of the University of California.</p>
<p>Since OpenSSH 9.0, <code>scp</code> has used the SFTP protocol for transfers by default.</p> <h2>AUTHORS</h2>
<p>Timo Rinne &lt;<a href="mailto:tri@iki.fi">tri@iki.fi</a>&gt; <br/> Tatu Ylonen &lt;<a href="mailto:ylo@cs.hut.fi">ylo@cs.hut.fi</a>&gt;</p> <h2>CAVEATS</h2>
<p>The legacy SCP protocol (selected by the <code>-O</code> flag) requires execution of the remote user's shell to perform <a href="/docs/linux/man/3-glob/">glob</a>(3) pattern matching. This requires careful quoting of any characters that have special meaning to the remote shell, such as quote characters.</p>
