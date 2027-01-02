---
title: "Config::Model::models::SystemSsh(3)"
name: "config-model-models-systemssh"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-systemssh/"
description: "Config::Model::models::SystemSsh – Configuration class SystemSsh"
---

<p>Config::Model::models::SystemSsh – Configuration class SystemSsh</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>Configuration class used by Config::Model to edit or validate /etc/ssh/ssh_config (as root)</p> <h2>Elements</h2> <h3>Host</h3>
<p>Restricts the following declarations (up to the next <b>Host</b> or <b>Match</b> keyword) to be only for those hosts that match one of the patterns given after the keyword. If more than one pattern is provided, they should be separated by whitespace. A single '*' as a pattern can be used to provide global defaults for all hosts. The host is usually the <i>hostname</i> argument given on the command line (see the <b>CanonicalizeHostname</b> keyword for exceptions).</p>
<p>A pattern entry may be negated by prefixing it with an exclamation mark ('!' ) If a negated entry is matched, then the <b>Host</b> entry is ignored, regardless of whether any other patterns on the line match. Negated matches are therefore useful to provide exceptions for wildcard matches.</p>
<p>See <i>PATTERNS</i> for more information on patterns. <i> Optional. Type hash of node of class Ssh::HostElement . </i></p> <h3>AddKeysToAgent</h3>
<p>Specifies whether keys should be automatically added to a running ssh-agent1. If this option is set to <b>yes</b> and a key is loaded from a file, the key and its passphrase are added to the agent with the default lifetime, as if by ssh-add1. If this option is set to <b>ask</b> <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) will require confirmation using the <b>SSH_ASKPASS</b> program before adding a key (see ssh-add1 for details). If this option is set to <b>confirm</b> each use of the key must be confirmed, as if the -<b>c</b> option was specified to ssh-add1. If this option is set to <b>no</b> no keys are added to the agent. Alternately, this option may be specified as a time interval using the format described in the <i>TIME FORMATS</i> section of sshd_config5 to specify the key's lifetime in ssh-agent1, after which it will automatically be removed. The argument must be <b>no</b> (the default), <b>yes</b> <b>confirm</b> (optionally followed by a time interval), <b>ask</b> or a time interval. <i> Optional. Type enum. choice: 'ask', 'confirm', 'no', 'yes'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>AddressFamily</h3>
<p>Specifies which address family to use when connecting. Valid arguments are <b>any</b> (the default), <b>inet</b> (use IPv4 only), or <b>inet6</b> (use IPv6 only). <i> Optional. Type enum. choice: 'any', 'inet', 'inet6'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>any</dd>
</dl> <h3>BatchMode</h3>
<p>If set to <b>yes</b> user interaction such as password prompts and host key confirmation requests will be disabled. In addition, the <b>ServerAliveInterval</b> option will be set to 300 seconds by default (Debian-specific). This option is useful in scripts and other batch jobs where no user is present to interact with <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), and where it is desirable to detect a broken network swiftly. The argument must be <b>yes</b> or <b>no</b> (the default). <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>BindAddress</h3>
<p>Use the specified address on the local machine as the source address of the connection. Only useful on systems with more than one address. <i> Optional. Type uniline. </i></p> <h3>BindInterface</h3>
<p>Use the address of the specified interface on the local machine as the source address of the connection. <i> Optional. Type uniline. </i></p> <h3>CanonicalDomains</h3>
<p>When <b>CanonicalizeHostname</b> is enabled, this option specifies the list of domain suffixes in which to search for the specified destination host. <i> Optional. Type uniline. </i></p> <h3>CanonicalizeFallbackLocal</h3>
<p>Specifies whether to fail with an error when hostname canonicalization fails. The default, <b>yes</b> will attempt to look up the unqualified hostname using the system resolver's search rules. A value of <b>no</b> will cause <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) to fail instantly if <b>CanonicalizeHostname</b> is enabled and the target hostname cannot be found in any of the domains specified by <b>CanonicalDomains</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>yes</dd>
</dl> <h3>CanonicalizeHostname</h3>
<p>Controls whether explicit hostname canonicalization is performed. The default, <b>no</b> is not to perform any name rewriting and let the system resolver handle all hostname lookups. If set to <b>yes</b> then, for connections that do not use a <b>ProxyCommand</b> or <b>ProxyJump</b> <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) will attempt to canonicalize the hostname specified on the command line using the <b>CanonicalDomains</b> suffixes and <b>CanonicalizePermittedCNAMEs</b> rules. If <b>CanonicalizeHostname</b> is set to <b>always</b> then canonicalization is applied to proxied connections too.</p>
<p>If this option is enabled, then the configuration files are processed again using the new target name to pick up any new configuration in matching <b>Host</b> and <b>Match</b> stanzas. A value of <b>none</b> disables the use of a <b>ProxyJump</b> host. <i> Optional. Type enum. choice: 'always', 'no', 'none', 'yes'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>CanonicalizeMaxDots</h3>
<p>Specifies the maximum number of dot characters in a hostname before canonicalization is disabled. The default, 1, allows a single dot (i.e. hostname.subdomain). <i> Optional. Type integer. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>1</dd>
</dl> <h3>CanonicalizePermittedCNAMEs</h3>
<p>Specifies rules to determine whether CNAMEs should be followed when</p>
<p>canonicalizing hostnames. The rules consist of one or more arguments of <i>source_domain_list : </i> <i>target_domain_list</i> where <i>source_domain_list</i> is a pattern-list of domains that may follow CNAMEs in canonicalization, and <i>target_domain_list</i> is a pattern-list of domains that they may resolve to.</p>
<p>For example, Qq *.a.example.com:*.b.example.com,*.c.example.com will allow hostnames matching Qq *.a.example.com to be canonicalized to names in the Qq *.b.example.com or Qq *.c.example.com domains.</p>
<p>A single argument of Qq none causes no CNAMEs to be considered for canonicalization. This is the default behaviour. <i> Optional. Type uniline. </i></p> <h3>CASignatureAlgorithms</h3>
<p>Specifies which algorithms are allowed for signing of certificates by certificate authorities (CAs). The default is: ssh-ed25519, ecdsa-sha2-nistp256, ecdsa-sha2-nistp384, ecdsa-sha2-nistp521, sk-ssh-ed25519@openssh.com, sk-ecdsa-sha2-nistp256@openssh.com, rsa-sha2-512, rsa-sha2-256</p>
<p>If the specified list begins with a '+' character, then the specified algorithms will be appended to the default set instead of replacing them. If the specified list begins with a '-' character, then the specified algorithms (including wildcards) will be removed from the default set instead of replacing them.</p>
<p><b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) will not accept host certificates signed using algorithms other than those specified. <i> Optional. Type uniline. </i></p> <h3>CertificateFile</h3>
<p>Specifies a file from which the user's certificate is read. A corresponding private key must be provided separately in order to use this certificate either from an <b>IdentityFile</b> directive or -<b>i</b> flag to <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), via ssh-agent1, or via a <b>PKCS11Provider</b> or <b>SecurityKeyProvider</b></p>
<p>Arguments to <b>CertificateFile</b> may use the tilde syntax to refer to a user's home directory, the tokens described in the <i>TOKENS</i> section and environment variables as described in the <i>ENVIRONMENT VARIABLES</i> section.</p>
<p>It is possible to have multiple certificate files specified in configuration files; these certificates will be tried in sequence. Multiple <b>CertificateFile</b> directives will add to the list of certificates used for authentication. <i> Optional. Type uniline. </i></p> <h3>ChannelTimeout</h3>
<p>Specifies whether and how quickly <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) should close inactive channels. Timeouts are specified as one or more ''type=interval'' pairs separated by whitespace, where the ''type'' must be the special keyword ''global'' or a channel type name from the list below, optionally containing wildcard characters.</p>
<p>The timeout value ''interval'' is specified in seconds or may use any of the units documented in the <i>TIME FORMATS</i> section. For example, ''session=5m'' would cause interactive sessions to terminate after five minutes of inactivity. Specifying a zero value disables the inactivity timeout.</p>
<p>The special timeout ''global'' applies to all active channels, taken together. Traffic on any active channel will reset the timeout, but when the timeout expires then all open channels will be closed. Note that this global timeout is not matched by wildcards and must be specified explicitly.</p>
<p>The available channel type names include:</p>
<p><b>agent-connection</b> Open connections to ssh-agent1. <b>direct-tcpip ,</b> <b>direct-streamlocal@openssh.com</b> Open TCP or Unix socket (respectively) connections that have been established from an <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) local forwarding, i.e. <b>LocalForward</b> or <b>DynamicForward</b> <b>forwarded-tcpip ,</b> <b>forwarded-streamlocal@openssh.com</b> Open TCP or Unix socket (respectively) connections that have been established to an <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) listening on behalf of an <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) remote forwarding, i.e. <b>RemoteForward</b> <b>session</b> The interactive main session, including shell session, command execution, <b><a href="/docs/linux/man/1-scp/">scp</a></b>(1), <b><a href="/docs/linux/man/1-sftp/">sftp</a></b>(1), etc. <b>tun-connection</b> Open <b>TunnelForward</b> connections. <b>x11-connection</b> Open X11 forwarding sessions.</p>
<p>Note that in all the above cases, terminating an inactive session does not guarantee to remove all resources associated with the session, e.g. shell processes or X11 clients relating to the session may continue to execute.</p>
<p>Moreover, terminating an inactive channel or session does not necessarily close the SSH connection, nor does it prevent a client from requesting another channel of the same type. In particular, expiring an inactive forwarding session does not prevent another identical forwarding from being subsequently created.</p>
<p>The default is not to expire channels of any type for inactivity. <i> Optional. Type uniline. </i></p> <h3>CheckHostIP</h3>
<p>If set to <b>yes</b> <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) will additionally check the host IP address in the known_hosts file. This allows it to detect if a host key changed due to DNS spoofing and will add addresses of destination hosts to ~/.ssh/known_hosts in the process, regardless of the setting of <b>StrictHostKeyChecking</b> If the option is set to <b>no</b> (the default), the check will not be executed. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>Ciphers</h3>
<p>Specifies the ciphers allowed and their order of preference. Multiple ciphers must be comma-separated. If the specified list begins with a '+' character, then the specified ciphers will be appended to the default set instead of replacing them. If the specified list begins with a '-' character, then the specified ciphers (including wildcards) will be removed from the default set instead of replacing them. If the specified list begins with a '^' character, then the specified ciphers will be placed at the head of the default set.</p>
<p>The supported ciphers are: 3des-cbc aes128-cbc aes192-cbc aes256-cbc aes128-ctr aes192-ctr aes256-ctr aes128-gcm@openssh.comaes256-gcm@openssh.comchacha20-poly1305@openssh.com</p>
<p>The default is: chacha20-poly1305@openssh.com, aes128-gcm@openssh.com, aes256-gcm@openssh.com, aes128-ctr, aes192-ctr, aes256-ctr</p>
<p>The list of available ciphers may also be obtained using Qq ssh -Q cipher . <i> Optional. Type uniline. </i></p> <h3>ClearAllForwardings</h3>
<p>Specifies that all local, remote, and dynamic port forwardings specified in the configuration files or on the command line be cleared. This option is primarily useful when used from the <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) command line to clear port forwardings set in configuration files, and is automatically set by <b><a href="/docs/linux/man/1-scp/">scp</a></b>(1) and <b><a href="/docs/linux/man/1-sftp/">sftp</a></b>(1). The argument must be <b>yes</b> or <b>no</b> (the default). <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>Compression</h3>
<p>Specifies whether to use compression. The argument must be <b>yes</b> or <b>no</b> (the default). <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>ConnectionAttempts</h3>
<p>Specifies the number of tries (one per second) to make before exiting. The argument must be an integer. This may be useful in scripts if the connection sometimes fails. The default is 1. <i> Optional. Type integer. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>1</dd>
</dl> <h3>ConnectTimeout</h3>
<p>Specifies the timeout (in seconds) used when connecting to the SSH server, instead of using the default system TCP timeout. This timeout is applied both to establishing the connection and to performing the initial SSH protocol handshake and key exchange. <b>SetupTimeOut</b> is a Debian-specific compatibility alias for this option. <i> Optional. Type integer. </i></p> <h3>ControlMaster</h3>
<p>Enables the sharing of multiple sessions over a single network connection. When set to <b>yes</b> <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) will listen for connections on a control socket specified using the <b>ControlPath</b> argument. Additional sessions can connect to this socket using the same <b>ControlPath</b> with <b>ControlMaster</b> set to <b>no</b> (the default). These sessions will try to reuse the master instance's network connection rather than initiating new ones, but will fall back to connecting normally if the control socket does not exist, or is not listening.</p>
<p>Setting this to <b>ask</b> will cause <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) to listen for control connections, but require confirmation using ssh-askpass1. If the <b>ControlPath</b> cannot be opened, <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) will continue without connecting to a master instance.</p>
<p>X11 and ssh-agent1 forwarding is supported over these multiplexed connections, however the display and agent forwarded will be the one belonging to the master connection i.e. it is not possible to forward multiple displays or agents.</p>
<p>Two additional options allow for opportunistic multiplexing: try to use a master connection but fall back to creating a new one if one does not already exist. These options are: <b>auto</b> and <b>autoask</b> The latter requires confirmation like the <b>ask</b> option. <i> Optional. Type enum. choice: 'ask', 'auto', 'autoask', 'no', 'yes'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>ControlPath</h3>
<p>Specify the path to the control socket used for connection sharing as described in the <b>ControlMaster</b> section above or the string <b>none</b> to disable connection sharing. Arguments to <b>ControlPath</b> may use the tilde syntax to refer to a user's home directory, the tokens described in the <i>TOKENS</i> section and environment variables as described in the <i>ENVIRONMENT VARIABLES</i> section. It is recommended that any <b>ControlPath</b> used for opportunistic connection sharing include at least %h, %p, and %r (or alternatively %C) and be placed in a directory that is not writable by other users. This ensures that shared connections are uniquely identified. <i> Optional. Type uniline. </i></p> <h3>ControlPersist</h3>
<p>When used in conjunction with <b>ControlMaster</b> specifies that the master connection should remain open in the background (waiting for future client connections) after the initial client connection has been closed. If set to <b>no</b> (the default), then the master connection will not be placed into the background, and will close as soon as the initial client connection is closed. If set to <b>yes</b> or 0, then the master connection will remain in the background indefinitely (until killed or closed via a mechanism such as the Qq ssh -O exit ) . If set to a time in seconds, or a time in any of the formats documented in sshd_config5, then the backgrounded master connection will automatically terminate after it has remained idle (with no client connections) for the specified time. <i> Optional. Type uniline. </i></p> <h3>DynamicForward</h3>
<p>Specifies that a TCP port on the local machine be forwarded over the secure channel, and the application protocol is then used to determine where to connect to from the remote machine.</p>
<p>The argument must be [<i>bind_address : port</i> ] IPv6 addresses can be specified by enclosing addresses in square brackets. By default, the local port is bound in accordance with the <b>GatewayPorts</b> setting. However, an explicit <i>bind_address</i> may be used to bind the connection to a specific address. The <i>bind_address</i> of <b>localhost</b> indicates that the listening port be bound for local use only, while an empty address or '*' indicates that the port should be available from all interfaces.</p>
<p>Currently the SOCKS4 and SOCKS5 protocols are supported, and <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) will act as a SOCKS server. Multiple forwardings may be specified, and additional forwardings can be given on the command line. Only the superuser can forward privileged ports. <i> Optional. Type list of uniline. </i></p> <h3>EnableEscapeCommandline</h3>
<p>Enables the command line option in the <b>EscapeChar</b> menu for interactive sessions (default '~C' ) . By default, the command line is disabled. <i> Optional. Type uniline. </i></p> <h3>EnableSSHKeysign</h3>
<p>Setting this option to <b>yes</b> in the global client configuration file /etc/ssh/ssh_config enables the use of the helper program ssh-keysign8 during <b>HostbasedAuthentication</b> The argument must be <b>yes</b> or <b>no</b> (the default). This option should be placed in the non-hostspecific section. See ssh-keysign8 for more information. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>EscapeChar</h3>
<p>Sets the escape character (default: '~' ) . The escape character can also be set on the command line. The argument should be a single character, '^' followed by a letter, or <b>none</b> to disable the escape character entirely (making the connection transparent for binary data). <i> Optional. Type uniline. </i></p> <h3>ExitOnForwardFailure</h3>
<p>Specifies whether <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) should terminate the connection if it cannot set up all requested dynamic, tunnel, local, and remote port forwardings, (e.g. if either end is unable to bind and listen on a specified port). Note that <b>ExitOnForwardFailure</b> does not apply to connections made over port forwardings and will not, for example, cause <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) to exit if TCP connections to the ultimate forwarding destination fail. The argument must be <b>yes</b> or <b>no</b> (the default). <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>FingerprintHash</h3>
<p>Specifies the hash algorithm used when displaying key fingerprints. Valid options are: <b>md5</b> and <b>sha256</b> (the default). <i> Optional. Type enum. choice: 'md5', 'sha256'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>sha256</dd>
</dl> <h3>ForkAfterAuthentication</h3>
<p>Requests <b>ssh</b> to go to background just before command execution. This is useful if <b>ssh</b> is going to ask for passwords or passphrases, but the user wants it in the background. This implies the <b>StdinNull</b> configuration option being set to ''yes'' The recommended way to start X11 programs at a remote site is with something like <b>ssh -f host xterm</b> which is the same as <b>ssh host</b> <b>xterm</b> if the <b>ForkAfterAuthentication</b> configuration option is set to ''yes''</p>
<p>If the <b>ExitOnForwardFailure</b> configuration option is set to ''yes'' then a client started with the <b>ForkAfterAuthentication</b> configuration option being set to ''yes'' will wait for all remote port forwards to be successfully established before placing itself in the background. The argument to this keyword must be <b>yes</b> (same as the -<b>f</b> option) or <b>no</b> (the default). <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>ForwardAgent</h3>
<p>Specifies whether the connection to the authentication agent (if any) will be forwarded to the remote machine. The argument may be <b>yes</b> <b>no</b> (the default), an explicit path to an agent socket or the name of an environment variable (beginning with '$' in which to find the path.</p>
<p>Agent forwarding should be enabled with caution. Users with the ability to bypass file permissions on the remote host (for the agent's Unix-domain socket) can access the local agent through the forwarded connection. An attacker cannot obtain key material from the agent, however they can perform operations on the keys that enable them to authenticate using the identities loaded into the agent. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>ForwardX11</h3>
<p>Specifies whether X11 connections will be automatically redirected over the secure channel and <b>DISPLAY</b> set. The argument must be <b>yes</b> or <b>no</b> (the default).</p>
<p>X11 forwarding should be enabled with caution. Users with the ability to bypass file permissions on the remote host (for the user's X11 authorization database) can access the local X11 display through the forwarded connection. An attacker may then be able to perform activities such as keystroke monitoring if the <b>ForwardX11Trusted</b> option is also enabled. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>ForwardX11Timeout</h3>
<p>Specify a timeout for untrusted X11 forwarding using the format described in the <i>TIME FORMATS</i> section of sshd_config5. X11 connections received by <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) after this time will be refused. Setting <b>ForwardX11Timeout</b> to zero will disable the timeout and permit X11 forwarding for the life of the connection. The default is to disable untrusted X11 forwarding after twenty minutes has elapsed. <i> Optional. Type integer. </i></p> <h3>ForwardX11Trusted</h3>
<p>If this option is set to <b>yes</b> (the Debian-specific default), remote X11 clients will have full access to the original X11 display.</p>
<p>If this option is set to <b>no</b> (the upstream default), remote X11 clients will be considered untrusted and prevented from stealing or tampering with data belonging to trusted X11 clients. Furthermore, the <b><a href="/docs/linux/man/1-xauth/">xauth</a></b>(1) token used for the session will be set to expire after 20 minutes. Remote clients will be refused access after this time.</p>
<p>See the X11 SECURITY extension specification for full details on the restrictions imposed on untrusted clients. <i> Optional. Type boolean. </i></p> <h3>GatewayPorts</h3>
<p>Specifies whether remote hosts are allowed to connect to local forwarded ports. By default, <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) binds local port forwardings to the loopback address. This prevents other remote hosts from connecting to forwarded ports. <b>GatewayPorts</b> can be used to specify that ssh should bind local port forwardings to the wildcard address, thus allowing remote hosts to connect to forwarded ports. The argument must be <b>yes</b> or <b>no</b> (the default). <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>GlobalKnownHostsFile</h3>
<p>Specifies one or more files to use for the global host key database, separated by whitespace. The default is /etc/ssh/ssh_known_hosts /etc/ssh/ssh_known_hosts2. <i> Optional. Type uniline. </i></p>
<dl> 
<dt>default value :</dt> 
<dd>/etc/ssh/ssh_known_hosts /etc/ssh/ssh_known_hosts2</dd>
</dl> <h3>GSSAPIAuthentication</h3>
<p>Specifies whether user authentication based on GSSAPI is allowed. The default is <b>no</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>GSSAPIClientIdentity</h3>
<p>If set, specifies the GSSAPI client identity that ssh should use when connecting to the server. The default is unset, which means that the default identity will be used. <i> Optional. Type uniline. </i></p> <h3>GSSAPIDelegateCredentials</h3>
<p>Forward (delegate) credentials to the server. The default is <b>no</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>GSSAPIKeyExchange</h3>
<p>Specifies whether key exchange based on GSSAPI may be used. When using GSSAPI key exchange the server need not have a host key. The default is ''no'' <i> Optional. Type uniline. </i></p> <h3>GSSAPIRenewalForcesRekey</h3>
<p>If set to ''yes'' then renewal of the client's GSSAPI credentials will force the rekeying of the ssh connection. With a compatible server, this will delegate the renewed credentials to a session on the server.</p>
<p>Checks are made to ensure that credentials are only propagated when the new credentials match the old ones on the originating client and where the receiving server still has the old set in its cache.</p>
<p>The default is ''no''</p>
<p>For this to work <b>GSSAPIKeyExchange</b> needs to be enabled in the server and also used by the client. <i> Optional. Type uniline. </i></p> <h3>GSSAPIServerIdentity</h3>
<p>If set, specifies the GSSAPI server identity that ssh should expect when connecting to the server. The default is unset, which means that the expected GSSAPI server identity will be determined from the target hostname. <i> Optional. Type uniline. </i></p> <h3>GSSAPITrustDns</h3>
<p>Set to ''yes'' to indicate that the DNS is trusted to securely canonicalize the name of the host being connected to. If ''no'' the hostname entered on the command line will be passed untouched to the GSSAPI library. The default is ''no'' <i> Optional. Type uniline. </i></p> <h3>GSSAPIKexAlgorithms</h3>
<p>The list of key exchange algorithms that are offered for GSSAPI key exchange. Possible values are gss-gex-sha1-, gss-group1-sha1-, gss-group14-sha1-, gss-group14-sha256-, gss-group16-sha512-, gss-nistp256-sha256-, gss-curve25519-sha256-</p>
<p>The default is ''gss-group14-sha256-, gss-group16-sha512-, gss-nistp256-sha256-, gss-curve25519-sha256-, gss-gex-sha1-, gss-group14-sha1-'' This option only applies to connections using GSSAPI. <i> Optional. Type uniline. </i></p> <h3>HashKnownHosts</h3>
<p>Indicates that <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) should hash host names and addresses when they are added to ~/.ssh/known_hosts These hashed names may be used normally by <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) and <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8), but they do not visually reveal identifying information if the file's contents are disclosed. The default is <b>no</b> Note that existing names and addresses in known hosts files will not be converted automatically, but may be manually hashed using ssh-keygen1. Use of this option may break facilities such as tab-completion that rely on being able to read unhashed host names from ~/.ssh/known_hosts. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>HostbasedAcceptedAlgorithms</h3>
<p>Specifies the signature algorithms that will be used for hostbased authentication as a comma-separated list of patterns. Alternately if the specified list begins with a '+' character, then the specified signature algorithms will be appended to the default set instead of replacing them. If the specified list begins with a '-' character, then the specified signature algorithms (including wildcards) will be removed from the default set instead of replacing them. If the specified list begins with a '^' character, then the specified signature algorithms will be placed at the head of the default set. The default for this option is: ssh-ed25519-cert-v01@openssh.com, ecdsa-sha2-nistp256-cert-v01@openssh.com, ecdsa-sha2-nistp384-cert-v01@openssh.com, ecdsa-sha2-nistp521-cert-v01@openssh.com, sk-ssh-ed25519-cert-v01@openssh.com, sk-ecdsa-sha2-nistp256-cert-v01@openssh.com, rsa-sha2-512-cert-v01@openssh.com, rsa-sha2-256-cert-v01@openssh.com, ssh-ed25519, ecdsa-sha2-nistp256, ecdsa-sha2-nistp384, ecdsa-sha2-nistp521, sk-ssh-ed25519@openssh.com, sk-ecdsa-sha2-nistp256@openssh.com, rsa-sha2-512, rsa-sha2-256</p>
<p>The -<b>Q</b> option of <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) may be used to list supported signature algorithms. This was formerly named HostbasedKeyTypes. <i> Optional. Type uniline. </i></p>
<p>Note: HostbasedAcceptedAlgorithms is migrated with '$old' and with:</p>
<dl> 
<dt>•</dt> 
<dd>$old =&gt; &quot;- HostbasedKeyTypes&quot;</dd>
</dl> <h3>HostbasedAuthentication</h3>
<p>Specifies whether to try rhosts based authentication with public key authentication. The argument must be <b>yes</b> or <b>no</b> (the default). <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>HostKeyAlgorithms</h3>
<p>Specifies the host key signature algorithms that the client wants to use in order of preference. Alternately if the specified list begins with a '+' character, then the specified signature algorithms will be appended to the default set instead of replacing them. If the specified list begins with a '-' character, then the specified signature algorithms (including wildcards) will be removed from the default set instead of replacing them. If the specified list begins with a '^' character, then the specified signature algorithms will be placed at the head of the default set. The default for this option is: ssh-ed25519-cert-v01@openssh.com, ecdsa-sha2-nistp256-cert-v01@openssh.com, ecdsa-sha2-nistp384-cert-v01@openssh.com, ecdsa-sha2-nistp521-cert-v01@openssh.com, sk-ssh-ed25519-cert-v01@openssh.com, sk-ecdsa-sha2-nistp256-cert-v01@openssh.com, rsa-sha2-512-cert-v01@openssh.com, rsa-sha2-256-cert-v01@openssh.com, ssh-ed25519, ecdsa-sha2-nistp256, ecdsa-sha2-nistp384, ecdsa-sha2-nistp521, sk-ecdsa-sha2-nistp256@openssh.com, sk-ssh-ed25519@openssh.com, rsa-sha2-512, rsa-sha2-256</p>
<p>If hostkeys are known for the destination host then this default is modified to prefer their algorithms.</p>
<p>The list of available signature algorithms may also be obtained using Qq ssh -Q HostKeyAlgorithms . <i> Optional. Type uniline. </i></p> <h3>HostKeyAlias</h3>
<p>Specifies an alias that should be used instead of the real host name when looking up or saving the host key in the host key database files and when validating host certificates. This option is useful for tunneling SSH connections or for multiple servers running on a single host. <i> Optional. Type uniline. </i></p> <h3>Hostname</h3>
<p>Specifies the real host name to log into. This can be used to specify nicknames or abbreviations for hosts. Arguments to <b>Hostname</b> accept the tokens described in the <i>TOKENS</i> section. Numeric IP addresses are also permitted (both on the command line and in <b>Hostname</b> specifications). The default is the name given on the command line. <i> Optional. Type uniline. </i></p> <h3>IdentitiesOnly</h3>
<p>Specifies that <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) should only use the configured authentication identity and certificate files (either the default files, or those explicitly configured in the <b>ssh_config</b> files or passed on the <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) command-line), even if ssh-agent1 or a <b>PKCS11Provider</b> or <b>SecurityKeyProvider</b> offers more identities. The argument to this keyword must be <b>yes</b> or <b>no</b> (the default). This option is intended for situations where ssh-agent offers many different identities. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>IdentityAgent</h3>
<p>Specifies the UNIX socket used to communicate with the authentication agent.</p>
<p>This option overrides the <b>SSH_AUTH_SOCK</b> environment variable and can be used to select a specific agent. Setting the socket name to <b>none</b> disables the use of an authentication agent. If the string Qq SSH_AUTH_SOCK is specified, the location of the socket will be read from the <b>SSH_AUTH_SOCK</b> environment variable. Otherwise if the specified value begins with a '$' character, then it will be treated as an environment variable containing the location of the socket.</p>
<p>Arguments to <b>IdentityAgent</b> may use the tilde syntax to refer to a user's home directory, the tokens described in the <i>TOKENS</i> section and environment variables as described in the <i>ENVIRONMENT VARIABLES</i> section. <i> Optional. Type uniline. </i></p> <h3>IdentityFile</h3>
<p>Specifies a file from which the user's ECDSA, authenticator-hosted ECDSA, Ed25519, authenticator-hosted Ed25519 or RSA authentication identity is read. You can also specify a public key file to use the corresponding private key that is loaded in ssh-agent1 when the private key file is not present locally. The default is ~/.ssh/id_rsa ~/.ssh/id_ecdsa ~/.ssh/id_ecdsa_sk ~/.ssh/id_ed25519 and ~/.ssh/id_ed25519_sk Additionally, any identities represented by the authentication agent will be used for authentication unless <b>IdentitiesOnly</b> is set. If no certificates have been explicitly specified by <b>CertificateFile</b> <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) will try to load certificate information from the filename obtained by appending -cert.pub to the path of a specified <b>IdentityFile</b></p>
<p>Arguments to <b>IdentityFile</b> may use the tilde syntax to refer to a user's home directory or the tokens described in the <i>TOKENS</i> section. Alternately an argument of <b>none</b> may be used to indicate no identity files should be loaded.</p>
<p>It is possible to have multiple identity files specified in configuration files; all these identities will be tried in sequence. Multiple <b>IdentityFile</b> directives will add to the list of identities tried (this behaviour differs from that of other configuration directives).</p>
<p><b>IdentityFile</b> may be used in conjunction with <b>IdentitiesOnly</b> to select which identities in an agent are offered during authentication. <b>IdentityFile</b> may also be used in conjunction with <b>CertificateFile</b> in order to provide any certificate also needed for authentication with the identity. <i> Optional. Type list of uniline. </i></p> <h3>IgnoreUnknown</h3>
<p>Specifies a pattern-list of unknown options to be ignored if they are encountered in configuration parsing. This may be used to suppress errors if <b>ssh_config</b> contains options that are unrecognised by <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1). It is recommended that <b>IgnoreUnknown</b> be listed early in the configuration file as it will not be applied to unknown options that appear before it. <i> Optional. Type uniline. </i></p> <h3>Include</h3>
<p>Include the specified configuration file(s). Multiple pathnames may be specified and each pathname may contain <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) wildcards, tokens as described in the <i>TOKENS</i> section, environment variables as described in the <i>ENVIRONMENT VARIABLES</i> section and, for user configurations, shell-like '~' references to user home directories. Wildcards will be expanded and processed in lexical order. Files without absolute paths are assumed to be in ~/.ssh if included in a user configuration file or /etc/ssh if included from the system configuration file. <b>Include</b> directive may appear inside a <b>Match</b> or <b>Host</b> block to perform conditional inclusion. <i> Optional. Type list of uniline. </i></p> <h3>IPQoS</h3>
<p>Specifies the <i>Differentiated Services Field Codepoint (DSCP) </i> value for connections. Accepted values are <b>af11</b> <b>af12</b> <b>af13</b> <b>af21</b> <b>af22</b> <b>af23</b> <b>af31</b> <b>af32</b> <b>af33</b> <b>af41</b> <b>af42</b> <b>af43</b> <b>cs0</b> <b>cs1</b> <b>cs2</b> <b>cs3</b> <b>cs4</b> <b>cs5</b> <b>cs6</b> <b>cs7</b> <b>ef</b> <b>le</b> a numeric value, or <b>none</b> to use the operating system default. This option may take one or two arguments, separated by whitespace. If one argument is specified, it is used as the packet class unconditionally. If two values are specified, the first is automatically selected for interactive sessions and the second for non-interactive sessions. The default is <b>ef</b> (Expedited Forwarding) for interactive sessions and <b>none</b> (the operating system default) for non-interactive sessions. <i> Optional. Type uniline. </i></p> <h3>KbdInteractiveAuthentication</h3>
<p>Specifies whether to use keyboard-interactive authentication. The argument to this keyword must be <b>yes</b> (the default) or <b>no</b> <b>ChallengeResponseAuthentication</b> is a deprecated alias for this. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>yes</dd>
</dl> <h3>KbdInteractiveDevices</h3>
<p>Specifies the list of methods to use in keyboard-interactive authentication. Multiple method names must be comma-separated. The default is to use the server specified list. The methods available vary depending on what the server supports. For an OpenSSH server, it may be zero or more of: <b>bsdauth</b> and <b>pam</b> <i> Optional. Type list of uniline. </i></p> <h3>KexAlgorithms</h3>
<p>Specifies the permitted KEX (Key Exchange) algorithms that will be used and their preference order. The selected algorithm will be the first algorithm in this list that the server also supports. Multiple algorithms must be comma-separated.</p>
<p>If the specified list begins with a '+' character, then the specified algorithms will be appended to the default set instead of replacing them. If the specified list begins with a '-' character, then the specified algorithms (including wildcards) will be removed from the default set instead of replacing them. If the specified list begins with a '^' character, then the specified algorithms will be placed at the head of the default set.</p>
<p>The default is: mlkem768x25519-sha256, sntrup761x25519-sha512, sntrup761x25519-sha512@openssh.com, curve25519-sha256, curve25519-sha256@libssh.org, ecdh-sha2-nistp256, ecdh-sha2-nistp384, ecdh-sha2-nistp521, diffie-hellman-group-exchange-sha256, diffie-hellman-group16-sha512, diffie-hellman-group18-sha512, diffie-hellman-group14-sha256</p>
<p>The list of supported key exchange algorithms may also be obtained using Qq ssh -Q kex . <i> Optional. Type uniline. </i></p> <h3>KnownHostsCommand</h3>
<p>Specifies a command to use to obtain a list of host keys, in addition to those listed in <b>UserKnownHostsFile</b> and <b>GlobalKnownHostsFile</b> This command is executed after the files have been read. It may write host key lines to standard output in identical format to the usual files (described in the <i>VERIFYING HOST KEYS</i> section in <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1)). Arguments to <b>KnownHostsCommand</b> accept the tokens described in the <i>TOKENS</i> section. The command may be invoked multiple times per connection: once when preparing the preference list of host key algorithms to use, again to obtain the host key for the requested host name and, if <b>CheckHostIP</b> is enabled, one more time to obtain the host key matching the server's address. If the command exits abnormally or returns a non-zero exit status then the connection is terminated. <i> Optional. Type uniline. </i></p> <h3>LocalCommand</h3>
<p>Specifies a command to execute on the local machine after successfully connecting to the server. The command string extends to the end of the line, and is executed with the user's shell. Arguments to <b>LocalCommand</b> accept the tokens described in the <i>TOKENS</i> section.</p>
<p>The command is run synchronously and does not have access to the session of the <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) that spawned it. It should not be used for interactive commands.</p>
<p>This directive is ignored unless <b>PermitLocalCommand</b> has been enabled. <i> Optional. Type uniline. </i></p> <h3>LocalForward</h3>
<p>Specifies that a TCP port or Unix-domain socket on the local machine be forwarded over the secure channel to the specified host and port (or Unix-domain socket) from the remote machine. For a TCP port, the first argument must be [<i>bind_address : port</i> ] or a Unix domain socket path. The second argument is the destination and may be <i>host : </i> <i>hostport</i> or a Unix domain socket path if the remote host supports it.</p>
<p>IPv6 addresses can be specified by enclosing addresses in square brackets.</p>
<p>If either argument contains a '/' in it, that argument will be interpreted as a Unix-domain socket (on the corresponding host) rather than a TCP port.</p>
<p>Multiple forwardings may be specified, and additional forwardings can be given on the command line. Only the superuser can forward privileged ports. By default, the local port is bound in accordance with the <b>GatewayPorts</b> setting. However, an explicit <i>bind_address</i> may be used to bind the connection to a specific address. The <i>bind_address</i> of <b>localhost</b> indicates that the listening port be bound for local use only, while an empty address or '*' indicates that the port should be available from all interfaces. Unix domain socket paths may use the tokens described in the <i>TOKENS</i> section and environment variables as described in the <i>ENVIRONMENT VARIABLES</i> section. <i> Optional. Type list of node of class Ssh::PortForward . </i></p> <h3>LogLevel</h3>
<p>Gives the verbosity level that is used when logging messages from <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1). The possible values are: QUIET, FATAL, ERROR, INFO, VERBOSE, DEBUG, DEBUG1, DEBUG2, and DEBUG3. The default is INFO. DEBUG and DEBUG1 are equivalent. DEBUG2 and DEBUG3 each specify higher levels of verbose output. <i> Optional. Type enum. choice: 'DEBUG', 'DEBUG1', 'DEBUG2', 'DEBUG3', 'ERROR', 'FATAL', 'INFO', 'QUIET', 'VERBOSE'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>INFO</dd>
</dl> <h3>LogVerbose</h3>
<p>Specify one or more overrides to LogLevel. An override consists of one or more pattern lists that matches the source file, function and line number to force detailed logging for. For example, an override pattern of: kex.c:*:1000,*:<b>kex_exchange_identification()</b>:*, packet.c:*</p>
<p>would enable detailed logging for line 1000 of kex.c everything in the Fn kex_exchange_identification function, and all code in the packet.c file. This option is intended for debugging and no overrides are enabled by default. <i> Optional. Type uniline. </i></p> <h3>MACs</h3>
<p>Specifies the MAC (message authentication code) algorithms</p>
<p>in order of preference. The MAC algorithm is used for data integrity protection. Multiple algorithms must be comma-separated. If the specified list begins with a '+' character, then the specified algorithms will be appended to the default set instead of replacing them. If the specified list begins with a '-' character, then the specified algorithms (including wildcards) will be removed from the default set instead of replacing them. If the specified list begins with a '^' character, then the specified algorithms will be placed at the head of the default set.</p>
<p>The algorithms that contain Qq -etm calculate the MAC after encryption (encrypt-then-mac). These are considered safer and their use recommended.</p>
<p>The default is: umac-64-etm@openssh.com, umac-128-etm@openssh.com, hmac-sha2-256-etm@openssh.com, hmac-sha2-512-etm@openssh.com, hmac-sha1-etm@openssh.com, umac-64@openssh.com, umac-128@openssh.com, hmac-sha2-256, hmac-sha2-512, hmac-sha1</p>
<p>The list of available MAC algorithms may also be obtained using Qq ssh -Q mac . <i> Optional. Type uniline. </i></p> <h3>NoHostAuthenticationForLocalhost</h3>
<p>Disable host authentication for localhost (loopback addresses). The argument to this keyword must be <b>yes</b> or <b>no</b> (the default). <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>NumberOfPasswordPrompts</h3>
<p>Specifies the number of password prompts before giving up. The argument to this keyword must be an integer. The default is 3. <i> Optional. Type integer. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>3</dd>
</dl> <h3>ObscureKeystrokeTiming</h3>
<p>Specifies whether <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) should try to obscure inter-keystroke timings from passive observers of network traffic. If enabled, then for interactive sessions, <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) will send keystrokes at fixed intervals of a few tens of milliseconds and will send fake keystroke packets for some time after typing ceases. The argument to this keyword must be <b>yes</b> <b>no</b> or an interval specifier of the form <b>interval:milliseconds</b> (e.g. <b>interval:80</b> for 80 milliseconds). The default is to obscure keystrokes using a 20ms packet interval. Note that smaller intervals will result in higher fake keystroke packet rates. <i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>interval:20</dd>
</dl> <h3>PasswordAuthentication</h3>
<p>Specifies whether to use password authentication. The argument to this keyword must be <b>yes</b> (the default) or <b>no</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>yes</dd>
</dl> <h3>PermitLocalCommand</h3>
<p>Allow local command execution via the <b>LocalCommand</b> option or using the <b>!</b> <i>command</i> escape sequence in <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1). The argument must be <b>yes</b> or <b>no</b> (the default). <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>PermitRemoteOpen</h3>
<p>Specifies the destinations to which remote TCP port forwarding is permitted when <b>RemoteForward</b> is used as a SOCKS proxy. The forwarding specification must be one of the following forms:</p>
<p><b>PermitRemoteOpen</b> <i>host : port</i> <b>PermitRemoteOpen</b> <i>IPv4_addr : port</i> <b>PermitRemoteOpen</b> <i>[ IPv6_addr ] : port</i></p>
<p>Multiple forwards may be specified by separating them with whitespace. An argument of <b>any</b> can be used to remove all restrictions and permit any forwarding requests. An argument of <b>none</b> can be used to prohibit all forwarding requests. The wildcard '*' can be used for host or port to allow all hosts or ports respectively. Otherwise, no pattern matching or address lookups are performed on supplied names. <i> Optional. Type list of uniline. </i></p> <h3>PKCS11Provider</h3>
<p>Specifies which PKCS#11 provider to use or <b>none</b> to indicate that no provider should be used (the default). The argument to this keyword is a path to the PKCS#11 shared library <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) should use to communicate with a PKCS#11 token providing keys for user authentication. <i> Optional. Type uniline. </i></p> <h3>Port</h3>
<p>Specifies the port number to connect on the remote host. The default is 22. <i> Optional. Type uniline. </i></p> <h3>PreferredAuthentications</h3>
<p>Specifies the order in which the client should try authentication methods. This allows a client to prefer one method (e.g. <b>keyboard-interactive</b> over another method (e.g. <b>password )</b> The default is: gssapi-with-mic, hostbased, publickey, keyboard-interactive, password. <i> Optional. Type list of uniline. </i></p> <h3>ProxyCommand</h3>
<p>Specifies the command to use to connect to the server. The command string extends to the end of the line, and is executed using the user's shell 'exec' directive to avoid a lingering shell process.</p>
<p>Arguments to <b>ProxyCommand</b> accept the tokens described in the <i>TOKENS</i> section. The command can be basically anything, and should read from its standard input and write to its standard output. It should eventually connect an <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) server running on some machine, or execute <b>sshd -i</b> somewhere. Host key management will be done using the <b>Hostname</b> of the host being connected (defaulting to the name typed by the user). Setting the command to <b>none</b> disables this option entirely. Note that <b>CheckHostIP</b> is not available for connects with a proxy command.</p>
<p>This directive is useful in conjunction with <b><a href="/docs/linux/man/1-nc/">nc</a></b>(1) and its proxy support. For example, the following directive would connect via an HTTP proxy at 192.0.2.0: ProxyCommand /usr/bin/nc -X connect -x 192.0.2.0:8080 %h %p. <i> Optional. Type uniline. </i></p> <h3>ProxyJump</h3>
<p>Specifies one or more jump proxies as either [<i>user </i> <b>@</b> ] <i>host</i> [: <i>port</i> ] or an ssh URI. Multiple proxies may be separated by comma characters and will be visited sequentially. Setting this option will cause <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) to connect to the target host by first making an <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) connection to the specified <b>ProxyJump</b> host and then establishing a TCP forwarding to the ultimate target from there. Setting the host to <b>none</b> disables this option entirely.</p>
<p>Note that this option will compete with the <b>ProxyCommand</b> option - whichever is specified first will prevent later instances of the other from taking effect.</p>
<p>Note also that the configuration for the destination host (either supplied via the command-line or the configuration file) is not generally applied to jump hosts. ~/.ssh/config should be used if specific configuration is required for jump hosts. <i> Optional. Type list of uniline. </i></p> <h3>ProxyUseFdpass</h3>
<p>Specifies that <b>ProxyCommand</b> will pass a connected file descriptor back to <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) instead of continuing to execute and pass data. The default is <b>no</b> <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>PubkeyAcceptedAlgorithms</h3>
<p>Specifies the signature algorithms that will be used for public key authentication as a comma-separated list of patterns. If the specified list begins with a '+' character, then the algorithms after it will be appended to the default instead of replacing it. If the specified list begins with a '-' character, then the specified algorithms (including wildcards) will be removed from the default set instead of replacing them. If the specified list begins with a '^' character, then the specified algorithms will be placed at the head of the default set. The default for this option is: ssh-ed25519-cert-v01@openssh.com, ecdsa-sha2-nistp256-cert-v01@openssh.com, ecdsa-sha2-nistp384-cert-v01@openssh.com, ecdsa-sha2-nistp521-cert-v01@openssh.com, sk-ssh-ed25519-cert-v01@openssh.com, sk-ecdsa-sha2-nistp256-cert-v01@openssh.com, rsa-sha2-512-cert-v01@openssh.com, rsa-sha2-256-cert-v01@openssh.com, ssh-ed25519, ecdsa-sha2-nistp256, ecdsa-sha2-nistp384, ecdsa-sha2-nistp521, sk-ssh-ed25519@openssh.com, sk-ecdsa-sha2-nistp256@openssh.com, rsa-sha2-512, rsa-sha2-256</p>
<p>The list of available signature algorithms may also be obtained using Qq ssh -Q PubkeyAcceptedAlgorithms . <i> Optional. Type uniline. </i></p>
<p>Note: PubkeyAcceptedAlgorithms is migrated with '$old' and with:</p>
<dl> 
<dt>•</dt> 
<dd>$old =&gt; &quot;- PubkeyAcceptedKeyTypes&quot;</dd>
</dl> <h3>PubkeyAuthentication</h3>
<p>Specifies whether to try public key authentication. The argument to this keyword must be <b>yes</b> (the default), <b>no</b> <b>unbound</b> or <b>host-bound</b> The final two options enable public key authentication while respectively disabling or enabling the OpenSSH host-bound authentication protocol extension required for restricted ssh-agent1 forwarding. <i> Optional. Type enum. choice: 'host-bound', 'no', 'unbound', 'yes'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>yes</dd>
</dl> <h3>RefuseConnection</h3>
<p>Allows a connection to be refused by the configuration file. If this option is specified, then <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) will terminate immediately before attempting to connect to the remote host, display an error message that contains the argument to this keyword and return a non-zero exit status. This option may be useful to express reminders or warnings to the user via <b>ssh_config.</b> <i> Optional. Type uniline. </i></p> <h3>RekeyLimit</h3>
<p>Specifies the maximum amount of data that may be transmitted or received before the session key is renegotiated, optionally followed by a maximum amount of time that may pass before the session key is renegotiated. The first argument is specified in bytes and may have a suffix of 'K' 'M' or 'G' to indicate Kilobytes, Megabytes, or Gigabytes, respectively. The default is between '1G' and '4G' depending on the cipher. The optional second value is specified in seconds and may use any of the units documented in the TIME FORMATS section of sshd_config5. The default value for <b>RekeyLimit</b> is <b>default none</b> which means that rekeying is performed after the cipher's default amount of data has been sent or received and no time based rekeying is done. <i> Optional. Type uniline. </i></p> <h3>RemoteCommand</h3>
<p>Specifies a command to execute on the remote machine after successfully connecting to the server. The command string extends to the end of the line, and is executed with the user's shell. Arguments to <b>RemoteCommand</b> accept the tokens described in the <i>TOKENS</i> section. <i> Optional. Type uniline. </i></p> <h3>RemoteForward</h3>
<p>Specifies that a TCP port or Unix-domain socket on the remote machine be forwarded over the secure channel. The remote port may either be forwarded to a specified host and port or Unix-domain socket from the local machine, or may act as a SOCKS 4/5 proxy that allows a remote client to connect to arbitrary destinations from the local machine. The first argument is the listening specification and may be [<i>bind_address : port</i> ] or, if the remote host supports it, a Unix domain socket path. If forwarding to a specific destination then the second argument must be <i>host : </i> <i>hostport</i> or a Unix domain socket path, otherwise if no destination argument is specified then the remote forwarding will be established as a SOCKS proxy. When acting as a SOCKS proxy, the destination of the connection can be restricted by <b>PermitRemoteOpen</b></p>
<p>IPv6 addresses can be specified by enclosing addresses in square brackets.</p>
<p>If either argument contains a '/' in it, that argument will be interpreted as a Unix-domain socket (on the corresponding host) rather than a TCP port.</p>
<p>Multiple forwardings may be specified, and additional forwardings can be given on the command line. Privileged ports can be forwarded only when logging in as root on the remote machine. Unix domain socket paths may use the tokens described in the <i>TOKENS</i> section and environment variables as described in the <i>ENVIRONMENT VARIABLES</i> section.</p>
<p>If the <i>port</i> argument is 0, the listen port will be dynamically allocated on the server and reported to the client at run time.</p>
<p>If the <i>bind_address</i> is not specified, the default is to only bind to loopback addresses. If the <i>bind_address</i> is '*' or an empty string, then the forwarding is requested to listen on all interfaces. Specifying a remote <i>bind_address</i> will only succeed if the server's <b>GatewayPorts</b> option is enabled (see sshd_config5). <i> Optional. Type list of node of class Ssh::PortForward . </i></p> <h3>RequestTTY</h3>
<p>Specifies whether to request a pseudo-tty for the session. The argument may be one of: <b>no</b> (never request a TTY), <b>yes</b> (always request a TTY when standard input is a TTY), <b>force</b> (always request a TTY) or <b>auto</b> (request a TTY when opening a login session). This option mirrors the -<b>t</b> and -<b>T</b> flags for <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1). <i> Optional. Type enum. choice: 'auto', 'force', 'no', 'yes'. </i></p> <h3>RequiredRSASize</h3>
<p>Specifies the minimum RSA key size (in bits) that <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) will accept. User authentication keys smaller than this limit will be ignored. Servers that present host keys smaller than this limit will cause the connection to be terminated. The default is <b>1024</b> bits. Note that this limit may only be raised from the default. <i> Optional. Type integer. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>1024</dd>
</dl> <h3>RevokedHostKeys</h3>
<p>Specifies revoked host public keys. Keys listed in this file will be refused for host authentication. Note that if this file does not exist or is not readable, then host authentication will be refused for all hosts. Keys may be specified as a text file, listing one public key per line, or as an OpenSSH Key Revocation List (KRL) as generated by ssh-keygen1. For more information on KRLs, see the KEY REVOCATION LISTS section in ssh-keygen1. Arguments to <b>RevokedHostKeys</b> may use the tilde syntax to refer to a user's home directory, the tokens described in the <i>TOKENS</i> section and environment variables as described in the <i>ENVIRONMENT VARIABLES</i> section. <i> Optional. Type uniline. </i></p> <h3>SecurityKeyProvider</h3>
<p>Specifies a path to a library that will be used when loading any FIDO authenticator-hosted keys, overriding the default of using the built-in USB HID support.</p>
<p>If the specified value begins with a '$' character, then it will be treated as an environment variable containing the path to the library. <i> Optional. Type uniline. </i></p> <h3>SendEnv</h3>
<p>Specifies what variables from the local <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7) should be sent to the server. The server must also support it, and the server must be configured to accept these environment variables. Note that the <b>TERM</b> environment variable is always sent whenever a pseudo-terminal is requested as it is required by the protocol. Refer to <b>AcceptEnv</b> in sshd_config5 for how to configure the server. Variables are specified by name, which may contain wildcard characters. Multiple environment variables may be separated by whitespace or spread across multiple <b>SendEnv</b> directives.</p>
<p>See <i>PATTERNS</i> for more information on patterns.</p>
<p>It is possible to clear previously set <b>SendEnv</b> variable names by prefixing patterns with - The default is not to send any environment variables. <i> Optional. Type list of uniline. </i></p> <h3>ServerAliveCountMax</h3>
<p>Sets the number of server alive messages (see below) which may be sent without <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) receiving any messages back from the server. If this threshold is reached while server alive messages are being sent, ssh will disconnect from the server, terminating the session. It is important to note that the use of server alive messages is very different from <b>TCPKeepAlive</b> (below). The server alive messages are sent through the encrypted channel and therefore will not be spoofable. The TCP keepalive option enabled by <b>TCPKeepAlive</b> is spoofable. The server alive mechanism is valuable when the client or server depend on knowing when a connection has become unresponsive.</p>
<p>The default value is 3. If, for example, <b>ServerAliveInterval</b> (see below) is set to 15 and <b>ServerAliveCountMax</b> is left at the default, if the server becomes unresponsive, ssh will disconnect after approximately 45 seconds. <i> Optional. Type integer. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>3</dd>
</dl> <h3>ServerAliveInterval</h3>
<p>Sets a timeout interval in seconds after which if no data has been received from the server, <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) will send a message through the encrypted channel to request a response from the server. The default is 0, indicating that these messages will not be sent to the server, or 300 if the <b>BatchMode</b> option is set (Debian-specific). <b>ProtocolKeepAlives</b> is a Debian-specific compatibility alias for this option. <i> Optional. Type integer. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>0</dd>
</dl> <h3>SessionType</h3>
<p>May be used to either request invocation of a subsystem on the remote system, or to prevent the execution of a remote command at all. The latter is useful for just forwarding ports. The argument to this keyword must be <b>none</b> (same as the -<b>N</b> option), <b>subsystem</b> (same as the -<b>s</b> option) or <b>default</b> (shell or command execution). <i> Optional. Type enum. choice: 'default', 'none', 'subsystem'. </i></p> <h3>SetEnv</h3>
<p>Directly specify one or more environment variables and their contents to be sent to the server in the form ''NAME=VALUE'' Similarly to <b>SendEnv</b> with the exception of the <b>TERM</b> variable, the server must be prepared to accept the environment variable.</p>
<p>The ''VALUE'' may use the tokens described in the <i>TOKENS</i> section and environment variables as described in the <i>ENVIRONMENT VARIABLES</i> section. <i> Optional. Type uniline. </i></p> <h3>StdinNull</h3>
<p>Redirects stdin from /dev/null (actually, prevents reading from stdin). Either this or the equivalent -<b>n</b> option must be used when <b>ssh</b> is run in the background. The argument to this keyword must be <b>yes</b> (same as the -<b>n</b> option) or <b>no</b> (the default). <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>StreamLocalBindMask</h3>
<p>Sets the octal file creation mode mask (umask) used when creating a Unix-domain socket file for local or remote port forwarding. This option is only used for port forwarding to a Unix-domain socket file.</p>
<p>The default value is 0177, which creates a Unix-domain socket file that is readable and writable only by the owner. Note that not all operating systems honor the file mode on Unix-domain socket files. <i> Optional. Type uniline. </i></p> <h3>StreamLocalBindUnlink</h3>
<p>Specifies whether to remove an existing Unix-domain socket file for local or remote port forwarding before creating a new one. If the socket file already exists and <b>StreamLocalBindUnlink</b> is not enabled, <b>ssh</b> will be unable to forward the port to the Unix-domain socket file. This option is only used for port forwarding to a Unix-domain socket file.</p>
<p>The argument must be <b>yes</b> or <b>no</b> (the default). <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>StrictHostKeyChecking</h3>
<p>If this flag is set to <b>yes</b> <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) will never automatically add host keys to the ~/.ssh/known_hosts file, and refuses to connect to hosts whose host key has changed. This provides maximum protection against man-in-the-middle (MITM) attacks, though it can be annoying when the /etc/ssh/ssh_known_hosts file is poorly maintained or when connections to new hosts are frequently made. This option forces the user to manually add all new hosts.</p>
<p>If this flag is set to <b>accept-new</b> then ssh will automatically add new host keys to the user's known_hosts file, but will not permit connections to hosts with changed host keys. If this flag is set to <b>no</b> or <b>off</b> ssh will automatically add new host keys to the user known hosts files and allow connections to hosts with changed hostkeys to proceed, subject to some restrictions. If this flag is set to <b>ask</b> (the default), new host keys will be added to the user known host files only after the user has confirmed that is what they really want to do, and ssh will refuse to connect to hosts whose host key has changed. The host keys of known hosts will be verified automatically in all cases. <i> Optional. Type enum. choice: 'yes', 'accept-new', 'no', 'off', 'ask'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>ask</dd>
</dl> <h3>SyslogFacility</h3>
<p>Gives the facility code that is used when logging messages from <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1). The possible values are: DAEMON, USER, AUTH, LOCAL0, LOCAL1, LOCAL2, LOCAL3, LOCAL4, LOCAL5, LOCAL6, LOCAL7. The default is USER. <i> Optional. Type enum. choice: 'AUTH', 'DAEMON', 'LOCAL0', 'LOCAL1', 'LOCAL2', 'LOCAL3', 'LOCAL4', 'LOCAL5', 'LOCAL6', 'LOCAL7', 'USER'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>USER</dd>
</dl> <h3>TCPKeepAlive</h3>
<p>Specifies whether the system should send TCP keepalive messages to the other side. If they are sent, death of the connection or crash of one of the machines will be properly noticed. This option only uses TCP keepalives (as opposed to using ssh level keepalives), so takes a long time to notice when the connection dies. As such, you probably want the <b>ServerAliveInterval</b> option as well. However, this means that connections will die if the route is down temporarily, and some people find it annoying.</p>
<p>The default is <b>yes</b> (to send TCP keepalive messages), and the client will notice if the network goes down or the remote host dies. This is important in scripts, and many users want it too.</p>
<p>To disable TCP keepalive messages, the value should be set to <b>no</b> See also <b>ServerAliveInterval</b> for protocol-level keepalives. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>yes</dd>
</dl> <h3>Tag</h3>
<p>Specify a configuration tag name that may be later used by a <b>Match</b> directive to select a block of configuration. <i> Optional. Type uniline. </i></p> <h3>Tunnel</h3>
<p>Request <b><a href="/docs/linux/man/4-tun/">tun</a></b>(4) device forwarding between the client and the server. The argument must be <b>yes</b> <b>point-to-point</b> (layer 3), <b>ethernet</b> (layer 2), or <b>no</b> (the default). Specifying <b>yes</b> requests the default tunnel mode, which is <b>point-to-point</b> <i> Optional. Type enum. choice: 'ethernet', 'no', 'point-to-point', 'yes'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>TunnelDevice</h3>
<p>Specifies the <b><a href="/docs/linux/man/4-tun/">tun</a></b>(4) devices to open on the client (<i>local_tun</i> ) and the server (<i>remote_tun</i> )</p>
<p>The argument must be <i>local_tun </i> [: <i>remote_tun</i> ] The devices may be specified by numerical ID or the keyword <b>any</b> which uses the next available tunnel device. If <i>remote_tun</i> is not specified, it defaults to <b>any</b> The default is <b>any:any</b> <i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>any:any</dd>
</dl> <h3>UpdateHostKeys</h3>
<p>Specifies whether <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) should accept notifications of additional hostkeys from the server sent after authentication has completed and add them to <b>UserKnownHostsFile</b> The argument must be <b>yes</b> <b>no</b> or <b>ask</b> This option allows learning alternate hostkeys for a server and supports graceful key rotation by allowing a server to send replacement public keys before old ones are removed.</p>
<p>Additional hostkeys are only accepted if the key used to authenticate the host was already trusted or explicitly accepted by the user, the host was authenticated via <b>UserKnownHostsFile</b> (i.e. not <b>GlobalKnownHostsFile</b> and the host was authenticated using a plain key and not a certificate.</p>
<p><b>UpdateHostKeys</b> is enabled by default if the user has not overridden the default <b>UserKnownHostsFile</b> setting and has not enabled <b>VerifyHostKeyDNS</b> otherwise <b>UpdateHostKeys</b> will be set to <b>no</b></p>
<p>If <b>UpdateHostKeys</b> is set to <b>ask</b> then the user is asked to confirm the modifications to the known_hosts file. Confirmation is currently incompatible with <b>ControlPersist</b> and will be disabled if it is enabled.</p>
<p>Presently, only <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) from OpenSSH 6.8 and greater support the Qq hostkeys@openssh.com protocol extension used to inform the client of all the server's hostkeys. <i> Optional. Type enum. choice: 'ask', 'no', 'yes'. </i></p> <h3>User</h3>
<p>Specifies the user to log in as. This can be useful when a different user name is used on different machines. This saves the trouble of having to remember to give the user name on the command line. Arguments to <b>User</b> may use the tokens described in the <i>TOKENS</i> section (with the exception of %r and %C) and environment variables as described in the <i>ENVIRONMENT VARIABLES</i> section. <i> Optional. Type uniline. </i></p> <h3>UserKnownHostsFile</h3>
<p>Specifies one or more files to use for the user host key database, separated by whitespace. Each filename may use tilde notation to refer to the user's home directory, the tokens described in the <i>TOKENS</i> section and environment variables as described in the <i>ENVIRONMENT VARIABLES</i> section. A value of <b>none</b> causes <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) to ignore any user-specific known hosts files. The default is ~/.ssh/known_hosts ~/.ssh/known_hosts2. <i> Optional. Type list of uniline. </i></p> <h3>VerifyHostKeyDNS</h3>
<p>Specifies whether to verify the remote key using DNS and SSHFP resource records. If this option is set to <b>yes</b> the client will implicitly trust keys that match a secure fingerprint from DNS. Insecure fingerprints will be handled as if this option was set to <b>ask</b> If this option is set to <b>ask</b> information on fingerprint match will be displayed, but the user will still need to confirm new host keys according to the <b>StrictHostKeyChecking</b> option. The default is <b>no</b></p>
<p>See also <i>VERIFYING HOST KEYS</i> in <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1). <i> Optional. Type enum. choice: 'ask', 'no', 'yes'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>VersionAddendum</h3>
<p>Optionally specifies additional text to append to the SSH protocol banner sent by the client upon connection. The default is <b>none</b> <i> Optional. Type uniline. </i></p> <h3>VisualHostKey</h3>
<p>If this flag is set to <b>yes</b> an ASCII art representation of the remote host key fingerprint is printed in addition to the fingerprint string at login and for unknown host keys. If this flag is set to <b>no</b> (the default), no fingerprint strings are printed at login and only the fingerprint string will be printed for unknown host keys. <i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl> <h3>WarnWeakCrypto</h3>
<p>controls whether the user is warned when the cryptographic algorithms negotiated for the connection are weak or otherwise recommended against. Warnings may be disabled by turning off a specific warning or by disabling all warnings. Warnings about connections that don't use a post-quantum key exchange may be disabled using the <b>no-pq-kex</b> flag. <b>no</b> will disable all warnings. The default, equivalent to <b>yes</b> is to enable all warnings. <i> Optional. Type uniline. </i></p> <h3>XAuthLocation</h3>
<p>Specifies the full pathname of the <b><a href="/docs/linux/man/1-xauth/">xauth</a></b>(1) program. The default is /usr/bin/xauth. <i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>/usr/bin/xauth</dd>
</dl> <h3>FallBackToRsh</h3>
<p>This parameter is now ignored by Ssh. <b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>HostbasedKeyTypes</h3>
<p>This parameter is now ignored by Ssh. <b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>PubkeyAcceptedKeyTypes</h3>
<p>This parameter is now ignored by Ssh. <b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>UseRsh</h3>
<p>This parameter is now ignored by Ssh. <b>Deprecated</b> <i> Optional. Type uniline. </i></p> <h3>Match</h3>
<p>Restricts the following declarations (up to the next <b>Host</b> or <b>Match</b> keyword) to be used only when the conditions following the <b>Match</b> keyword are satisfied. Match conditions are specified using one or more criteria or the single token <b>all</b> which always matches. The available criteria keywords are: <b>canonical</b> <b>final</b> <b>exec</b> <b>localnetwork</b> <b>host</b> <b>originalhost</b> <b>tagged</b> <b>command</b> <b>user</b> <b>localuser</b> and <b>version</b> The <b>all</b> criteria must appear alone or immediately after <b>canonical</b> or <b>final</b> Other criteria may be combined arbitrarily. All criteria but <b>all</b> <b>canonical</b> and <b>final</b> require an argument. Criteria may be negated by prepending an exclamation mark ('!' )</p>
<p>The <b>canonical</b> keyword matches only when the configuration file is being re-parsed after hostname canonicalization (see the <b>CanonicalizeHostname</b> option). This may be useful to specify conditions that work with canonical host names only.</p>
<p>The <b>final</b> keyword requests that the configuration be re-parsed (regardless of whether <b>CanonicalizeHostname</b> is enabled), and matches only during this final pass. If <b>CanonicalizeHostname</b> is enabled, then <b>canonical</b> and <b>final</b> match during the same pass.</p>
<p>The <b>exec</b> keyword executes the specified command under the user's shell. If the command returns a zero exit status then the condition is considered true. Commands containing whitespace characters must be quoted. Arguments to <b>exec</b> accept the tokens described in the <i>TOKENS</i> section.</p>
<p>The <b>localnetwork</b> keyword matches the addresses of active local network interfaces against the supplied list of networks in CIDR format. This may be convenient for varying the effective configuration on devices that roam between networks. Note that network address is not a trustworthy criteria in many situations (e.g. when the network is automatically configured using DHCP) and so caution should be applied if using it to control security-sensitive configuration.</p>
<p>The other keywords' criteria must be single entries or comma-separated lists and may use the wildcard and negation operators described in the <i>PATTERNS</i> section.</p>
<p>The criteria for the <b>host</b> keyword are matched against the target hostname, after any substitution by the <b>Hostname</b> or <b>CanonicalizeHostname</b> options. The <b>originalhost</b> keyword matches against the hostname as it was specified on the command-line.</p>
<p>The <b>tagged</b> keyword matches a tag name specified by a prior <b>Tag</b> directive or on the <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) command-line using the -<b>P</b> flag. The <b>command</b> keyword matches the remote command that has been requested, or the subsystem name that is being invoked (e.g. Qq sftp for an SFTP session). The empty string will match the case where a command or tag has not been specified, i.e. 'Match tag ' The <b>version</b> keyword matches against the version string of <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), for example ''OpenSSH_10.0''</p>
<p>The <b>user</b> keyword matches against the target username on the remote host. The <b>localuser</b> keyword matches against the name of the local user running <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) (this keyword may be useful in system-wide <b>ssh_config</b> files).</p>
<p>Finally, the <b>sessiontype</b> keyword matches the requested session type, which may be one of <b>shell</b> for interactive sessions, <b>exec</b> for command execution sessions, <b>subsystem</b> for subsystem invocations such as <b><a href="/docs/linux/man/1-sftp/">sftp</a></b>(1), or <b>none</b> for transport-only sessions, such as when <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) is started with the -<b>N</b> flag. <i> Optional. Type hash of node of class Ssh::HostElement . </i></p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Config::Model::models::Ssh::HostElement</li> <li>Config::Model::models::Ssh::PortForward</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2013 Dominique Dumont</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL2</dt> 

</dl>
