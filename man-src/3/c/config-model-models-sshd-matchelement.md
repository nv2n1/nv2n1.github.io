---
title: "Config::Model::models::Sshd::MatchElement(3)"
name: "config-model-models-sshd-matchelement"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-sshd-matchelement/"
description: "Config::Model::models::Sshd::MatchElement – Configuration class Sshd::MatchElement"
---

<p>Config::Model::models::Sshd::MatchElement – Configuration class Sshd::MatchElement</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>This configuration class was generated from sshd_system documentation. by parse-man.pl &lt;https://github.com/dod38fr/config-model-openssh/contrib/parse-man.pl&gt;</p> <h2>Elements</h2> <h3>AcceptEnv</h3>
<p>Specifies what environment variables sent by the client will be copied into the session's <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7). See <b>SendEnv</b> and <b>SetEnv</b> in ssh_config5 for how to configure the client. The <b>TERM</b> environment variable is always accepted whenever the client requests a pseudo-terminal as it is required by the protocol. Variables are specified by name, which may contain the wildcard characters '*' and '?' Multiple environment variables may be separated by whitespace or spread across multiple <b>AcceptEnv</b> directives. Be warned that some environment variables could be used to bypass restricted user environments. For this reason, care should be taken in the use of this directive. The default is not to accept any environment variables. <i> Optional. Type list of uniline. </i></p> <h3>AllowAgentForwarding</h3>
<p>Specifies whether ssh-agent1 forwarding is permitted. The default is <b>yes</b> Note that disabling agent forwarding does not improve security unless users are also denied shell access, as they can always install their own forwarders. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>yes</dd>
</dl> <h3>AllowGroups</h3>
<p>This keyword can be followed by a list of group name patterns, separated by spaces. If specified, login is allowed only for users whose primary group or supplementary group list matches one of the patterns. Only group names are valid; a numerical group ID is not recognized. By default, login is allowed for all groups. The allow/deny groups directives are processed in the following order: <b>DenyGroups</b> <b>AllowGroups</b></p>
<p>See PATTERNS in ssh_config5 for more information on patterns. This keyword may appear multiple times in <b>sshd_config</b> with each instance appending to the list. <i> Optional. Type list of uniline. </i></p> <h3>AllowStreamLocalForwarding</h3>
<p>Specifies whether StreamLocal (Unix-domain socket) forwarding is permitted. The available options are <b>yes</b> (the default) or <b>all</b> to allow StreamLocal forwarding, <b>no</b> to prevent all StreamLocal forwarding, <b>local</b> to allow local (from the perspective of <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1)) forwarding only or <b>remote</b> to allow remote forwarding only. Note that disabling StreamLocal forwarding does not improve security unless users are also denied shell access, as they can always install their own forwarders. <i> Optional. Type enum. choice: 'all', 'local', 'no', 'remote', 'yes'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>yes</dd>
</dl> <h3>AllowTcpForwarding</h3>
<p>Specifies whether TCP forwarding is permitted. The available options are <b>yes</b> (the default) or <b>all</b> to allow TCP forwarding, <b>no</b> to prevent all TCP forwarding, <b>local</b> to allow local (from the perspective of <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1)) forwarding only or <b>remote</b> to allow remote forwarding only. Note that disabling TCP forwarding does not improve security unless users are also denied shell access, as they can always install their own forwarders. <i> Optional. Type enum. choice: 'all', 'local', 'no', 'remote', 'yes'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>yes</dd>
</dl> <h3>AllowUsers</h3>
<p>This keyword can be followed by a list of user name patterns, separated by spaces. If specified, login is allowed only for user names that match one of the patterns. Only user names are valid; a numerical user ID is not recognized. By default, login is allowed for all users. If the pattern takes the form USER@HOST then USER and HOST are separately checked, restricting logins to particular users from particular hosts. HOST criteria may additionally contain addresses to match in CIDR address/masklen format. The allow/deny users directives are processed in the following order: <b>DenyUsers</b> <b>AllowUsers</b></p>
<p>See PATTERNS in ssh_config5 for more information on patterns. This keyword may appear multiple times in <b>sshd_config</b> with each instance appending to the list. <i> Optional. Type list of uniline. </i></p> <h3>AuthenticationMethods</h3>
<p>Specifies the authentication methods that must be successfully completed for a user to be granted access. This option must be followed by one or more lists of comma-separated authentication method names, or by the single string <b>any</b> to indicate the default behaviour of accepting any single authentication method. If the default is overridden, then successful authentication requires completion of every method in at least one of these lists.</p>
<p>For example, Qq publickey, password publickey, keyboard-interactive would require the user to complete public key authentication, followed by either password or keyboard interactive authentication. Only methods that are next in one or more lists are offered at each stage, so for this example it would not be possible to attempt password or keyboard-interactive authentication before public key.</p>
<p>For keyboard interactive authentication it is also possible to restrict authentication to a specific device by appending a colon followed by the device identifier <b>bsdauth</b> or <b>pam</b> depending on the server configuration. For example, Qq keyboard-interactive:bsdauth would restrict keyboard interactive authentication to the <b>bsdauth</b> device.</p>
<p>If the publickey method is listed more than once, <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) verifies that keys that have been used successfully are not reused for subsequent authentications. For example, Qq publickey, publickey requires successful authentication using two different public keys.</p>
<p>Note that each authentication method listed should also be explicitly enabled in the configuration.</p>
<p>The available authentication methods are: Qq gssapi-with-mic , Qq hostbased , Qq keyboard-interactive , Qq none (used for access to password-less accounts when <b>PermitEmptyPasswords</b> is enabled), Qq password and Qq publickey . <i> Optional. Type uniline. </i></p> <h3>AuthorizedKeysCommand</h3>
<p>Specifies a program to be used to look up the user's public keys. The program must be owned by root, not writable by group or others and specified by an absolute path. Arguments to <b>AuthorizedKeysCommand</b> accept the tokens described in the <i>TOKENS</i> section. If no arguments are specified then the username of the target user is used.</p>
<p>The program should produce on standard output zero or more lines of authorized_keys output (see <b>AUTHORIZED_KEYS</b> in <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8)). <b>AuthorizedKeysCommand</b> is tried after the usual <b>AuthorizedKeysFile</b> files and will not be executed if a matching key is found there. By default, no <b>AuthorizedKeysCommand</b> is run. <i> Optional. Type uniline. </i></p> <h3>AuthorizedKeysCommandUser</h3>
<p>Specifies the user under whose account the <b>AuthorizedKeysCommand</b> is run. It is recommended to use a dedicated user that has no other role on the host than running authorized keys commands. If <b>AuthorizedKeysCommand</b> is specified but <b>AuthorizedKeysCommandUser</b> is not, then <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) will refuse to start. <i> Optional. Type uniline. </i></p> <h3>AuthorizedKeysFile</h3>
<p>Specifies the file that contains the public keys used for user authentication. The format is described in the AUTHORIZED_KEYS FILE FORMAT section of <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8). Arguments to <b>AuthorizedKeysFile</b> may include wildcards and accept the tokens described in the <i>TOKENS</i> section. After expansion, <b>AuthorizedKeysFile</b> is taken to be an absolute path or one relative to the user's home directory. Multiple files may be listed, separated by whitespace. Alternately this option may be set to <b>none</b> to skip checking for user keys in files. The default is Qq .ssh/authorized_keys .ssh/authorized_keys2 . <i> Optional. Type list of uniline. </i></p>
<p>Note: AuthorizedKeysFile values are migrated from '- AuthorizedKeysFile2'</p> <h3>AuthorizedPrincipalsCommand</h3>
<p>Specifies a program to be used to generate the list of allowed certificate principals as per <b>AuthorizedPrincipalsFile</b> The program must be owned by root, not writable by group or others and specified by an absolute path. Arguments to <b>AuthorizedPrincipalsCommand</b> accept the tokens described in the <i>TOKENS</i> section. If no arguments are specified then the username of the target user is used.</p>
<p>The program should produce on standard output zero or more lines of <b>AuthorizedPrincipalsFile</b> output. If either <b>AuthorizedPrincipalsCommand</b> or <b>AuthorizedPrincipalsFile</b> is specified, then certificates offered by the client for authentication must contain a principal that is listed. By default, no <b>AuthorizedPrincipalsCommand</b> is run. <i> Optional. Type uniline. </i></p> <h3>AuthorizedPrincipalsCommandUser</h3>
<p>Specifies the user under whose account the <b>AuthorizedPrincipalsCommand</b> is run. It is recommended to use a dedicated user that has no other role on the host than running authorized principals commands. If <b>AuthorizedPrincipalsCommand</b> is specified but <b>AuthorizedPrincipalsCommandUser</b> is not, then <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) will refuse to start. <i> Optional. Type uniline. </i></p> <h3>AuthorizedPrincipalsFile</h3>
<p>Specifies a file that lists principal names that are accepted for certificate authentication. When using certificates signed by a key listed in <b>TrustedUserCAKeys</b> this file lists names, one of which must appear in the certificate for it to be accepted for authentication. Names are listed one per line preceded by key options (as described in <b>AUTHORIZED_KEYS FILE FORMAT</b> in <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8)). Empty lines and comments starting with '#' are ignored.</p>
<p>Arguments to <b>AuthorizedPrincipalsFile</b> may include wildcards and accept the tokens described in the <i>TOKENS</i> section. After expansion, <b>AuthorizedPrincipalsFile</b> is taken to be an absolute path or one relative to the user's home directory. The default is <b>none</b> i.e. not to use a principals file - in this case, the username of the user must appear in a certificate's principals list for it to be accepted.</p>
<p>Note that <b>AuthorizedPrincipalsFile</b> is only used when authentication proceeds using a CA listed in <b>TrustedUserCAKeys</b> and is not consulted for certification authorities trusted via ~/.ssh/authorized_keys though the <b>principals=</b> key option offers a similar facility (see <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) for details). <i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>none</dd>
</dl> <h3>Banner</h3>
<p>The contents of the specified file are sent to the remote user before authentication is allowed. If the argument is <b>none</b> then no banner is displayed. By default, no banner is displayed. <i> Optional. Type uniline. </i></p> <h3>CASignatureAlgorithms</h3>
<p>Specifies which algorithms are allowed for signing of certificates by certificate authorities (CAs). The default is: ssh-ed25519, ecdsa-sha2-nistp256, ecdsa-sha2-nistp384, ecdsa-sha2-nistp521, sk-ssh-ed25519@openssh.com, sk-ecdsa-sha2-nistp256@openssh.com, rsa-sha2-512, rsa-sha2-256</p>
<p>If the specified list begins with a '+' character, then the specified algorithms will be appended to the default set instead of replacing them. If the specified list begins with a '-' character, then the specified algorithms (including wildcards) will be removed from the default set instead of replacing them.</p>
<p>Certificates signed using other algorithms will not be accepted for public key or host-based authentication. <i> Optional. Type uniline. </i></p> <h3>ChannelTimeout</h3>
<p>Specifies whether and how quickly <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) should close inactive channels. Timeouts are specified as one or more ''type=interval'' pairs separated by whitespace, where the ''type'' must be the special keyword ''global'' or a channel type name from the list below, optionally containing wildcard characters.</p>
<p>The timeout value ''interval'' is specified in seconds or may use any of the units documented in the <i>TIME FORMATS</i> section. For example, ''session=5m'' would cause interactive sessions to terminate after five minutes of inactivity. Specifying a zero value disables the inactivity timeout.</p>
<p>The special timeout ''global'' applies to all active channels, taken together. Traffic on any active channel will reset the timeout, but when the timeout expires then all open channels will be closed. Note that this global timeout is not matched by wildcards and must be specified explicitly.</p>
<p>The available channel type names include:</p>
<p><b>agent-connection</b> Open connections to ssh-agent1. <b>direct-tcpip ,</b> <b>direct-streamlocal@openssh.com</b> Open TCP or Unix socket (respectively) connections that have been established from an <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) local forwarding, i.e. <b>LocalForward</b> or <b>DynamicForward</b> <b>forwarded-tcpip ,</b> <b>forwarded-streamlocal@openssh.com</b> Open TCP or Unix socket (respectively) connections that have been established to an <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) listening on behalf of an <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) remote forwarding, i.e. <b>RemoteForward</b> <b>session</b> The interactive main session, including shell session, command execution, <b><a href="/docs/linux/man/1-scp/">scp</a></b>(1), <b><a href="/docs/linux/man/1-sftp/">sftp</a></b>(1), etc. <b>tun-connection</b> Open <b>TunnelForward</b> connections. <b>x11-connection</b> Open X11 forwarding sessions.</p>
<p>Note that in all the above cases, terminating an inactive session does not guarantee to remove all resources associated with the session, e.g. shell processes or X11 clients relating to the session may continue to execute.</p>
<p>Moreover, terminating an inactive channel or session does not necessarily close the SSH connection, nor does it prevent a client from requesting another channel of the same type. In particular, expiring an inactive forwarding session does not prevent another identical forwarding from being subsequently created.</p>
<p>The default is not to expire channels of any type for inactivity. <i> Optional. Type uniline. </i></p> <h3>ChrootDirectory</h3>
<p>Specifies the pathname of a directory to <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) to after authentication. At session startup <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) checks that all components of the pathname are root-owned directories which are not writable by group or others. After the chroot, <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) changes the working directory to the user's home directory. Arguments to <b>ChrootDirectory</b> accept the tokens described in the <i>TOKENS</i> section.</p>
<p>The <b>ChrootDirectory</b> must contain the necessary files and directories to support the user's session. For an interactive session this requires at least a shell, typically <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), and basic /dev nodes such as <b><a href="/docs/linux/man/4-null/">null</a></b>(4), <b><a href="/docs/linux/man/4-zero/">zero</a></b>(4), <b><a href="/docs/linux/man/4-stdin/">stdin</a></b>(4), <b><a href="/docs/linux/man/4-stdout/">stdout</a></b>(4), <b><a href="/docs/linux/man/4-stderr/">stderr</a></b>(4), and <b><a href="/docs/linux/man/4-tty/">tty</a></b>(4) devices. For file transfer sessions using SFTP no additional configuration of the environment is necessary if the in-process sftp-server is used, though sessions which use logging may require /dev/log inside the chroot directory on some operating systems (see sftp-server8 for details).</p>
<p>For safety, it is very important that the directory hierarchy be prevented from modification by other processes on the system (especially those outside the jail). Misconfiguration can lead to unsafe environments which <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) cannot detect.</p>
<p>The default is <b>none</b> indicating not to <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2). <i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>none</dd>
</dl> <h3>ClientAliveCountMax</h3>
<p>Sets the number of client alive messages which may be sent without <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) receiving any messages back from the client. If this threshold is reached while client alive messages are being sent, sshd will disconnect the client, terminating the session. It is important to note that the use of client alive messages is very different from <b>TCPKeepAlive</b> The client alive messages are sent through the encrypted channel and therefore will not be spoofable. The TCP keepalive option enabled by <b>TCPKeepAlive</b> is spoofable. The client alive mechanism is valuable when the client or server depend on knowing when a connection has become unresponsive.</p>
<p>The default value is 3. If <b>ClientAliveInterval</b> is set to 15, and <b>ClientAliveCountMax</b> is left at the default, unresponsive SSH clients will be disconnected after approximately 45 seconds. Setting a zero <b>ClientAliveCountMax</b> disables connection termination. <i> Optional. Type integer. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>3</dd>
</dl> <h3>ClientAliveInterval</h3>
<p>Sets a timeout interval in seconds after which if no data has been received from the client, <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) will send a message through the encrypted channel to request a response from the client. The default is 0, indicating that these messages will not be sent to the client. <i> Optional. Type integer. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>0</dd>
</dl> <h3>DenyGroups</h3>
<p>This keyword can be followed by a list of group name patterns, separated by spaces. Login is disallowed for users whose primary group or supplementary group list matches one of the patterns. Only group names are valid; a numerical group ID is not recognized. By default, login is allowed for all groups. The allow/deny groups directives are processed in the following order: <b>DenyGroups</b> <b>AllowGroups</b></p>
<p>See PATTERNS in ssh_config5 for more information on patterns. This keyword may appear multiple times in <b>sshd_config</b> with each instance appending to the list. <i> Optional. Type list of uniline. </i></p> <h3>DenyUsers</h3>
<p>This keyword can be followed by a list of user name patterns, separated by spaces. Login is disallowed for user names that match one of the patterns. Only user names are valid; a numerical user ID is not recognized. By default, login is allowed for all users. If the pattern takes the form USER@HOST then USER and HOST are separately checked, restricting logins to particular users from particular hosts. HOST criteria may additionally contain addresses to match in CIDR address/masklen format. The allow/deny users directives are processed in the following order: <b>DenyUsers</b> <b>AllowUsers</b></p>
<p>See PATTERNS in ssh_config5 for more information on patterns. This keyword may appear multiple times in <b>sshd_config</b> with each instance appending to the list. <i> Optional. Type list of uniline. </i></p> <h3>DisableForwarding</h3>
<p>Disables all forwarding features, including X11, ssh-agent1, TCP and StreamLocal. This option overrides all other forwarding-related options and may simplify restricted configurations. <i> Optional. Type uniline. </i></p> <h3>ExposeAuthInfo</h3>
<p>Writes a temporary file containing a list of authentication methods and public credentials (e.g. keys) used to authenticate the user. The location of the file is exposed to the user session through the <b>SSH_USER_AUTH</b> environment variable. The default is <b>no</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>ForceCommand</h3>
<p>Forces the execution of the command specified by <b>ForceCommand</b> ignoring any command supplied by the client and ~/.ssh/rc if present. The command is invoked by using the user's login shell with the -c option. This applies to shell, command, or subsystem execution. It is most useful inside a <b>Match</b> block. The command originally supplied by the client is available in the <b>SSH_ORIGINAL_COMMAND</b> environment variable. Specifying a command of <b>internal-sftp</b> will force the use of an in-process SFTP server that requires no support files when used with <b>ChrootDirectory</b> The default is <b>none</b> <i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>none</dd>
</dl> <h3>GatewayPorts</h3>
<p>Specifies whether remote hosts are allowed to connect to ports forwarded for the client. By default, <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) binds remote port forwardings to the loopback address. This prevents other remote hosts from connecting to forwarded ports. <b>GatewayPorts</b> can be used to specify that sshd should allow remote port forwardings to bind to non-loopback addresses, thus allowing other hosts to connect. The argument may be <b>no</b> to force remote port forwardings to be available to the local host only, <b>yes</b> to force remote port forwardings to bind to the wildcard address, or <b>clientspecified</b> to allow the client to select the address to which the forwarding is bound. The default is <b>no</b> <i> Optional. Type enum. choice: 'clientspecified', 'no', 'yes'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>GSSAPIAuthentication</h3>
<p>Specifies whether user authentication based on GSSAPI is allowed. The default is <b>no</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>HostbasedAcceptedAlgorithms</h3>
<p>Specifies the signature algorithms that will be accepted for hostbased authentication as a list of comma-separated patterns. Alternately if the specified list begins with a '+' character, then the specified signature algorithms will be appended to the default set instead of replacing them. If the specified list begins with a '-' character, then the specified signature algorithms (including wildcards) will be removed from the default set instead of replacing them. If the specified list begins with a '^' character, then the specified signature algorithms will be placed at the head of the default set. The default for this option is: ssh-ed25519-cert-v01@openssh.com, ecdsa-sha2-nistp256-cert-v01@openssh.com, ecdsa-sha2-nistp384-cert-v01@openssh.com, ecdsa-sha2-nistp521-cert-v01@openssh.com, sk-ssh-ed25519-cert-v01@openssh.com, sk-ecdsa-sha2-nistp256-cert-v01@openssh.com, rsa-sha2-512-cert-v01@openssh.com, rsa-sha2-256-cert-v01@openssh.com, ssh-ed25519, ecdsa-sha2-nistp256, ecdsa-sha2-nistp384, ecdsa-sha2-nistp521, sk-ssh-ed25519@openssh.com, sk-ecdsa-sha2-nistp256@openssh.com, rsa-sha2-512, rsa-sha2-256</p>
<p>The list of available signature algorithms may also be obtained using Qq ssh -Q HostbasedAcceptedAlgorithms . This was formerly named HostbasedAcceptedKeyTypes. <i> Optional. Type uniline. </i></p> <h3>HostbasedAuthentication</h3>
<p>Specifies whether rhosts or /etc/hosts.equiv authentication together with successful public key client host authentication is allowed (host-based authentication). The default is <b>no</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>HostbasedUsesNameFromPacketOnly</h3>
<p>Specifies whether or not the server will attempt to perform a reverse name lookup when matching the name in the ~/.shosts ~/.rhosts and /etc/hosts.equiv files during <b>HostbasedAuthentication</b> A setting of <b>yes</b> means that <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) uses the name supplied by the client rather than attempting to resolve the name from the TCP connection itself. The default is <b>no</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>IgnoreRhosts</h3>
<p>Specifies whether to ignore per-user .rhosts and .shosts files during <b>HostbasedAuthentication</b> The system-wide /etc/hosts.equiv and /etc/ssh/shosts.equiv are still used regardless of this setting.</p>
<p>Accepted values are <b>yes</b> (the default) to ignore all per-user files, <b>shosts-only</b> to allow the use of .shosts but to ignore .rhosts or <b>no</b> to allow both .shosts and rhosts. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>yes</dd>
</dl> <h3>Include</h3>
<p>Include the specified configuration file(s). Multiple pathnames may be specified and each pathname may contain <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) wildcards that will be expanded and processed in lexical order. Files without absolute paths are assumed to be in /etc/ssh An <b>Include</b> directive may appear inside a <b>Match</b> block to perform conditional inclusion. <i> Optional. Type list of uniline. </i></p> <h3>IPQoS</h3>
<p>Specifies the <i>Differentiated Services Field Codepoint (DSCP) </i> value for the connection. Accepted values are <b>af11</b> <b>af12</b> <b>af13</b> <b>af21</b> <b>af22</b> <b>af23</b> <b>af31</b> <b>af32</b> <b>af33</b> <b>af41</b> <b>af42</b> <b>af43</b> <b>cs0</b> <b>cs1</b> <b>cs2</b> <b>cs3</b> <b>cs4</b> <b>cs5</b> <b>cs6</b> <b>cs7</b> <b>ef</b> <b>le</b> a numeric value, or <b>none</b> to use the operating system default. This option may take one or two arguments, separated by whitespace. If one argument is specified, it is used as the packet class unconditionally. If two values are specified, the first is automatically selected for interactive sessions and the second for non-interactive sessions. The default is <b>ef</b> (Expedited Forwarding) for interactive sessions and <b>none</b> (the operating system default) for non-interactive sessions. <i> Optional. Type uniline. </i></p> <h3>KbdInteractiveAuthentication</h3>
<p>Specifies whether to allow keyboard-interactive authentication. The default is <b>yes</b> The argument to this keyword must be <b>yes</b> or <b>no</b> <b>ChallengeResponseAuthentication</b> is a deprecated alias for this. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>yes</dd>
</dl>
<p>Note: KbdInteractiveAuthentication is migrated with '$old' and with:</p>
<dl> 
<dt>•</dt> 
<dd>$old =&gt; &quot;- ChallengeResponseAuthentication&quot;</dd>
</dl> <h3>KerberosAuthentication</h3>
<p>Specifies whether the password provided by the user for <b>PasswordAuthentication</b> will be validated through the Kerberos KDC. To use this option, the server needs a Kerberos servtab which allows the verification of the KDC's identity. The default is <b>no</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>LogLevel</h3>
<p>Gives the verbosity level that is used when logging messages from <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8). The possible values are: QUIET, FATAL, ERROR, INFO, VERBOSE, DEBUG, DEBUG1, DEBUG2, and DEBUG3. The default is INFO. DEBUG and DEBUG1 are equivalent. DEBUG2 and DEBUG3 each specify higher levels of debugging output. Logging with a DEBUG level violates the privacy of users and is not recommended. <i> Optional. Type enum. choice: 'DEBUG', 'DEBUG1', 'DEBUG2', 'DEBUG3', 'ERROR', 'FATAL', 'INFO', 'QUIET', 'VERBOSE'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>INFO</dd>
</dl> <h3>MaxAuthTries</h3>
<p>Specifies the maximum number of authentication attempts permitted per connection. Once the number of failures reaches half this value, additional failures are logged. The default is 6. <i> Optional. Type integer. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>6</dd>
</dl> <h3>MaxSessions</h3>
<p>Specifies the maximum number of open shell, login or subsystem (e.g. sftp) sessions permitted per network connection. Multiple sessions may be established by clients that support connection multiplexing. Setting <b>MaxSessions</b> to 1 will effectively disable session multiplexing, whereas setting it to 0 will prevent all shell, login and subsystem sessions while still permitting forwarding. The default is 10. <i> Optional. Type integer. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>10</dd>
</dl> <h3>PAMServiceName</h3>
<p>Specifies the service name used for Pluggable Authentication Modules (PAM) authentication, authorisation and session controls when <b>UsePAM</b> is enabled. The default is <b>sshd</b> <i> Optional. Type uniline. </i></p> <h3>PasswordAuthentication</h3>
<p>Specifies whether password authentication is allowed. The default is <b>yes</b> <i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>sshd</dd>
</dl> <h3>PermitEmptyPasswords</h3>
<p>When password authentication is allowed, it specifies whether the server allows login to accounts with empty password strings. The default is <b>no</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>PermitListen</h3>
<p>Specifies the addresses/ports on which a remote TCP port forwarding may listen. The listen specification must be one of the following forms:</p>
<p><b>PermitListen</b> <i>port</i> <b>PermitListen</b> <i>host : port</i></p>
<p>Multiple permissions may be specified by separating them with whitespace. An argument of <b>any</b> can be used to remove all restrictions and permit any listen requests. An argument of <b>none</b> can be used to prohibit all listen requests. The host name may contain wildcards as described in the PATTERNS section in ssh_config5. The wildcard '*' can also be used in place of a port number to allow all ports. By default all port forwarding listen requests are permitted. Note that the <b>GatewayPorts</b> option may further restrict which addresses may be listened on. Note also that <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) will request a listen host of ''localhost'' if no listen host was specifically requested, and this name is treated differently to explicit localhost addresses of ''127.0.0.1'' and ''::1'' <i> Optional. Type list of uniline. </i></p> <h3>PermitOpen</h3>
<p>Specifies the destinations to which TCP port forwarding is permitted. The forwarding specification must be one of the following forms:</p>
<p><b>PermitOpen</b> <i>host : port</i> <b>PermitOpen</b> <i>IPv4_addr : port</i> <b>PermitOpen</b> <i>[ IPv6_addr ] : port</i></p>
<p>Multiple forwards may be specified by separating them with whitespace. An argument of <b>any</b> can be used to remove all restrictions and permit any forwarding requests. An argument of <b>none</b> can be used to prohibit all forwarding requests. The wildcard '*' can be used for host or port to allow all hosts or ports respectively. Otherwise, no pattern matching or address lookups are performed on supplied names. By default all port forwarding requests are permitted. <i> Optional. Type list of uniline. </i></p> <h3>PermitRootLogin</h3>
<p>Specifies whether root can log in using <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1). The argument must be <b>yes</b> <b>prohibit-password</b> <b>forced-commands-only</b> or <b>no</b> The default is <b>prohibit-password</b></p>
<p>If this option is set to <b>prohibit-password</b> (or its deprecated alias, <b>without-password )</b> password and keyboard-interactive authentication are disabled for root.</p>
<p>If this option is set to <b>forced-commands-only</b> root login with public key authentication will be allowed, but only if the <i>command</i> option has been specified (which may be useful for taking remote backups even if root login is normally not allowed). All other authentication methods are disabled for root.</p>
<p>If this option is set to <b>no</b> root is not allowed to log in. <i> Optional. Type enum. choice: 'forced-commands-only', 'no', 'prohibit-password', 'yes'. </i></p> <h3>PermitTTY</h3>
<p>Specifies whether <b><a href="/docs/linux/man/4-pty/">pty</a></b>(4) allocation is permitted. The default is <b>yes</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>yes</dd>
</dl> <h3>PermitTunnel</h3>
<p>Specifies whether <b><a href="/docs/linux/man/4-tun/">tun</a></b>(4) device forwarding is allowed. The argument must be <b>yes</b> <b>point-to-point</b> (layer 3), <b>ethernet</b> (layer 2), or <b>no</b> Specifying <b>yes</b> permits both <b>point-to-point</b> and <b>ethernet</b> The default is <b>no</b></p>
<p>Independent of this setting, the permissions of the selected <b><a href="/docs/linux/man/4-tun/">tun</a></b>(4) device must allow access to the user. <i> Optional. Type enum. choice: 'ethernet', 'no', 'point-to-point', 'yes'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>PermitUserRC</h3>
<p>Specifies whether any ~/.ssh/rc file is executed. The default is <b>yes</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>yes</dd>
</dl> <h3>PubkeyAcceptedAlgorithms</h3>
<p>Specifies the signature algorithms that will be accepted for public key authentication as a list of comma-separated patterns. Alternately if the specified list begins with a '+' character, then the specified algorithms will be appended to the default set instead of replacing them. If the specified list begins with a '-' character, then the specified algorithms (including wildcards) will be removed from the default set instead of replacing them. If the specified list begins with a '^' character, then the specified algorithms will be placed at the head of the default set. The default for this option is: ssh-ed25519-cert-v01@openssh.com, ecdsa-sha2-nistp256-cert-v01@openssh.com, ecdsa-sha2-nistp384-cert-v01@openssh.com, ecdsa-sha2-nistp521-cert-v01@openssh.com, sk-ssh-ed25519-cert-v01@openssh.com, sk-ecdsa-sha2-nistp256-cert-v01@openssh.com, rsa-sha2-512-cert-v01@openssh.com, rsa-sha2-256-cert-v01@openssh.com, ssh-ed25519, ecdsa-sha2-nistp256, ecdsa-sha2-nistp384, ecdsa-sha2-nistp521, sk-ssh-ed25519@openssh.com, sk-ecdsa-sha2-nistp256@openssh.com, rsa-sha2-512, rsa-sha2-256</p>
<p>The list of available signature algorithms may also be obtained using Qq ssh -Q PubkeyAcceptedAlgorithms . <i> Optional. Type uniline. </i></p> <h3>PubkeyAuthOptions</h3>
<p>Sets one or more public key authentication options. The supported keywords are: <b>none</b> (the default; indicating no additional options are enabled), <b>touch-required</b> and <b>verify-required</b></p>
<p>The <b>touch-required</b> option causes public key authentication using a FIDO authenticator algorithm (i.e. <b>ecdsa-sk</b> or <b>ed25519-sk</b> to always require the signature to attest that a physically present user explicitly confirmed the authentication (usually by touching the authenticator). By default, <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) requires user presence unless overridden with an authorized_keys option. The <b>touch-required</b> flag disables this override.</p>
<p>The <b>verify-required</b> option requires a FIDO key signature attest that the user was verified, e.g. via a PIN.</p>
<p>Neither the <b>touch-required</b> or <b>verify-required</b> options have any effect for other, non-FIDO, public key types. <i> Optional. Type enum. choice: 'none', 'touch-required', 'verify-required'. </i></p> <h3>PubkeyAuthentication</h3>
<p>Specifies whether public key authentication is allowed. The default is <b>yes</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>yes</dd>
</dl> <h3>RefuseConnection</h3>
<p>Indicates that <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) should unconditionally terminate the connection. Additionally, a <b>refuseconnection</b> penalty may be recorded against the source of the connection if <b>PerSourcePenalties</b> are enabled. This option is only really useful in a <b>Match</b> block. <i> Optional. Type uniline. </i></p> <h3>RekeyLimit</h3>
<p>Specifies the maximum amount of data that may be transmitted or received before the session key is renegotiated, optionally followed by a maximum amount of time that may pass before the session key is renegotiated. The first argument is specified in bytes and may have a suffix of 'K' 'M' or 'G' to indicate Kilobytes, Megabytes, or Gigabytes, respectively. The default is between '1G' and '4G' depending on the cipher. The optional second value is specified in seconds and may use any of the units documented in the <i>TIME FORMATS</i> section. The default value for <b>RekeyLimit</b> is <b>default none</b> which means that rekeying is performed after the cipher's default amount of data has been sent or received and no time based rekeying is done. <i> Optional. Type uniline. </i></p> <h3>RevokedKeys</h3>
<p>Specifies revoked public keys file, or <b>none</b> to not use one. Keys listed in this file will be refused for public key authentication. Note that if this file is not readable, then public key authentication will be refused for all users. Keys may be specified as a text file, listing one public key per line, or as an OpenSSH Key Revocation List (KRL) as generated by ssh-keygen1. For more information on KRLs, see the KEY REVOCATION LISTS section in ssh-keygen1. <i> Optional. Type uniline. </i></p> <h3>SetEnv</h3>
<p>Specifies one or more environment variables to set in child sessions started by <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) as ''NAME=VALUE'' The environment value may be quoted (e.g. if it contains whitespace characters). Environment variables set by <b>SetEnv</b> override the default environment and any variables specified by the user via <b>AcceptEnv</b> or <b>PermitUserEnvironment</b> <i> Optional. Type uniline. </i></p> <h3>StreamLocalBindMask</h3>
<p>Sets the octal file creation mode mask (umask) used when creating a Unix-domain socket file for local or remote port forwarding. This option is only used for port forwarding to a Unix-domain socket file.</p>
<p>The default value is 0177, which creates a Unix-domain socket file that is readable and writable only by the owner. Note that not all operating systems honor the file mode on Unix-domain socket files. <i> Optional. Type uniline. </i></p> <h3>StreamLocalBindUnlink</h3>
<p>Specifies whether to remove an existing Unix-domain socket file for local or remote port forwarding before creating a new one. If the socket file already exists and <b>StreamLocalBindUnlink</b> is not enabled, <b>sshd</b> will be unable to forward the port to the Unix-domain socket file. This option is only used for port forwarding to a Unix-domain socket file.</p>
<p>The argument must be <b>yes</b> or <b>no</b> The default is <b>no</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>TrustedUserCAKeys</h3>
<p>Specifies a file containing public keys of certificate authorities that are trusted to sign user certificates for authentication, or <b>none</b> to not use one. Keys are listed one per line; empty lines and comments starting with '#' are allowed. If a certificate is presented for authentication and has its signing CA key listed in this file, then it may be used for authentication for any user listed in the certificate's principals list. Note that certificates that lack a list of principals will not be permitted for authentication using <b>TrustedUserCAKeys</b> For more details on certificates, see the CERTIFICATES section in ssh-keygen1. <i> Optional. Type uniline. </i></p> <h3>UnusedConnectionTimeout</h3>
<p>Specifies whether and how quickly <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) should close client connections with no open channels. Open channels include active shell, command execution or subsystem sessions, connected network, socket, agent or X11 forwardings. Forwarding listeners, such as those from the <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) -<b>R</b> flag, are not considered as open channels and do not prevent the timeout. The timeout value is specified in seconds or may use any of the units documented in the <i>TIME</i> <i>FORMATS</i> section.</p>
<p>Note that this timeout starts when the client connection completes user authentication but before the client has an opportunity to open any channels. Caution should be used when using short timeout values, as they may not provide sufficient time for the client to request and open its channels before terminating the connection.</p>
<p>The default <b>none</b> is to never expire connections for having no open channels. This option may be useful in conjunction with <b>ChannelTimeout</b> <i> Optional. Type uniline. </i></p> <h3>X11DisplayOffset</h3>
<p>Specifies the first display number available for <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8)Ns's X11 forwarding. This prevents sshd from interfering with real X11 servers. The default is 10. <i> Optional. Type uniline. </i></p> <h3>X11Forwarding</h3>
<p>Specifies whether X11 forwarding is permitted. The argument must be <b>yes</b> or <b>no</b> The default is <b>no</b></p>
<p>When X11 forwarding is enabled, there may be additional exposure to the server and to client displays if the <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) proxy display is configured to listen on the wildcard address (see <b>X11UseLocalhost )</b> though this is not the default. Additionally, the authentication spoofing and authentication data verification and substitution occur on the client side. The security risk of using X11 forwarding is that the client's X11 display server may be exposed to attack when the SSH client requests forwarding (see the warnings for <b>ForwardX11</b> in ssh_config5). A system administrator may have a stance in which they want to protect clients that may expose themselves to attack by unwittingly requesting X11 forwarding, which can warrant a <b>no</b> setting.</p>
<p>Note that disabling X11 forwarding does not prevent users from forwarding X11 traffic, as users can always install their own forwarders. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>X11UseLocalhost</h3>
<p>Specifies whether <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) should bind the X11 forwarding server to the loopback address or to the wildcard address. By default, sshd binds the forwarding server to the loopback address and sets the hostname part of the <b>DISPLAY</b> environment variable to <b>localhost</b> This prevents remote hosts from connecting to the proxy display. However, some older X11 clients may not function with this configuration. <b>X11UseLocalhost</b> may be set to <b>no</b> to specify that the forwarding server should be bound to the wildcard address. The argument must be <b>yes</b> or <b>no</b> The default is <b>yes</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>yes</dd>
</dl> <h3>AuthorizedKeysFile2</h3>
<p>This parameter is now ignored by Ssh. <b>Deprecated</b> <i> Optional. Type list of uniline. </i></p> <h3>ChallengeResponseAuthentication</h3>
<p><b>Deprecated</b> <i> Optional. Type boolean. </i></p> <h3>KeyRegenerationInterval</h3>
<p><b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>Protocol</h3>
<p><b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>RDomain</h3>
<p><b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>RSAAuthentication</h3>
<p><b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>RhostsRSAAuthentication</h3>
<p><b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>UsePrivilegeSeparation</h3>
<p><b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL2</dt> 

</dl>
