---
title: "sshd_config(5)"
name: "sshd_config"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sshd_config/"
description: "sshd_config – OpenSSH daemon configuration file"
---

<p><code>sshd_config</code> – OpenSSH daemon configuration file</p> <h2>DESCRIPTION</h2>
<p><a href="/docs/linux/man/8-sshd/">sshd</a>(8) reads configuration data from /etc/ssh/sshd_config (or the file specified with <code>-f</code> on the command line). The file contains keyword-argument pairs, one per line. Unless noted otherwise, for each keyword, the first obtained value will be used. Lines starting with ‘<code>#</code>’ and empty lines are interpreted as comments. Arguments may optionally be enclosed in double quotes (&quot;) in order to represent arguments containing spaces.</p>
<p>Note that the Debian <code>openssh-server</code> package sets several options as standard in /etc/ssh/sshd_config which are not the default in <a href="/docs/linux/man/8-sshd/">sshd</a>(8):</p>

<ul> <li><code>Include /etc/ssh/sshd_config.d/*.conf</code></li> <li><code>KbdInteractiveAuthentication</code> no</li> <li><code>X11Forwarding</code> yes</li> <li><code>PrintMotd</code> no</li> <li><code>AcceptEnv</code> LANG LC_* COLORTERM NO_COLOR</li> <li><code>Subsystem</code> sftp /usr/lib/openssh/sftp-server</li> <li><code>UsePAM</code> yes</li>
</ul>
<p>/etc/ssh/sshd_config.d/*.conf files are included at the start of the configuration file, so options set there will override those in /etc/ssh/sshd_config.</p>
<p>The possible keywords and their meanings are as follows (note that keywords are case-insensitive and arguments are case-sensitive):</p>
<dl> 
<dt><code>AcceptEnv</code></dt> 
<dd>Specifies what environment variables sent by the client will be copied into the session's <a href="/docs/linux/man/7-environ/">environ</a>(7). See <code>SendEnv</code> and <code>SetEnv</code> in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for how to configure the client. The <code>TERM</code> environment variable is always accepted whenever the client requests a pseudo-terminal as it is required by the protocol. Variables are specified by name, which may contain the wildcard characters ‘<code>*</code>’ and ‘<code>?</code>’. Multiple environment variables may be separated by whitespace or spread across multiple <code>AcceptEnv</code> directives. Be warned that some environment variables could be used to bypass restricted user environments. For this reason, care should be taken in the use of this directive. The default is not to accept any environment variables.</dd> 
<dt><code>AddressFamily</code></dt> 
<dd>Specifies which address family should be used by <a href="/docs/linux/man/8-sshd/">sshd</a>(8). Valid arguments are <code>any</code> (the default), <code>inet</code> (use IPv4 only), or <code>inet6</code> (use IPv6 only).</dd> 
<dt><code>AllowAgentForwarding</code></dt> 
<dd>Specifies whether <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) forwarding is permitted. The default is <code>yes</code>. Note that disabling agent forwarding does not improve security unless users are also denied shell access, as they can always install their own forwarders.</dd> 
<dt><code>AllowGroups</code></dt> 
<dd>This keyword can be followed by a list of group name patterns, separated by spaces. If specified, login is allowed only for users whose primary group or supplementary group list matches one of the patterns. Only group names are valid; a numerical group ID is not recognized. By default, login is allowed for all groups. <code>AllowGroups</code> is not consulted for groups matched by <code>DenyGroups</code>. <p>See PATTERNS in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for more information on patterns. This keyword may appear multiple times in <code>sshd_config</code> with each instance appending to the list.</p> </dd> 
<dt><code>AllowStreamLocalForwarding</code></dt> 
<dd>Specifies whether StreamLocal (Unix-domain socket) forwarding is permitted. The available options are <code>yes</code> (the default) or <code>all</code> to allow StreamLocal forwarding, <code>no</code> to prevent all StreamLocal forwarding, <code>local</code> to allow local (from the perspective of <a href="/docs/linux/man/1-ssh/">ssh</a>(1)) forwarding only or <code>remote</code> to allow remote forwarding only. Note that disabling StreamLocal forwarding does not improve security unless users are also denied shell access, as they can always install their own forwarders.</dd> 
<dt><code>AllowTcpForwarding</code></dt> 
<dd>Specifies whether TCP forwarding is permitted. The available options are <code>yes</code> (the default) or <code>all</code> to allow TCP forwarding, <code>no</code> to prevent all TCP forwarding, <code>local</code> to allow local (from the perspective of <a href="/docs/linux/man/1-ssh/">ssh</a>(1)) forwarding only or <code>remote</code> to allow remote forwarding only. Note that disabling TCP forwarding does not improve security unless users are also denied shell access, as they can always install their own forwarders.</dd> 
<dt><code>AllowUsers</code></dt> 
<dd>This keyword can be followed by a list of user name patterns, separated by spaces. If specified, login is allowed only for user names that match one of the patterns. Only user names are valid; a numerical user ID is not recognized. By default, login is allowed for all users. If the pattern takes the form USER@HOST then USER and HOST are separately checked, restricting logins to particular users from particular hosts. HOST criteria may additionally contain addresses to match in CIDR address/masklen format. <code>AllowUsers</code> is not consulted for users matched by <code>DenyUsers</code>. <p>See PATTERNS in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for more information on patterns. This keyword may appear multiple times in <code>sshd_config</code> with each instance appending to the list.</p> </dd> 
<dt><code>AuthenticationMethods</code></dt> 
<dd>Specifies the authentication methods that must be successfully completed for a user to be granted access. This option must be followed by one or more lists of comma-separated authentication method names, or by the single string <code>any</code> to indicate the default behaviour of accepting any single authentication method. If the default is overridden, then successful authentication requires completion of every method in at least one of these lists. <p>For example, &quot;publickey,password publickey,keyboard-interactive&quot; would require the user to complete public key authentication, followed by either password or keyboard interactive authentication. Only methods that are next in one or more lists are offered at each stage, so for this example it would not be possible to attempt password or keyboard-interactive authentication before public key.</p> <p>For keyboard interactive authentication it is also possible to restrict authentication to a specific device by appending a colon followed by the device identifier <code>bsdauth</code> or <code>pam</code>. depending on the server configuration. For example, &quot;keyboard-interactive:bsdauth&quot; would restrict keyboard interactive authentication to the <code>bsdauth</code> device.</p> <p>If the publickey method is listed more than once, <a href="/docs/linux/man/8-sshd/">sshd</a>(8) verifies that keys that have been used successfully are not reused for subsequent authentications. For example, &quot;publickey,publickey&quot; requires successful authentication using two different public keys.</p> <p>Note that each authentication method listed should also be explicitly enabled in the configuration.</p> <p>The available authentication methods are: &quot;gssapi-with-mic&quot;, &quot;hostbased&quot;, &quot;keyboard-interactive&quot;, &quot;none&quot; (used for access to password-less accounts when <code>PermitEmptyPasswords</code> is enabled), &quot;password&quot; and &quot;publickey&quot;.</p> </dd> 
<dt><code>AuthorizedKeysCommand</code></dt> 
<dd>Specifies a program to be used to look up the user's public keys. The program must be owned by root, not writable by group or others and specified by an absolute path. Arguments to <code>AuthorizedKeysCommand</code> accept the tokens described in the TOKENS section. If no arguments are specified then the username of the target user is used. <p>The program should produce on standard output zero or more lines of authorized_keys output (see <code>AUTHORIZED_KEYS</code> in <a href="/docs/linux/man/8-sshd/">sshd</a>(8)). <code>AuthorizedKeysCommand</code> is tried after the usual <code>AuthorizedKeysFile</code> files and will not be executed if a matching key is found there. By default, no <code>AuthorizedKeysCommand</code> is run. This command is only executed for valid users.</p> </dd> 
<dt><code>AuthorizedKeysCommandUser</code></dt> 
<dd>Specifies the user under whose account the <code>AuthorizedKeysCommand</code> is run. It is recommended to use a dedicated user that has no other role on the host than running authorized keys commands. If <code>AuthorizedKeysCommand</code> is specified but <code>AuthorizedKeysCommandUser</code> is not, then <a href="/docs/linux/man/8-sshd/">sshd</a>(8) will refuse to start.</dd> 
<dt><code>AuthorizedKeysFile</code></dt> 
<dd>Specifies the file that contains the public keys used for user authentication. The format is described in the AUTHORIZED_KEYS FILE FORMAT section of <a href="/docs/linux/man/8-sshd/">sshd</a>(8). Arguments to <code>AuthorizedKeysFile</code> may include wildcards and accept the tokens described in the TOKENS section. After expansion, <code>AuthorizedKeysFile</code> is taken to be an absolute path or one relative to the user's home directory. Multiple files may be listed, separated by whitespace. Alternately this option may be set to <code>none</code> to skip checking for user keys in files. The default is &quot;.ssh/authorized_keys .ssh/authorized_keys2&quot;. These files are only checked for valid users.</dd> 
<dt><code>AuthorizedPrincipalsCommand</code></dt> 
<dd>Specifies a program to be used to generate the list of allowed certificate principals as per <code>AuthorizedPrincipalsFile</code>. The program must be owned by root, not writable by group or others and specified by an absolute path. Arguments to <code>AuthorizedPrincipalsCommand</code> accept the tokens described in the TOKENS section. If no arguments are specified then the username of the target user is used. <p>The program should produce on standard output zero or more lines of <code>AuthorizedPrincipalsFile</code> output. If either <code>AuthorizedPrincipalsCommand</code> or <code>AuthorizedPrincipalsFile</code> is specified, then certificates offered by the client for authentication must contain a principal that is listed. By default, no <code>AuthorizedPrincipalsCommand</code> is run. This command is only executed for valid users.</p> </dd> 
<dt><code>AuthorizedPrincipalsCommandUser</code></dt> 
<dd>Specifies the user under whose account the <code>AuthorizedPrincipalsCommand</code> is run. It is recommended to use a dedicated user that has no other role on the host than running authorized principals commands. If <code>AuthorizedPrincipalsCommand</code> is specified but <code>AuthorizedPrincipalsCommandUser</code> is not, then <a href="/docs/linux/man/8-sshd/">sshd</a>(8) will refuse to start.</dd> 
<dt><code>AuthorizedPrincipalsFile</code></dt> 
<dd>Specifies a file that lists principal names that are accepted for certificate authentication. When using certificates signed by a key listed in <code>TrustedUserCAKeys</code>, this file lists names, one of which must appear in the certificate for it to be accepted for authentication. Names are listed one per line preceded by key options (as described in <code>AUTHORIZED_KEYS FILE FORMAT</code> in <a href="/docs/linux/man/8-sshd/">sshd</a>(8)). Empty lines and comments starting with ‘<code>#</code>’ are ignored. <p>Arguments to <code>AuthorizedPrincipalsFile</code> may include wildcards and accept the tokens described in the TOKENS section. After expansion, <code>AuthorizedPrincipalsFile</code> is taken to be an absolute path or one relative to the user's home directory. The default is <code>none</code>, i.e. not to use a principals file – in this case, the username of the user must appear in a certificate's principals list for it to be accepted. This file is only checked for valid users.</p> <p>Note that <code>AuthorizedPrincipalsFile</code> is only used when authentication proceeds using a CA listed in <code>TrustedUserCAKeys</code> and is not consulted for certification authorities trusted via ~/.ssh/authorized_keys, though the <code>principals=</code> key option offers a similar facility (see <a href="/docs/linux/man/8-sshd/">sshd</a>(8) for details).</p> </dd> 
<dt><code>Banner</code></dt> 
<dd>The contents of the specified file are sent to the remote user before authentication is allowed. If the argument is <code>none</code> then no banner is displayed. By default, no banner is displayed.</dd> 
<dt><code>CASignatureAlgorithms</code></dt> 
<dd>Specifies which algorithms are allowed for signing of certificates by certificate authorities (CAs). The default is: <pre>ssh-ed25519,ecdsa-sha2-nistp256,
ecdsa-sha2-nistp384,ecdsa-sha2-nistp521,
sk-ssh-ed25519@openssh.com,
sk-ecdsa-sha2-nistp256@openssh.com,
rsa-sha2-512,rsa-sha2-256,
ssh-mldsa44-ed25519@openssh.com</pre> <p>If the specified list begins with a ‘+’ character, then the specified algorithms will be appended to the default set instead of replacing them. If the specified list begins with a ‘-’ character, then the specified algorithms (including wildcards) will be removed from the default set instead of replacing them.</p> <p>Certificates signed using other algorithms will not be accepted for public key or host-based authentication.</p> </dd> 
<dt><code>ChannelTimeout</code></dt> 
<dd>Specifies whether and how quickly <a href="/docs/linux/man/8-sshd/">sshd</a>(8) should close inactive channels. Timeouts are specified as one or more “type=interval” pairs separated by whitespace, where the “type” must be the special keyword “global” or a channel type name from the list below, optionally containing wildcard characters. <p>The timeout value “interval” is specified in seconds or may use any of the units documented in the TIME FORMATS section. For example, “session=5m” would cause interactive sessions to terminate after five minutes of inactivity. Specifying a zero value disables the inactivity timeout.</p> <p>The special timeout “global” applies to all active channels, taken together. Traffic on any active channel will reset the timeout, but when the timeout expires then all open channels will be closed. Note that this global timeout is not matched by wildcards and must be specified explicitly.</p> <p>The available channel type names include:</p> <dl> 
<dt><code>agent-connection</code></dt> 
<dd>Open connections to <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1).</dd> 
<dt><code>direct-tcpip</code>, <code>direct-streamlocal@openssh.com</code></dt> 
<dd>Open TCP or Unix socket (respectively) connections that have been established from an <a href="/docs/linux/man/1-ssh/">ssh</a>(1) local forwarding, i.e. <code>LocalForward</code> or <code>DynamicForward</code>.</dd> 
<dt><code>forwarded-tcpip</code>, <code>forwarded-streamlocal@openssh.com</code></dt> 
<dd>Open TCP or Unix socket (respectively) connections that have been established to an <a href="/docs/linux/man/8-sshd/">sshd</a>(8) listening on behalf of an <a href="/docs/linux/man/1-ssh/">ssh</a>(1) remote forwarding, i.e. <code>RemoteForward</code>.</dd> 
<dt><code>session</code></dt> 
<dd>The interactive main session, including shell session, command execution, <a href="/docs/linux/man/1-scp/">scp</a>(1), <a href="/docs/linux/man/1-sftp/">sftp</a>(1), etc.</dd> 
<dt><code>tun-connection</code></dt> 
<dd>Open <code>TunnelForward</code> connections.</dd> 
<dt><code>x11-connection</code></dt> 
<dd>Open X11 forwarding sessions.</dd> </dl> <p>Note that in all the above cases, terminating an inactive session does not guarantee to remove all resources associated with the session, e.g. shell processes or X11 clients relating to the session may continue to execute.</p> <p>Moreover, terminating an inactive channel or session does not necessarily close the SSH connection, nor does it prevent a client from requesting another channel of the same type. In particular, expiring an inactive forwarding session does not prevent another identical forwarding from being subsequently created.</p> <p>The default is not to expire channels of any type for inactivity.</p> </dd> 
<dt><code>ChrootDirectory</code></dt> 
<dd>Specifies the pathname of a directory to <a href="/docs/linux/man/2-chroot/">chroot</a>(2) to after authentication. At session startup <a href="/docs/linux/man/8-sshd/">sshd</a>(8) checks that all components of the pathname are root-owned directories which are not writable by group or others. After the chroot, <a href="/docs/linux/man/8-sshd/">sshd</a>(8) changes the working directory to the user's home directory. Arguments to <code>ChrootDirectory</code> accept the tokens described in the TOKENS section. <p>The <code>ChrootDirectory</code> must contain the necessary files and directories to support the user's session. For an interactive session this requires at least a shell, typically <a href="/docs/linux/man/1-sh/">sh</a>(1), and basic /dev nodes such as <a href="/docs/linux/man/4-null/">null</a>(4), <a href="/docs/linux/man/4-zero/">zero</a>(4), stdin(4), stdout(4), stderr(4), and <a href="/docs/linux/man/4-tty/">tty</a>(4) devices. For file transfer sessions using SFTP no additional configuration of the environment is necessary if the in-process sftp-server is used, though sessions which use logging may require /dev/log inside the chroot directory on some operating systems (see <a href="/docs/linux/man/8-sftp-server/">sftp-server</a>(8) for details).</p> <p>For safety, it is very important that the directory hierarchy be prevented from modification by other processes on the system (especially those outside the jail). Misconfiguration can lead to unsafe environments which <a href="/docs/linux/man/8-sshd/">sshd</a>(8) cannot detect.</p> <p>The default is <code>none</code>, indicating not to <a href="/docs/linux/man/2-chroot/">chroot</a>(2).</p> </dd> 
<dt><code>Ciphers</code></dt> 
<dd>Specifies the ciphers allowed. Multiple ciphers must be comma-separated. If the specified list begins with a ‘+’ character, then the specified ciphers will be appended to the default set instead of replacing them. If the specified list begins with a ‘-’ character, then the specified ciphers (including wildcards) will be removed from the default set instead of replacing them. If the specified list begins with a ‘^’ character, then the specified ciphers will be placed at the head of the default set. <p>The supported ciphers are:</p>  <ul> <li>3des-cbc</li> <li>aes128-cbc</li> <li>aes192-cbc</li> <li>aes256-cbc</li> <li>aes128-ctr</li> <li>aes192-ctr</li> <li>aes256-ctr</li> <li>aes128-gcm@openssh.com</li> <li>aes256-gcm@openssh.com</li> <li>chacha20-poly1305@openssh.com</li> </ul> <p>The default is:</p> <pre>chacha20-poly1305@openssh.com,
aes128-gcm@openssh.com,aes256-gcm@openssh.com,
aes128-ctr,aes192-ctr,aes256-ctr</pre> <p>The list of available ciphers may also be obtained using &quot;ssh -Q cipher&quot;.</p> </dd> 
<dt><code>ClientAliveCountMax</code></dt> 
<dd>Sets the number of client alive messages which may be sent without <a href="/docs/linux/man/8-sshd/">sshd</a>(8) receiving any messages back from the client. If this threshold is reached while client alive messages are being sent, sshd will disconnect the client, terminating the session. It is important to note that the use of client alive messages is very different from <code>TCPKeepAlive</code>. The client alive messages are sent through the encrypted channel and therefore will not be spoofable. The TCP keepalive option enabled by <code>TCPKeepAlive</code> is spoofable. The client alive mechanism is valuable when the client or server depend on knowing when a connection has become unresponsive. <p>The default value is 3. If <code>ClientAliveInterval</code> is set to 15, and <code>ClientAliveCountMax</code> is left at the default, unresponsive SSH clients will be disconnected after approximately 45 seconds. Setting a zero <code>ClientAliveCountMax</code> disables connection termination.</p> </dd> 
<dt><code>ClientAliveInterval</code></dt> 
<dd>Sets a timeout interval in seconds after which if no data has been received from the client, <a href="/docs/linux/man/8-sshd/">sshd</a>(8) will send a message through the encrypted channel to request a response from the client. The default is 0, indicating that these messages will not be sent to the client.</dd> 
<dt><code>Compression</code></dt> 
<dd>Specifies whether compression is enabled after the user has authenticated successfully. The argument must be <code>yes</code>, <code>delayed</code> (a legacy synonym for <code>yes</code>) or <code>no</code>. The default is <code>yes</code>. <p>Compression applies to all traffic that flows over the SSH connection. If untrusted traffic (such as an open port-forward) is permitted over the connection alongside trusted traffic, then compression may leak information about session contents. For this reason, it is not recommended to enable compression for connections that share trusted and untrusted traffic.</p> </dd> 
<dt><code>DebianBanner</code></dt> 
<dd>Specifies whether the distribution-specified extra version suffix is included during initial protocol handshake. The default is <code>yes</code>.</dd> 
<dt><code>DenyGroups</code></dt> 
<dd>This keyword can be followed by a list of group name patterns, separated by spaces. Login is disallowed for users whose primary group or supplementary group list matches one of the patterns. Only group names are valid; a numerical group ID is not recognized. By default, login is allowed for all groups. <code>AllowGroups</code> is not consulted for groups matched by <code>DenyGroups</code>. <p>See PATTERNS in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for more information on patterns. This keyword may appear multiple times in <code>sshd_config</code> with each instance appending to the list.</p> </dd> 
<dt><code>DenyUsers</code></dt> 
<dd>This keyword can be followed by a list of user name patterns, separated by spaces. Login is disallowed for user names that match one of the patterns. Only user names are valid; a numerical user ID is not recognized. By default, login is allowed for all users. If the pattern takes the form USER@HOST then USER and HOST are separately checked, restricting logins to particular users from particular hosts. HOST criteria may additionally contain addresses to match in CIDR address/masklen format. <code>AllowUsers</code> is not consulted for users matched by <code>DenyUsers</code>. <p>See PATTERNS in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for more information on patterns. This keyword may appear multiple times in <code>sshd_config</code> with each instance appending to the list.</p> </dd> 
<dt><code>DisableForwarding</code></dt> 
<dd>Disables all forwarding features, including X11, <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), TCP and StreamLocal. This option overrides all other forwarding-related options and may simplify restricted configurations.</dd> 
<dt><code>ExposeAuthInfo</code></dt> 
<dd>Writes a temporary file containing a list of authentication methods and public credentials (e.g. keys) used to authenticate the user. The location of the file is exposed to the user session through the <code>SSH_USER_AUTH</code> environment variable. The default is <code>no</code>.</dd> 
<dt><code>FingerprintHash</code></dt> 
<dd>Specifies the hash algorithm used when logging key fingerprints. Valid options are: <code>md5</code> and <code>sha256</code>. The default is <code>sha256</code>.</dd> 
<dt><code>ForceCommand</code></dt> 
<dd>Forces the execution of the command specified by <code>ForceCommand</code>, ignoring any command supplied by the client and ~/.ssh/rc if present. The command is invoked by using the user's login shell with the -c option. This applies to shell, command, or subsystem execution. It is most useful inside a <code>Match</code> block. The command originally supplied by the client is available in the <code>SSH_ORIGINAL_COMMAND</code> environment variable. Specifying a command of <code>internal-sftp</code> will force the use of an in-process SFTP server that requires no support files when used with <code>ChrootDirectory</code>. The default is <code>none</code>. <p>This directive does not limit other kinds of access that a client may request via their connection, such as TCP, agent, socket or X11 forwarding. If these are not desired, then they must be explicitly disabled, either individually via their respective options or all together using the <code>DisableForwarding</code> option.</p> </dd> 
<dt><code>GatewayPorts</code></dt> 
<dd>Specifies whether remote hosts are allowed to connect to ports forwarded for the client. By default, <a href="/docs/linux/man/8-sshd/">sshd</a>(8) binds remote port forwardings to the loopback address. This prevents other remote hosts from connecting to forwarded ports. <code>GatewayPorts</code> can be used to specify that sshd should allow remote port forwardings to bind to non-loopback addresses, thus allowing other hosts to connect. The argument may be <code>no</code> to force remote port forwardings to be available to the local host only, <code>yes</code> to force remote port forwardings to bind to the wildcard address, or <code>clientspecified</code> to allow the client to select the address to which the forwarding is bound. The default is <code>no</code>.</dd> 
<dt><code>GSSAPIAuthentication</code></dt> 
<dd>Specifies whether user authentication based on GSSAPI is allowed. The default is <code>no</code>.</dd> 
<dt><code>GSSAPICleanupCredentials</code></dt> 
<dd>Specifies whether to automatically destroy the user's credentials cache on logout. The default is <code>yes</code>.</dd> 
<dt><code>GSSAPIDelegateCredentials</code></dt> 
<dd>Accept delegated credentials on the server side. The default is <code>yes</code>.</dd> 
<dt><code>GSSAPIStrictAcceptorCheck</code></dt> 
<dd>Determines whether to be strict about the identity of the GSSAPI acceptor a client authenticates against. If set to <code>yes</code> then the client must authenticate against the host service on the current hostname. If set to <code>no</code> then the client may authenticate against any service key stored in the machine's default store. This facility is provided to assist with operation on multi homed machines. The default is <code>yes</code>. This option may not be effective in Windows Active Directory environments.</dd> 
<dt><code>HostbasedAcceptedAlgorithms</code></dt> 
<dd>Specifies the signature algorithms that will be accepted for hostbased authentication as a list of comma-separated patterns. Alternately if the specified list begins with a ‘+’ character, then the specified signature algorithms will be appended to the default set instead of replacing them. If the specified list begins with a ‘-’ character, then the specified signature algorithms (including wildcards) will be removed from the default set instead of replacing them. If the specified list begins with a ‘^’ character, then the specified signature algorithms will be placed at the head of the default set. The default for this option is: <pre>ssh-ed25519-cert-v01@openssh.com,
ecdsa-sha2-nistp256-cert-v01@openssh.com,
ecdsa-sha2-nistp384-cert-v01@openssh.com,
ecdsa-sha2-nistp521-cert-v01@openssh.com,
sk-ssh-ed25519-cert-v01@openssh.com,
sk-ecdsa-sha2-nistp256-cert-v01@openssh.com,
webauthn-sk-ecdsa-sha2-nistp256-cert-v01@openssh.com,
rsa-sha2-512-cert-v01@openssh.com,
rsa-sha2-256-cert-v01@openssh.com,
ssh-mldsa44-ed25519-cert-v01@openssh.com,
ssh-ed25519,
ecdsa-sha2-nistp256,ecdsa-sha2-nistp384,ecdsa-sha2-nistp521,
sk-ssh-ed25519@openssh.com,
sk-ecdsa-sha2-nistp256@openssh.com,
webauthn-sk-ecdsa-sha2-nistp256@openssh.com,
rsa-sha2-512,rsa-sha2-256,
ssh-mldsa44-ed25519@openssh.com</pre> <p>The list of available signature algorithms may also be obtained using &quot;ssh -Q HostbasedAcceptedAlgorithms&quot;. This was formerly named HostbasedAcceptedKeyTypes.</p> </dd> 
<dt><code>HostbasedAuthentication</code></dt> 
<dd>Specifies whether rhosts or /etc/hosts.equiv authentication together with successful public key client host authentication is allowed (host-based authentication). The default is <code>no</code>.</dd> 
<dt><code>HostbasedUsesNameFromPacketOnly</code></dt> 
<dd>Specifies whether or not the server will attempt to perform a reverse name lookup when matching the name in the ~/.shosts, ~/.rhosts, and /etc/hosts.equiv files during <code>HostbasedAuthentication</code>. A setting of <code>yes</code> means that <a href="/docs/linux/man/8-sshd/">sshd</a>(8) uses the name supplied by the client rather than attempting to resolve the name from the TCP connection itself. The default is <code>no</code>.</dd> 
<dt><code>HostCertificate</code></dt> 
<dd>Specifies a file containing a public host certificate. The certificate's public key must match a private host key already specified by <code>HostKey</code>. The default behaviour of <a href="/docs/linux/man/8-sshd/">sshd</a>(8) is not to load any certificates.</dd> 
<dt><code>HostKey</code></dt> 
<dd>Specifies a file containing a private host key used by SSH. The defaults are /etc/ssh/ssh_host_ecdsa_key, /etc/ssh/ssh_host_ed25519_key, /etc/ssh/ssh_host_mldsa44_ed25519_key and /etc/ssh/ssh_host_rsa_key. <p>Note that <a href="/docs/linux/man/8-sshd/">sshd</a>(8) will refuse to use a file if it is group/world-accessible and that the <code>HostKeyAlgorithms</code> option restricts which of the keys are actually used by <a href="/docs/linux/man/8-sshd/">sshd</a>(8).</p> <p>It is possible to have multiple host key files. It is also possible to specify public host key files instead. In this case operations on the private key will be delegated to an <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1).</p> </dd> 
<dt><code>HostKeyAgent</code></dt> 
<dd>Identifies the UNIX-domain socket used to communicate with an agent that has access to the private host keys. If the string &quot;SSH_AUTH_SOCK&quot; is specified, the location of the socket will be read from the <code>SSH_AUTH_SOCK</code> environment variable.</dd> 
<dt><code>HostKeyAlgorithms</code></dt> 
<dd>Specifies the host key signature algorithms that the server offers. The default for this option is: <pre>ssh-ed25519-cert-v01@openssh.com,
ecdsa-sha2-nistp256-cert-v01@openssh.com,
ecdsa-sha2-nistp384-cert-v01@openssh.com,
ecdsa-sha2-nistp521-cert-v01@openssh.com,
sk-ssh-ed25519-cert-v01@openssh.com,
sk-ecdsa-sha2-nistp256-cert-v01@openssh.com,
webauthn-sk-ecdsa-sha2-nistp256-cert-v01@openssh.com,
rsa-sha2-512-cert-v01@openssh.com,
rsa-sha2-256-cert-v01@openssh.com,
ssh-mldsa44-ed25519-cert-v01@openssh.com,
ssh-ed25519,
ecdsa-sha2-nistp256,ecdsa-sha2-nistp384,ecdsa-sha2-nistp521,
sk-ssh-ed25519@openssh.com,
sk-ecdsa-sha2-nistp256@openssh.com,
webauthn-sk-ecdsa-sha2-nistp256@openssh.com,
rsa-sha2-512,rsa-sha2-256,
ssh-mldsa44-ed25519@openssh.com</pre> <p>The list of available signature algorithms may also be obtained using &quot;ssh -Q HostKeyAlgorithms&quot;.</p> </dd> 
<dt><code>IgnoreRhosts</code></dt> 
<dd>Specifies whether to ignore per-user .rhosts and .shosts files during <code>HostbasedAuthentication</code>. The system-wide /etc/hosts.equiv and /etc/ssh/shosts.equiv are still used regardless of this setting. <p>Accepted values are <code>yes</code> (the default) to ignore all per-user files, <code>shosts-only</code> to allow the use of .shosts but to ignore .rhosts or <code>no</code> to allow both .shosts and rhosts.</p> </dd> 
<dt><code>IgnoreUserKnownHosts</code></dt> 
<dd>Specifies whether <a href="/docs/linux/man/8-sshd/">sshd</a>(8) should ignore the user's ~/.ssh/known_hosts during <code>HostbasedAuthentication</code> and use only the system-wide known hosts file /etc/ssh/ssh_known_hosts. The default is “no”.</dd> 
<dt><code>Include</code></dt> 
<dd>Include the specified configuration file(s). Multiple pathnames may be specified and each pathname may contain <a href="/docs/linux/man/7-glob/">glob</a>(7) wildcards that will be expanded and processed in lexical order. Files without absolute paths are assumed to be in /etc/ssh. An <code>Include</code> directive may appear inside a <code>Match</code> block to perform conditional inclusion.</dd> 
<dt><code>IPQoS</code></dt> 
<dd>Specifies the <i>Differentiated Services Field Codepoint</i> (DSCP) value for the connection. Accepted values are <code>af11</code>, <code>af12</code>, <code>af13</code>, <code>af21</code>, <code>af22</code>, <code>af23</code>, <code>af31</code>, <code>af32</code>, <code>af33</code>, <code>af41</code>, <code>af42</code>, <code>af43</code>, <code>cs0</code>, <code>cs1</code>, <code>cs2</code>, <code>cs3</code>, <code>cs4</code>, <code>cs5</code>, <code>cs6</code>, <code>cs7</code>, <code>ef</code>, <code>le</code>, a numeric value, or <code>none</code> to use the operating system default. This option may take one or two arguments, separated by whitespace. If one argument is specified, it is used as the packet class unconditionally. If two values are specified, the first is automatically selected for interactive sessions and the second for non-interactive sessions. The default is <code>ef</code> (Expedited Forwarding) for interactive sessions and <code>none</code> (the operating system default) for non-interactive sessions.</dd> 
<dt><code>KbdInteractiveAuthentication</code></dt> 
<dd>Specifies whether to allow keyboard-interactive authentication. The default is <code>yes</code>. The argument to this keyword must be <code>yes</code> or <code>no</code>. <code>ChallengeResponseAuthentication</code> is a deprecated alias for this.</dd> 
<dt><code>KerberosAuthentication</code></dt> 
<dd>Specifies whether the password provided by the user for <code>PasswordAuthentication</code> will be validated through the Kerberos KDC. To use this option, the server needs a Kerberos servtab which allows the verification of the KDC's identity. The default is <code>no</code>.</dd> 
<dt><code>KerberosGetAFSToken</code></dt> 
<dd>If AFS is active and the user has a Kerberos 5 TGT, attempt to acquire an AFS token before accessing the user's home directory. The default is <code>no</code>.</dd> 
<dt><code>KerberosOrLocalPasswd</code></dt> 
<dd>If password authentication through Kerberos fails then the password will be validated via any additional local mechanism such as /etc/passwd. The default is <code>yes</code>.</dd> 
<dt><code>KerberosTicketCleanup</code></dt> 
<dd>Specifies whether to automatically destroy the user's ticket cache file on logout. The default is <code>yes</code>.</dd> 
<dt><code>KexAlgorithms</code></dt> 
<dd>Specifies the permitted KEX (Key Exchange) algorithms that the server will offer to clients. The ordering of this list is not important, as the client specifies the preference order. Multiple algorithms must be comma-separated. <p>If the specified list begins with a ‘+’ character, then the specified algorithms will be appended to the default set instead of replacing them. If the specified list begins with a ‘-’ character, then the specified algorithms (including wildcards) will be removed from the default set instead of replacing them. If the specified list begins with a ‘^’ character, then the specified algorithms will be placed at the head of the default set.</p> <p>The supported algorithms are:</p>  <ul> <li>curve25519-sha256</li> <li>curve25519-sha256@libssh.org</li> <li>diffie-hellman-group1-sha1</li> <li>diffie-hellman-group14-sha1</li> <li>diffie-hellman-group14-sha256</li> <li>diffie-hellman-group16-sha512</li> <li>diffie-hellman-group18-sha512</li> <li>diffie-hellman-group-exchange-sha1</li> <li>diffie-hellman-group-exchange-sha256</li> <li>ecdh-sha2-nistp256</li> <li>ecdh-sha2-nistp384</li> <li>ecdh-sha2-nistp521</li> <li>mlkem768nistp256-sha256</li> <li>mlkem768x25519-sha256</li> <li>sntrup761x25519-sha512</li> <li>sntrup761x25519-sha512@openssh.com</li> </ul> <p>The default is:</p> <pre>mlkem768x25519-sha256,
sntrup761x25519-sha512,sntrup761x25519-sha512@openssh.com,
curve25519-sha256,curve25519-sha256@libssh.org,
ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521</pre> <p>The list of supported key exchange algorithms may also be obtained using &quot;ssh -Q KexAlgorithms&quot;.</p> </dd> 
<dt><code>ListenAddress</code></dt> 
<dd>Specifies the local addresses <a href="/docs/linux/man/8-sshd/">sshd</a>(8) should listen on. The following forms may be used:  <ul> <li><code>ListenAddress</code> <var>hostname</var>|<var>address</var> [<code>rdomain</code> <var>domain</var>]</li> <li><code>ListenAddress</code> <var>hostname</var>:<var>port</var> [<code>rdomain</code> <var>domain</var>]</li> <li><code>ListenAddress</code> <var>IPv4_address</var>:<var>port</var> [<code>rdomain</code> <var>domain</var>]</li> <li><code>ListenAddress</code> [<var>hostname</var>|<var>address</var>]:<var>port</var> [<code>rdomain</code> <var>domain</var>]</li> </ul> <p>The optional <code>rdomain</code> qualifier requests <a href="/docs/linux/man/8-sshd/">sshd</a>(8) listen in an explicit routing domain. If <var>port</var> is not specified, sshd will listen on the address and all <code>Port</code> options specified. The default is to listen on all local addresses on the current default routing domain. Multiple <code>ListenAddress</code> options are permitted.</p> <p>On Linux, routing domains are implemented using Virtual Routing and Forwarding domains (VRFs); for more information, see <a href="/docs/linux/man/8-ip-vrf/">ip-vrf</a>(8).</p> </dd> 
<dt><code>LoginGraceTime</code></dt> 
<dd>The server disconnects after this time if the user has not successfully logged in. If the value is 0, there is no time limit. The default is 120 seconds.</dd> 
<dt><code>LogLevel</code></dt> 
<dd>Gives the verbosity level that is used when logging messages from <a href="/docs/linux/man/8-sshd/">sshd</a>(8). The possible values are: QUIET, FATAL, ERROR, INFO, VERBOSE, DEBUG, DEBUG1, DEBUG2, and DEBUG3. The default is INFO. DEBUG and DEBUG1 are equivalent. DEBUG2 and DEBUG3 each specify higher levels of debugging output. Logging with a DEBUG level violates the privacy of users and is not recommended.</dd> 
<dt><code>LogVerbose</code></dt> 
<dd>Specify one or more overrides to <code>LogLevel</code>. An override consists of one or more pattern lists that matches the source file, function and line number to force detailed logging for. For example, an override pattern of: <pre>kex.c:*:1000,*:kex_exchange_identification():*,packet.c:*</pre> <p>would enable detailed logging for line 1000 of kex.c, everything in the <code>kex_exchange_identification</code>() function, and all code in the packet.c file. This option is intended for debugging and no overrides are enabled by default.</p> </dd> 
<dt><code>MACs</code></dt> 
<dd>Specifies the available MAC (message authentication code) algorithms. The MAC algorithm is used for data integrity protection. Multiple algorithms must be comma-separated. If the specified list begins with a ‘+’ character, then the specified algorithms will be appended to the default set instead of replacing them. If the specified list begins with a ‘-’ character, then the specified algorithms (including wildcards) will be removed from the default set instead of replacing them. If the specified list begins with a ‘^’ character, then the specified algorithms will be placed at the head of the default set. <p>The algorithms that contain &quot;-etm&quot; calculate the MAC after encryption (encrypt-then-mac). These are considered safer and their use recommended. The supported MACs are:</p>  <ul> <li>hmac-md5</li> <li>hmac-md5-96</li> <li>hmac-sha1</li> <li>hmac-sha1-96</li> <li>hmac-sha2-256</li> <li>hmac-sha2-512</li> <li>umac-64@openssh.com</li> <li>umac-128@openssh.com</li> <li>hmac-md5-etm@openssh.com</li> <li>hmac-md5-96-etm@openssh.com</li> <li>hmac-sha1-etm@openssh.com</li> <li>hmac-sha1-96-etm@openssh.com</li> <li>hmac-sha2-256-etm@openssh.com</li> <li>hmac-sha2-512-etm@openssh.com</li> <li>umac-64-etm@openssh.com</li> <li>umac-128-etm@openssh.com</li> </ul> <p>The default is:</p> <pre>umac-64-etm@openssh.com,umac-128-etm@openssh.com,
hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,
hmac-sha1-etm@openssh.com,
umac-64@openssh.com,umac-128@openssh.com,
hmac-sha2-256,hmac-sha2-512,hmac-sha1</pre> <p>The list of available MAC algorithms may also be obtained using &quot;ssh -Q mac&quot;.</p> </dd> 
<dt><code>Match</code></dt> 
<dd>Introduces a conditional block. If all of the criteria on the <code>Match</code> line are satisfied, the keywords on the following lines override those set in the global section of the config file, until either another <code>Match</code> line or the end of the file. If a keyword appears in multiple <code>Match</code> blocks that are satisfied, only the first instance of the keyword is applied. <p>The arguments to <code>Match</code> are one or more criteria-pattern pairs or one of the single token criteria: <code>All</code>, which matches all criteria, or <code>Invalid-User</code>, which matches when the requested user-name does not match any known account. The available criteria are <code>User</code>, <code>Group</code>, <code>Host</code>, <code>LocalAddress</code>, <code>LocalPort</code>, <code>Version</code>, <code>RDomain</code>, and <code>Address</code> (with <code>RDomain</code> representing the routing domain on which the connection was received; see <a href="/docs/linux/man/8-ip-vrf/">ip-vrf</a>(8)).</p> <p>The match patterns may consist of single entries or comma-separated lists and may use the wildcard and negation operators described in the PATTERNS section of <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5).</p> <p>The patterns in an <code>Address</code> criteria may additionally contain addresses to match in CIDR address/masklen format, such as 192.0.2.0/24 or 2001:db8::/32. Note that the mask length provided must be consistent with the address - it is an error to specify a mask length that is too long for the address or one with bits set in this host portion of the address. For example, 192.0.2.0/33 and 192.0.2.0/8, respectively.</p> <p>The <code>Version</code> keyword matches against the version string of <a href="/docs/linux/man/8-sshd/">sshd</a>(8), for example “OpenSSH_10.0”.</p> <p>Only a subset of keywords may be used on the lines following a <code>Match</code> keyword. Available keywords are <code>AcceptEnv</code>, <code>AllowAgentForwarding</code>, <code>AllowGroups</code>, <code>AllowStreamLocalForwarding</code>, <code>AllowTcpForwarding</code>, <code>AllowUsers</code>, <code>AuthenticationMethods</code>, <code>AuthorizedKeysCommand</code>, <code>AuthorizedKeysCommandUser</code>, <code>AuthorizedKeysFile</code>, <code>AuthorizedPrincipalsCommand</code>, <code>AuthorizedPrincipalsCommandUser</code>, <code>AuthorizedPrincipalsFile</code>, <code>Banner</code>, <code>CASignatureAlgorithms</code>, <code>ChannelTimeout</code>, <code>ChrootDirectory</code>, <code>ClientAliveCountMax</code>, <code>ClientAliveInterval</code>, <code>DenyGroups</code>, <code>DenyUsers</code>, <code>DisableForwarding</code>, <code>ExposeAuthInfo</code>, <code>ForceCommand</code>, <code>GatewayPorts</code>, <code>GSSAPIAuthentication</code>, <code>HostbasedAcceptedAlgorithms</code>, <code>HostbasedAuthentication</code>, <code>HostbasedUsesNameFromPacketOnly</code>, <code>IgnoreRhosts</code>, <code>Include</code>, <code>IPQoS</code>, <code>KbdInteractiveAuthentication</code>, <code>KerberosAuthentication</code>, <code>LogLevel</code>, <code>MaxAuthTries</code>, <code>MaxSessions</code>, <code>PAMServiceName</code>, <code>PasswordAuthentication</code>, <code>PermitEmptyPasswords</code>, <code>PermitListen</code>, <code>PermitOpen</code>, <code>PermitRootLogin</code>, <code>PermitTTY</code>, <code>PermitTunnel</code>, <code>PermitUserRC</code>, <code>PubkeyAcceptedAlgorithms</code>, <code>PubkeyAuthentication</code>, <code>PubkeyAuthOptions</code>, <code>RefuseConnection</code>, <code>RekeyLimit</code>, <code>RevokedKeys</code>, <code>SetEnv</code>, <code>StreamLocalBindMask</code>, <code>StreamLocalBindUnlink</code>, <code>TrustedUserCAKeys</code>, <code>UnusedConnectionTimeout</code>, <code>X11DisplayOffset</code>, <code>X11Forwarding</code> and <code>X11UseLocalhost</code>.</p> </dd> 
<dt><code>MaxAuthTries</code></dt> 
<dd>Specifies the maximum number of authentication attempts permitted per connection. Once the number of failures reaches half this value, additional failures are logged. The default is 6.</dd> 
<dt><code>MaxSessions</code></dt> 
<dd>Specifies the maximum number of open shell, login or subsystem (e.g. sftp) sessions permitted per network connection. Multiple sessions may be established by clients that support connection multiplexing. Setting <code>MaxSessions</code> to 1 will effectively disable session multiplexing, whereas setting it to 0 will prevent all shell, login and subsystem sessions while still permitting forwarding. The default is 10.</dd> 
<dt><code>MaxStartups</code></dt> 
<dd>Specifies the maximum number of concurrent unauthenticated connections to the SSH daemon. Additional connections will be dropped until authentication succeeds or the <code>LoginGraceTime</code> expires for a connection. <p>Alternatively, random early drop can be enabled by specifying the three colon separated values start:rate:full (e.g. &quot;10:30:60&quot;). The default is 10:30:100. <a href="/docs/linux/man/8-sshd/">sshd</a>(8) will refuse connection attempts with a probability of rate/100 (30%) if there are currently start (10) unauthenticated connections. The probability increases linearly and all connection attempts are refused if the number of unauthenticated connections reaches full (60).</p> </dd> 
<dt><code>ModuliFile</code></dt> 
<dd>Specifies the <a href="/docs/linux/man/5-moduli/">moduli</a>(5) file that contains the Diffie-Hellman groups used for the “diffie-hellman-group-exchange-sha1” and “diffie-hellman-group-exchange-sha256” key exchange methods. The default is /etc/ssh/moduli.</dd> 
<dt><code>PAMServiceName</code></dt> 
<dd>Specifies the service name used for Pluggable Authentication Modules (PAM) authentication, authorisation and session controls when <code>UsePAM</code> is enabled. The default is <code>sshd</code>.</dd> 
<dt><code>PasswordAuthentication</code></dt> 
<dd>Specifies whether password authentication is allowed. The default is <code>yes</code>.</dd> 
<dt><code>PermitEmptyPasswords</code></dt> 
<dd>When password authentication is allowed, it specifies whether the server allows login to accounts with empty password strings. The default is <code>no</code>.</dd> 
<dt><code>PermitListen</code></dt> 
<dd>Specifies the addresses/ports on which a remote TCP port forwarding may listen. The listen specification must be one of the following forms:  <ul> <li><code>PermitListen</code> <var>port</var></li> <li><code>PermitListen</code> <var>host</var>:<var>port</var></li> </ul> <p>Multiple permissions may be specified by separating them with whitespace. An argument of <code>any</code> can be used to remove all restrictions and permit any listen requests. An argument of <code>none</code> can be used to prohibit all listen requests. The host name may contain wildcards as described in the PATTERNS section in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5). The wildcard ‘*’ can also be used in place of a port number to allow all ports. By default all port forwarding listen requests are permitted. Note that the <code>GatewayPorts</code> option may further restrict which addresses may be listened on. Note also that <a href="/docs/linux/man/1-ssh/">ssh</a>(1) will request a listen host of “localhost” if no listen host was specifically requested, and this name is treated differently to explicit localhost addresses of “127.0.0.1” and “::1”.</p> </dd> 
<dt><code>PermitOpen</code></dt> 
<dd>Specifies the destinations to which TCP port forwarding is permitted. The forwarding specification must be one of the following forms:  <ul> <li><code>PermitOpen</code> <var>host</var>:<var>port</var></li> <li><code>PermitOpen</code> <var>IPv4_addr</var>:<var>port</var></li> <li><code>PermitOpen</code> <var>[IPv6_addr]</var>:<var>port</var></li> </ul> <p>Multiple forwards may be specified by separating them with whitespace. An argument of <code>any</code> can be used to remove all restrictions and permit any forwarding requests. An argument of <code>none</code> can be used to prohibit all forwarding requests. The wildcard ‘*’ can be used for host or port to allow all hosts or ports respectively. Otherwise, no pattern matching or address lookups are performed on supplied names. By default all port forwarding requests are permitted.</p> </dd> 
<dt><code>PermitRootLogin</code></dt> 
<dd>Specifies whether root can log in using <a href="/docs/linux/man/1-ssh/">ssh</a>(1). The argument must be <code>yes</code>, <code>prohibit-password</code>, <code>forced-commands-only</code>, or <code>no</code>. The default is <code>prohibit-password</code>. <p>If this option is set to <code>prohibit-password</code> (or its deprecated alias, <code>without-password</code>), password and keyboard-interactive authentication are disabled for root.</p> <p>If this option is set to <code>forced-commands-only</code>, root login with public key authentication will be allowed, but only if the <var>command</var> option has been specified (which may be useful for taking remote backups even if root login is normally not allowed). All other authentication methods are disabled for root.</p> <p>If this option is set to <code>no</code>, root is not allowed to log in.</p> </dd> 
<dt><code>PermitTTY</code></dt> 
<dd>Specifies whether pty(4) allocation is permitted. The default is <code>yes</code>.</dd> 
<dt><code>PermitTunnel</code></dt> 
<dd>Specifies whether tun(4) device forwarding is allowed. The argument must be <code>yes</code>, <code>point-to-point</code> (layer 3), <code>ethernet</code> (layer 2), or <code>no</code>. Specifying <code>yes</code> permits both <code>point-to-point</code> and <code>ethernet</code>. The default is <code>no</code>. <p>Independent of this setting, the permissions of the selected tun(4) device must allow access to the user.</p> </dd> 
<dt><code>PermitUserEnvironment</code></dt> 
<dd>Specifies whether ~/.ssh/environment and <code>environment=</code> options in ~/.ssh/authorized_keys are processed by <a href="/docs/linux/man/8-sshd/">sshd</a>(8). Valid options are <code>yes</code>, <code>no</code> or a pattern-list specifying which environment variable names to accept (for example &quot;LANG,LC_*&quot;). The default is <code>no</code>. Enabling environment processing may enable users to bypass access restrictions in some configurations using mechanisms such as <code>LD_PRELOAD</code>.</dd> 
<dt><code>PermitUserRC</code></dt> 
<dd>Specifies whether any ~/.ssh/rc file is executed. The default is <code>yes</code>.</dd> 
<dt><code>PerSourceMaxStartups</code></dt> 
<dd>Specifies the number of unauthenticated connections allowed from a given source address, or “none” if there is no limit. This limit is applied in addition to <code>MaxStartups</code>, whichever is lower. The default is <code>none</code>.</dd> 
<dt><code>PerSourceNetBlockSize</code></dt> 
<dd>Specifies the number of bits of source address that are grouped together for the purposes of applying PerSourceMaxStartups limits. Values for IPv4 and optionally IPv6 may be specified, separated by a colon. The default is <code>32:128</code>, which means each address is considered individually.</dd> 
<dt><code>PerSourcePenalties</code></dt> 
<dd>Controls penalties for various conditions that may represent attacks on <a href="/docs/linux/man/8-sshd/">sshd</a>(8). If a penalty is enforced against a client then its source address and any others in the same network, as defined by <code>PerSourceNetBlockSize</code>, will be refused connection for a period. <p>A penalty doesn't affect concurrent connections in progress, but multiple penalties from the same source from concurrent connections will accumulate up to a maximum. Conversely, penalties are not applied until a minimum threshold time has been accumulated.</p> <p>Penalties are enabled by default with the default settings listed below but may disabled using the <code>no</code> keyword. The defaults may be overridden by specifying one or more of the keywords below, separated by whitespace. All keywords accept arguments, e.g. &quot;crash:2m&quot;.</p> <dl> 
<dt><code>crash:duration</code></dt> 
<dd>Specifies how long to refuse clients that cause a crash of <a href="/docs/linux/man/8-sshd/">sshd</a>(8) (default: 90s).</dd> 
<dt><code>authfail:duration</code></dt> 
<dd>Specifies how long to refuse clients that disconnect after making one or more unsuccessful authentication attempts (default: 5s).</dd> 
<dt><code>invaliduser:duration</code></dt> 
<dd>Specifies how long to refuse clients that attempt to log in with an invalid user (default: 5s).</dd> 
<dt><code>refuseconnection:duration</code></dt> 
<dd>Specifies how long to refuse clients that were administratively prohibited connection via the <code>RefuseConnection</code> option (default: 10s).</dd> 
<dt><code>noauth:duration</code></dt> 
<dd>Specifies how long to refuse clients that disconnect without attempting authentication (default: 1s). This timeout should be used cautiously otherwise it may penalise legitimate scanning tools such as <a href="/docs/linux/man/1-ssh-keyscan/">ssh-keyscan</a>(1).</dd> 
<dt><code>grace-exceeded:duration</code></dt> 
<dd>Specifies how long to refuse clients that fail to authenticate after <code>LoginGraceTime</code> (default: 10s).</dd> 
<dt><code>max:duration</code></dt> 
<dd>Specifies the maximum time a particular source address range will be refused access for (default: 10m). Repeated penalties will accumulate up to this maximum.</dd> 
<dt><code>min:duration</code></dt> 
<dd>Specifies the minimum penalty that must accrue before enforcement begins (default: 15s).</dd> 
<dt><code>max-sources4:number</code>, <code>max-sources6:number</code></dt> 
<dd>Specifies the maximum number of client IPv4 and IPv6 address ranges to track for penalties (default: 65536 for both).</dd> 
<dt><code>overflow:mode</code></dt> 
<dd>Controls how the server behaves when <code>max-sources4</code> or <code>max-sources6</code> is exceeded. There are two operating modes: <code>deny-all</code>, which denies all incoming connections other than those exempted via <code>PerSourcePenaltyExemptList</code> until a penalty expires, and <code>permissive</code>, which allows new connections by removing existing penalties early (default: permissive). Note that client penalties below the <code>min</code> threshold count against the total number of tracked penalties. IPv4 and IPv6 addresses are tracked separately, so an overflow in one will not affect the other.</dd> 
<dt><code>overflow6:mode</code></dt> 
<dd>Allows specifying a different overflow mode for IPv6 addresses. The default it to use the same overflow mode as was specified for IPv4.</dd> </dl> </dd> 
<dt><code>PerSourcePenaltyExemptList</code></dt> 
<dd>Specifies a comma-separated list of addresses to exempt from penalties. This list may contain wildcards and CIDR address/masklen ranges. Note that the mask length provided must be consistent with the address - it is an error to specify a mask length that is too long for the address or one with bits set in this host portion of the address. For example, 192.0.2.0/33 and 192.0.2.0/8, respectively. The default is not to exempt any addresses.</dd> 
<dt><code>PidFile</code></dt> 
<dd>Specifies the file that contains the process ID of the SSH daemon, or <code>none</code> to not write one. The default is /run/sshd.pid.</dd> 
<dt><code>Port</code></dt> 
<dd>Specifies the port number that <a href="/docs/linux/man/8-sshd/">sshd</a>(8) listens on. The default is 22. Multiple options of this type are permitted. See also <code>ListenAddress</code>.</dd> 
<dt><code>PrintLastLog</code></dt> 
<dd>Specifies whether <a href="/docs/linux/man/8-sshd/">sshd</a>(8) should print the date and time of the last user login when a user logs in interactively. The default is <code>yes</code>.</dd> 
<dt><code>PrintMotd</code></dt> 
<dd>Specifies whether <a href="/docs/linux/man/8-sshd/">sshd</a>(8) should print /etc/motd when a user logs in interactively. (On some systems it is also printed by the shell, /etc/profile, or equivalent.) The default is <code>yes</code>.</dd> 
<dt><code>PubkeyAcceptedAlgorithms</code></dt> 
<dd>Specifies the signature algorithms that will be accepted for public key authentication as a list of comma-separated patterns. Alternately if the specified list begins with a ‘+’ character, then the specified algorithms will be appended to the default set instead of replacing them. If the specified list begins with a ‘-’ character, then the specified algorithms (including wildcards) will be removed from the default set instead of replacing them. If the specified list begins with a ‘^’ character, then the specified algorithms will be placed at the head of the default set. The default for this option is: <pre>ssh-ed25519-cert-v01@openssh.com,
ecdsa-sha2-nistp256-cert-v01@openssh.com,
ecdsa-sha2-nistp384-cert-v01@openssh.com,
ecdsa-sha2-nistp521-cert-v01@openssh.com,
sk-ssh-ed25519-cert-v01@openssh.com,
sk-ecdsa-sha2-nistp256-cert-v01@openssh.com,
webauthn-sk-ecdsa-sha2-nistp256-cert-v01@openssh.com,
rsa-sha2-512-cert-v01@openssh.com,
rsa-sha2-256-cert-v01@openssh.com,
ssh-mldsa44-ed25519-cert-v01@openssh.com,
ssh-ed25519,
ecdsa-sha2-nistp256,ecdsa-sha2-nistp384,ecdsa-sha2-nistp521,
sk-ssh-ed25519@openssh.com,
sk-ecdsa-sha2-nistp256@openssh.com,
webauthn-sk-ecdsa-sha2-nistp256@openssh.com,
rsa-sha2-512,rsa-sha2-256,
ssh-mldsa44-ed25519@openssh.com</pre> <p>The list of available signature algorithms may also be obtained using &quot;ssh -Q PubkeyAcceptedAlgorithms&quot;.</p> </dd> 
<dt><code>PubkeyAuthOptions</code></dt> 
<dd>Sets one or more public key authentication options. The supported keywords are: <code>none</code> (the default; indicating no additional options are enabled), <code>touch-required</code> and <code>verify-required</code>. <p>The <code>touch-required</code> option causes public key authentication using a FIDO authenticator algorithm (i.e. <code>ecdsa-sk</code> or <code>ed25519-sk</code>) to always require the signature to attest that a physically present user explicitly confirmed the authentication (usually by touching the authenticator). By default, <a href="/docs/linux/man/8-sshd/">sshd</a>(8) requires user presence unless overridden with an authorized_keys option. The <code>touch-required</code> flag disables this override.</p> <p>The <code>verify-required</code> option requires a FIDO key signature attest that the user was verified, e.g. via a PIN.</p> <p>Neither the <code>touch-required</code> or <code>verify-required</code> options have any effect for other, non-FIDO, public key types.</p> </dd> 
<dt><code>PubkeyAuthentication</code></dt> 
<dd>Specifies whether public key authentication is allowed. The default is <code>yes</code>.</dd> 
<dt><code>RefuseConnection</code></dt> 
<dd>Indicates that <a href="/docs/linux/man/8-sshd/">sshd</a>(8) should unconditionally terminate the connection. Additionally, a <code>refuseconnection</code> penalty may be recorded against the source of the connection if <code>PerSourcePenalties</code> are enabled. This option is only really useful in a <code>Match</code> block.</dd> 
<dt><code>RekeyLimit</code></dt> 
<dd>Specifies the maximum amount of data that may be transmitted or received before the session key is renegotiated, optionally followed by a maximum amount of time that may pass before the session key is renegotiated. The first argument is specified in bytes and may have a suffix of ‘K’, ‘M’, or ‘G’ to indicate Kilobytes, Megabytes, or Gigabytes, respectively. The default is between ‘1G’ and ‘4G’, depending on the cipher. The optional second value is specified in seconds and may use any of the units documented in the TIME FORMATS section. The default value for <code>RekeyLimit</code> is <code>default none</code>, which means that rekeying is performed after the cipher's default amount of data has been sent or received and no time based rekeying is done.</dd> 
<dt><code>RequiredRSASize</code></dt> 
<dd>Specifies the minimum RSA key size (in bits) that <a href="/docs/linux/man/8-sshd/">sshd</a>(8) will accept. User and host-based authentication keys smaller than this limit will be refused. The default is <code>1024</code> bits. Note that this limit may only be raised from the default.</dd> 
<dt><code>RevokedKeys</code></dt> 
<dd>Specifies revoked public keys file, or <code>none</code> to not use one. Keys listed in this file will be refused for public key authentication. Note that if this file is not readable, then public key authentication will be refused for all users. Keys may be specified as a text file, listing one public key per line, or as an OpenSSH Key Revocation List (KRL) as generated by <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1). This file may be consulted for each public key authentication attempt received by <a href="/docs/linux/man/8-sshd/">sshd</a>(8) and its contents must be consistent at all times, therefore it should only be atomically replaced and never modified in place while the server is running. For more information on KRLs, see the KEY REVOCATION LISTS section in <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1).</dd> 
<dt><code>SecurityKeyProvider</code></dt> 
<dd>Specifies a path to a library that will be used when loading FIDO authenticator-hosted keys, overriding the default of using the built-in USB HID support.</dd> 
<dt><code>SetEnv</code></dt> 
<dd>Specifies one or more environment variables to set in child sessions started by <a href="/docs/linux/man/8-sshd/">sshd</a>(8) as “NAME=VALUE”. The environment value may be quoted (e.g. if it contains whitespace characters). Environment variables set by <code>SetEnv</code> override the default environment and any variables specified by the user via <code>AcceptEnv</code> or <code>PermitUserEnvironment</code>.</dd> 
<dt><code>SshdAuthPath</code></dt> 
<dd>Overrides the default path to the <code>sshd-auth</code> binary that is invoked to complete user authentication. The default is /usr/lib/openssh/sshd-auth. This option is intended for use by tests.</dd> 
<dt><code>SshdSessionPath</code></dt> 
<dd>Overrides the default path to the <code>sshd-session</code> binary that is invoked to handle each connection. The default is /usr/lib/openssh/sshd-session. This option is intended for use by tests.</dd> 
<dt><code>StreamLocalBindMask</code></dt> 
<dd>Sets the octal file creation mode mask (umask) used when creating a Unix-domain socket file for local or remote port forwarding. This option is only used for port forwarding to a Unix-domain socket file. <p>The default value is 0177, which creates a Unix-domain socket file that is readable and writable only by the owner. Note that not all operating systems honor the file mode on Unix-domain socket files.</p> </dd> 
<dt><code>StreamLocalBindUnlink</code></dt> 
<dd>Specifies whether to remove an existing Unix-domain socket file for local or remote port forwarding before creating a new one. If the socket file already exists and <code>StreamLocalBindUnlink</code> is not enabled, <code>sshd</code> will be unable to forward the port to the Unix-domain socket file. This option is only used for port forwarding to a Unix-domain socket file. <p>The argument must be <code>yes</code> or <code>no</code>. The default is <code>no</code>.</p> </dd> 
<dt><code>StrictModes</code></dt> 
<dd>Specifies whether <a href="/docs/linux/man/8-sshd/">sshd</a>(8) should check file modes and ownership of the user's files and home directory before accepting login. This is normally desirable because novices sometimes accidentally leave their directory or files world-writable. The default is <code>yes</code>. Note that this does not apply to <code>ChrootDirectory</code>, whose permissions and ownership are checked unconditionally.</dd> 
<dt><code>Subsystem</code></dt> 
<dd>Configures an external subsystem (e.g. file transfer daemon). Arguments should be a subsystem name and a command (with optional arguments) to execute upon subsystem request. <p>The command <code>sftp-server</code> implements the SFTP file transfer subsystem.</p> <p>Alternately the name <code>internal-sftp</code> implements an in-process SFTP server. This may simplify configurations using <code>ChrootDirectory</code> to force a different filesystem root on clients. It accepts the same command line arguments as <code>sftp-server</code> and even though it is in-process, settings such as <code>LogLevel</code> or <code>SyslogFacility</code> do not apply to it and must be set explicitly via command line arguments.</p> <p>By default no subsystems are defined.</p> </dd> 
<dt><code>SyslogFacility</code></dt> 
<dd>Gives the facility code that is used when logging messages from <a href="/docs/linux/man/8-sshd/">sshd</a>(8). The possible values are: DAEMON, USER, AUTH, LOCAL0, LOCAL1, LOCAL2, LOCAL3, LOCAL4, LOCAL5, LOCAL6, LOCAL7. The default is AUTH.</dd> 
<dt><code>TCPKeepAlive</code></dt> 
<dd>Specifies whether the system should send TCP keepalive messages to the other side. If they are sent, death of the connection or crash of one of the machines will be properly noticed. However, this means that connections will die if the route is down temporarily, and some people find it annoying. On the other hand, if TCP keepalives are not sent, sessions may hang indefinitely on the server, leaving &quot;ghost&quot; users and consuming server resources. <p>The default is <code>yes</code> (to send TCP keepalive messages), and the server will notice if the network goes down or the client host crashes. This avoids infinitely hanging sessions.</p> <p>To disable TCP keepalive messages, the value should be set to <code>no</code>.</p> <p>This option was formerly called <code>KeepAlive</code>.</p> </dd> 
<dt><code>TrustedUserCAKeys</code></dt> 
<dd>Specifies a file containing public keys of certificate authorities that are trusted to sign user certificates for authentication, or <code>none</code> to not use one. Keys are listed one per line; empty lines and comments starting with ‘<code>#</code>’ are allowed. If a certificate is presented for authentication and has its signing CA key listed in this file, then it may be used for authentication for any user listed in the certificate's principals list. Note that certificates that lack a list of principals will not be permitted for authentication using <code>TrustedUserCAKeys</code>. For more details on certificates, see the CERTIFICATES section in <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1).</dd> 
<dt><code>UnusedConnectionTimeout</code></dt> 
<dd>Specifies whether and how quickly <a href="/docs/linux/man/8-sshd/">sshd</a>(8) should close client connections with no open channels. Open channels include active shell, command execution or subsystem sessions, connected network, socket, agent or X11 forwardings. Forwarding listeners, such as those from the <a href="/docs/linux/man/1-ssh/">ssh</a>(1) <code>-R</code> flag, are not considered as open channels and do not prevent the timeout. The timeout value is specified in seconds or may use any of the units documented in the TIME FORMATS section. <p>Note that this timeout starts when the client connection completes user authentication but before the client has an opportunity to open any channels. Caution should be used when using short timeout values, as they may not provide sufficient time for the client to request and open its channels before terminating the connection.</p> <p>The default <code>none</code> is to never expire connections for having no open channels. This option may be useful in conjunction with <code>ChannelTimeout</code>.</p> </dd> 
<dt><code>UseDNS</code></dt> 
<dd>Specifies whether <a href="/docs/linux/man/8-sshd/">sshd</a>(8) should look up the remote host name, and to check that the resolved host name for the remote IP address maps back to the very same IP address. <p>If this option is set to <code>no</code> (the default) then only addresses and not host names may be used in ~/.ssh/authorized_keys <code>from</code> and <code>sshd_config</code> <code>Match</code> <code>Host</code> directives.</p> </dd> 
<dt><code>UsePAM</code></dt> 
<dd>Enables the Pluggable Authentication Module interface. If set to <code>yes</code> this will enable PAM authentication using <code>KbdInteractiveAuthentication</code> and <code>PasswordAuthentication</code> in addition to PAM account and session module processing for all authentication types. <p>Because PAM keyboard-interactive authentication usually serves an equivalent role to password authentication, you should disable either <code>PasswordAuthentication</code> or <code>KbdInteractiveAuthentication</code>.</p> <p>If <code>UsePAM</code> is enabled, you will not be able to run <a href="/docs/linux/man/8-sshd/">sshd</a>(8) as a non-root user. The default is <code>no</code>.</p> </dd> 
<dt><code>VersionAddendum</code></dt> 
<dd>Optionally specifies additional text to append to the SSH protocol banner sent by the server upon connection. The default is <code>none</code>.</dd> 
<dt><code>X11DisplayOffset</code></dt> 
<dd>Specifies the first display number available for <a href="/docs/linux/man/8-sshd/">sshd</a>(8)'s X11 forwarding. This prevents sshd from interfering with real X11 servers. The default is 10.</dd> 
<dt><code>X11Forwarding</code></dt> 
<dd>Specifies whether X11 forwarding is permitted. The argument must be <code>yes</code> or <code>no</code>. The default is <code>no</code>. <p>When X11 forwarding is enabled, there may be additional exposure to the server and to client displays if the <a href="/docs/linux/man/8-sshd/">sshd</a>(8) proxy display is configured to listen on the wildcard address (see <code>X11UseLocalhost</code>), though this is not the default. Additionally, the authentication spoofing and authentication data verification and substitution occur on the client side. The security risk of using X11 forwarding is that the client's X11 display server may be exposed to attack when the SSH client requests forwarding (see the warnings for <code>ForwardX11</code> in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5)). A system administrator may have a stance in which they want to protect clients that may expose themselves to attack by unwittingly requesting X11 forwarding, which can warrant a <code>no</code> setting.</p> <p>Note that disabling X11 forwarding does not prevent users from forwarding X11 traffic, as users can always install their own forwarders.</p> </dd> 
<dt><code>X11UseLocalhost</code></dt> 
<dd>Specifies whether <a href="/docs/linux/man/8-sshd/">sshd</a>(8) should bind the X11 forwarding server to the loopback address or to the wildcard address. By default, sshd binds the forwarding server to the loopback address and sets the hostname part of the <code>DISPLAY</code> environment variable to <code>localhost</code>. This prevents remote hosts from connecting to the proxy display. However, some older X11 clients may not function with this configuration. <code>X11UseLocalhost</code> may be set to <code>no</code> to specify that the forwarding server should be bound to the wildcard address. The argument must be <code>yes</code> or <code>no</code>. The default is <code>yes</code>.</dd> 
<dt><code>XAuthLocation</code></dt> 
<dd>Specifies the full pathname of the <a href="/docs/linux/man/1-xauth/">xauth</a>(1) program, or <code>none</code> to not use one. The default is /usr/bin/xauth.</dd>
</dl> <h2>TIME FORMATS</h2>
<p><a href="/docs/linux/man/8-sshd/">sshd</a>(8) command-line arguments and configuration file options that specify time may be expressed using a sequence of the form: <var>time</var>[<var>qualifier</var>], where <var>time</var> is a positive integer value and <var>qualifier</var> is one of the following:</p>
 <dl> 
<dt>⟨<code>none</code>⟩</dt> 
<dd>seconds</dd> 
<dt><code>s</code> | <code>S</code></dt> 
<dd>seconds</dd> 
<dt><code>m</code> | <code>M</code></dt> 
<dd>minutes</dd> 
<dt><code>h</code> | <code>H</code></dt> 
<dd>hours</dd> 
<dt><code>d</code> | <code>D</code></dt> 
<dd>days</dd> 
<dt><code>w</code> | <code>W</code></dt> 
<dd>weeks</dd>
</dl> <p>Each member of the sequence is added together to calculate the total time value.</p>
<p>Time format examples:</p>
 <dl> 
<dt>600</dt> 
<dd>600 seconds (10 minutes)</dd> 
<dt>10m</dt> 
<dd>10 minutes</dd> 
<dt>1h30m</dt> 
<dd>1 hour 30 minutes (90 minutes)</dd>
</dl> <h2>TOKENS</h2>
<p>Arguments to some keywords can make use of tokens, which are expanded at runtime. Tokens are expanded without quoting or escaping of shell characters. It is the administrator's responsibility to ensure they are safe in the context of their use.</p>
<p>The supported tokens in <code>sshd_config</code> are:</p>
 <dl> 
<dt>%%</dt> 
<dd>A literal ‘%’.</dd> 
<dt>%C</dt> 
<dd>Identifies the connection endpoints, containing four space-separated values: client address, client port number, server address, and server port number.</dd> 
<dt>%D</dt> 
<dd>The routing domain in which the incoming connection was received.</dd> 
<dt>%F</dt> 
<dd>The fingerprint of the CA key.</dd> 
<dt>%f</dt> 
<dd>The fingerprint of the key or certificate.</dd> 
<dt>%h</dt> 
<dd>The home directory of the user.</dd> 
<dt>%i</dt> 
<dd>The key ID in the certificate.</dd> 
<dt>%K</dt> 
<dd>The base64-encoded CA key.</dd> 
<dt>%k</dt> 
<dd>The base64-encoded key or certificate for authentication.</dd> 
<dt>%s</dt> 
<dd>The serial number of the certificate.</dd> 
<dt>%T</dt> 
<dd>The type of the CA key.</dd> 
<dt>%t</dt> 
<dd>The key or certificate type.</dd> 
<dt>%U</dt> 
<dd>The numeric user ID of the target user.</dd> 
<dt>%u</dt> 
<dd>The username.</dd>
</dl> <p><code>AuthorizedKeysCommand</code> accepts the tokens %%, %C, %D, %f, %h, %k, %t, %U, and %u.</p>
<p><code>AuthorizedKeysFile</code> accepts the tokens %%, %h, %U, and %u.</p>
<p><code>AuthorizedPrincipalsCommand</code> accepts the tokens %%, %C, %D, %F, %f, %h, %i, %K, %k, %s, %T, %t, %U, and %u.</p>
<p><code>AuthorizedPrincipalsFile</code> accepts the tokens %%, %h, %U, and %u.</p>
<p><code>ChrootDirectory</code> accepts the tokens %%, %h, %U, and %u.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/ssh/sshd_config</dt> 
<dd>Contains configuration data for <a href="/docs/linux/man/8-sshd/">sshd</a>(8). This file should be writable by root only, but it is recommended (though not necessary) that it be world-readable.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-sftp-server/">sftp-server</a>(8), <a href="/docs/linux/man/8-sshd/">sshd</a>(8)</p> <h2>AUTHORS</h2>
<p>OpenSSH is a derivative of the original and free ssh 1.2.12 release by Tatu Ylonen. Aaron Campbell, Bob Beck, Markus Friedl, Niels Provos, Theo de Raadt and Dug Song removed many bugs, re-added newer features and created OpenSSH. Markus Friedl contributed the support for SSH protocol versions 1.5 and 2.0. Niels Provos and Markus Friedl contributed support for privilege separation.</p>
