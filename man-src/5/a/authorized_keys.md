---
title: "authorized_keys(5)"
name: "authorized_keys"
section: "5"
letter: "a"
url: "/docs/linux/man/5-authorized_keys/"
description: "sshd – OpenSSH daemon"
---

<p><code>sshd</code> – OpenSSH daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sshd</code></td> <td>[<code>-46DdeGiqTtV</code>] [<code>-C</code> <var>connection_spec</var>] [<code>-c</code> <var>host_certificate_file</var>] [<code>-E</code> <var>log_file</var>] [<code>-f</code> <var>config_file</var>] [<code>-g</code> <var>login_grace_time</var>] [<code>-h</code> <var>host_key_file</var>] [<code>-o</code> <var>option</var>] [<code>-p</code> <var>port</var>] [<code>-u</code> <var>len</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sshd</code> (OpenSSH Daemon) is the daemon program for <a href="/docs/linux/man/1-ssh/">ssh</a>(1). It provides secure encrypted communications between two untrusted hosts over an insecure network.</p>
<p><code>sshd</code> listens for connections from clients. It is normally started at boot from /etc/init.d/ssh. It forks a new daemon for each incoming connection. The forked daemons handle key exchange, encryption, authentication, command execution, and data exchange.</p>
<p><code>sshd</code> can be configured using command-line options or a configuration file (by default <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5)); command-line options override values specified in the configuration file. <code>sshd</code> rereads its configuration file when it receives a hangup signal, <code>SIGHUP</code>, by executing itself with the name and options it was started with, e.g. /usr/sbin/sshd.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-4</code></dt> 
<dd>Forces <code>sshd</code> to use IPv4 addresses only.</dd> 
<dt><code>-6</code></dt> 
<dd>Forces <code>sshd</code> to use IPv6 addresses only.</dd> 
<dt><code>-C</code> <var>connection_spec</var></dt> 
<dd>Specify the connection parameters to use for the <code>-T</code> extended test mode. If provided, any <code>Match</code> directives in the configuration file that would apply are applied before the configuration is written to standard output. The connection parameters are supplied as keyword=value pairs and may be supplied in any order, either with multiple <code>-C</code> options or as a comma-separated list. The keywords are “addr”, “user”, “host”, “laddr”, “lport”, and “rdomain” and correspond to source address, user, resolved source host name, local address, local port number and routing domain respectively. Additionally the “invalid-user” flag (which does not take a value argument) may be specified to simulate a connection from an unrecognised username.</dd> 
<dt><code>-c</code> <var>host_certificate_file</var></dt> 
<dd>Specifies a path to a certificate file to identify <code>sshd</code> during key exchange. The certificate file must match a host key file specified using the <code>-h</code> option or the <code>HostKey</code> configuration directive.</dd> 
<dt><code>-D</code></dt> 
<dd>When this option is specified, <code>sshd</code> will not detach and does not become a daemon. This allows easy monitoring of <code>sshd</code>.</dd> 
<dt><code>-d</code></dt> 
<dd>Debug mode. The server sends verbose debug output to standard error, and does not put itself in the background. The server also will not <a href="/docs/linux/man/2-fork/">fork</a>(2) and will only process one connection. This option is only intended for debugging for the server. Multiple <code>-d</code> options increase the debugging level. Maximum is 3.</dd> 
<dt><code>-E</code> <var>log_file</var></dt> 
<dd>Append debug logs to <var>log_file</var> instead of the system log.</dd> 
<dt><code>-e</code></dt> 
<dd>Write debug logs to standard error instead of the system log.</dd> 
<dt><code>-f</code> <var>config_file</var></dt> 
<dd>Specifies the name of the configuration file. The default is /etc/ssh/sshd_config. <code>sshd</code> refuses to start if there is no configuration file.</dd> 
<dt><code>-G</code></dt> 
<dd>Parse and print configuration file. Check the validity of the configuration file, output the effective configuration to stdout and then exit. Optionally, <code>Match</code> rules may be applied by specifying the connection parameters using one or more <code>-C</code> options.</dd> 
<dt><code>-g</code> <var>login_grace_time</var></dt> 
<dd>Gives the grace time for clients to authenticate themselves (default 120 seconds). If the client fails to authenticate the user within this many seconds, the server disconnects and exits. A value of zero indicates no limit.</dd> 
<dt><code>-h</code> <var>host_key_file</var></dt> 
<dd>Specifies a file from which a host key is read. This option must be given if <code>sshd</code> is not run as root (as the normal host key files are normally not readable by anyone but root). The default is /etc/ssh/ssh_host_ecdsa_key, /etc/ssh/ssh_host_ed25519_key, /etc/ssh/ssh_host_mldsa44_ed25519_key and /etc/ssh/ssh_host_rsa_key. It is possible to have multiple host key files for the different host key algorithms.</dd> 
<dt><code>-i</code></dt> 
<dd>Specifies that <code>sshd</code> is being run from inetd(8).</dd> 
<dt><code>-o</code> <var>option</var></dt> 
<dd>Can be used to give options in the format used in the configuration file. This is useful for specifying options for which there is no separate command-line flag. For full details of the options, and their values, see <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5).</dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>Specifies the port on which the server listens for connections (default 22). Multiple port options are permitted. Ports specified in the configuration file with the <code>Port</code> option are ignored when a command-line port is specified. Ports specified using the <code>ListenAddress</code> option override command-line ports.</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode. Nothing is sent to the system log. Normally the beginning, authentication, and termination of each connection is logged.</dd> 
<dt><code>-T</code></dt> 
<dd>Extended test mode. Check the validity of the configuration file, output the effective configuration to stdout and then exit. Optionally, <code>Match</code> rules may be applied by specifying the connection parameters using one or more <code>-C</code> options. This is similar to the <code>-G</code> flag, but it includes the additional testing performed by the <code>-t</code> flag.</dd> 
<dt><code>-t</code></dt> 
<dd>Test mode. Only check the validity of the configuration file and sanity of the keys. This is useful for updating <code>sshd</code> reliably as configuration options may change.</dd> 
<dt><code>-u</code> <var>len</var></dt> 
<dd>This option is used to specify the size of the field in the <var>utmp</var> structure that holds the remote host name. If the resolved host name is longer than <var>len</var>, the dotted decimal value will be used instead. This allows hosts with very long host names that overflow this field to still be uniquely identified. Specifying <code>-u0</code> indicates that only dotted decimal addresses should be put into the utmp file. <code>-u0</code> may also be used to prevent <code>sshd</code> from making DNS requests unless the authentication mechanism or configuration requires it. Authentication mechanisms that may require DNS include <code>HostbasedAuthentication</code> and using a <code>from=&quot;pattern-list&quot;</code> option in a key file. Configuration options that require DNS include using a USER@HOST pattern in <code>AllowUsers</code> or <code>DenyUsers</code>.</dd> 
<dt><code>-V</code></dt> 
<dd>Display the version number and exit.</dd>
</dl> <h2>AUTHENTICATION</h2>
<p>The OpenSSH SSH daemon supports SSH protocol 2 only. Each host has a host-specific key, used to identify the host. Whenever a client connects, the daemon responds with its public host key. The client compares the host key against its own database to verify that it has not changed. Forward secrecy is provided through a Diffie-Hellman key agreement. This key agreement results in a shared session key. The rest of the session is encrypted using a symmetric cipher. The client selects the encryption algorithm to use from those offered by the server. Additionally, session integrity is provided through a cryptographic message authentication code (MAC).</p>
<p>Finally, the server and the client enter an authentication dialog. The client tries to authenticate itself using host-based authentication, public key authentication, challenge-response authentication, or password authentication.</p>
<p>Regardless of the authentication type, the account is checked to ensure that it is accessible. An account is not accessible if it is locked, listed in <code>DenyUsers</code> or its group is listed in <code>DenyGroups</code> . The definition of a locked account is system dependent. Some platforms have their own account database (eg AIX) and some modify the passwd field ( ‘<code>*LK*</code>’ on Solaris and UnixWare, ‘<code>*</code>’ on HP-UX, containing ‘<code>Nologin</code>’ on Tru64, a leading ‘<code>*LOCKED*</code>’ on FreeBSD and a leading ‘<code>!</code>’ on most Linuxes). If there is a requirement to disable password authentication for the account while allowing still public-key, then the passwd field should be set to something other than these values (eg ‘<code>NP</code>’ or ‘<code>*NP*</code>’ ).</p>
<p>If the client successfully authenticates itself, a dialog for preparing the session is entered. At this time the client may request things like allocating a pseudo-tty, forwarding X11 connections, forwarding TCP connections, or forwarding the authentication agent connection over the secure channel.</p>
<p>After this, the client either requests an interactive shell or execution of a non-interactive command, which <code>sshd</code> will execute via the user's shell using its <code>-c</code> option. The sides then enter session mode. In this mode, either side may send data at any time, and such data is forwarded to/from the shell or command on the server side, and the user terminal in the client side.</p>
<p>When the user program terminates and all forwarded X11 and other connections have been closed, the server sends command exit status to the client, and both sides exit.</p> <h2>LOGIN PROCESS</h2>
<p>When a user successfully logs in, <code>sshd</code> does the following:</p>
<ol> <li>If the login is on a tty, and no command has been specified, prints last login time and /etc/motd (unless prevented in the configuration file or by ~/.hushlogin; see the FILES section).</li> <li>If the login is on a tty, records login time.</li> <li>Checks /etc/nologin; if it exists, prints contents and quits (unless root).</li> <li>Changes to run with normal user privileges.</li> <li>Sets up basic environment.</li> <li>Reads the file ~/.ssh/environment, if it exists, and users are allowed to change their environment. See the <code>PermitUserEnvironment</code> option in <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5).</li> <li>Changes to user's home directory.</li> <li>If ~/.ssh/rc exists and the <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5) <code>PermitUserRC</code> option is set, runs it; else if /etc/ssh/sshrc exists, runs it; otherwise runs <a href="/docs/linux/man/1-xauth/">xauth</a>(1). The “rc” files are given the X11 authentication protocol and cookie in standard input. See SSHRC, below.</li> <li>Runs user's shell or command. All commands are run under the user's login shell as specified in the system password database.</li>
</ol> <h2>SSHRC</h2>
<p>If the file ~/.ssh/rc exists, <a href="/docs/linux/man/1-sh/">sh</a>(1) runs it after reading the environment files but before starting the user's shell or command. It must not produce any output on stdout; stderr must be used instead. If X11 forwarding is in use, it will receive the &quot;proto cookie&quot; pair in its standard input (and <code>DISPLAY</code> in its environment). The script must call <a href="/docs/linux/man/1-xauth/">xauth</a>(1) because <code>sshd</code> will not run xauth automatically to add X11 cookies.</p>
<p>The primary purpose of this file is to run any initialization routines which may be needed before the user's home directory becomes accessible; AFS is a particular example of such an environment.</p>
<p>This file will probably contain some initialization code followed by something similar to:</p> <pre>if read proto cookie &amp;&amp; [ -n &quot;$DISPLAY&quot; ]; then
	if [ `echo $DISPLAY | cut -c1-10` = 'localhost:' ]; then
		# X11UseLocalhost=yes
		echo add unix:`echo $DISPLAY |
		    cut -c11-` $proto $cookie
	else
		# X11UseLocalhost=no
		echo add $DISPLAY $proto $cookie
	fi | xauth -q -
fi</pre> <p>If this file does not exist, /etc/ssh/sshrc is run, and if that does not exist either, xauth is used to add the cookie.</p> <h2>AUTHORIZED_KEYS FILE FORMAT</h2>
<p><code>AuthorizedKeysFile</code> specifies the files containing public keys for public key authentication; if this option is not specified, the default is ~/.ssh/authorized_keys and ~/.ssh/authorized_keys2. Each line of the file contains one key (empty lines and lines starting with a ‘<code>#</code>’ are ignored as comments). Public keys consist of the following space-separated fields: options, keytype, base64-encoded key, comment. The options field is optional. The supported key types are:</p>

<ul> <li>sk-ecdsa-sha2-nistp256@openssh.com</li> <li>ecdsa-sha2-nistp256</li> <li>ecdsa-sha2-nistp384</li> <li>ecdsa-sha2-nistp521</li> <li>sk-ssh-ed25519@openssh.com</li> <li>ssh-ed25519</li> <li>ssh-mldsa44-ed25519@openssh.com</li> <li>ssh-rsa</li>
</ul>
<p>The comment field is not used for anything (but may be convenient for the user to identify the key).</p>
<p>Note that lines in this file can be several hundred bytes long (because of the size of the public key encoding) up to a limit of 8 kilobytes, which permits RSA keys up to 16 kilobits. You don't want to type them in; instead, copy the id_ecdsa.pub, id_ecdsa_sk.pub, id_ed25519.pub, id_ed25519_sk.pub, id_mldsa44_ed25519, or the id_rsa.pub file and edit it.</p>
<p><code>sshd</code> enforces a minimum RSA key modulus size of 1024 bits.</p>
<p>The options (if present) consist of comma-separated option specifications. No spaces are permitted, except within double quotes. The following option specifications are supported (note that option keywords are case-insensitive):</p>
<dl> 
<dt><code>agent-forwarding</code></dt> 
<dd>Enable authentication agent forwarding previously disabled by the <code>restrict</code> option.</dd> 
<dt><code>cert-authority</code></dt> 
<dd>Specifies that the listed key is a certification authority (CA) that is trusted to validate signed certificates for user authentication. <p>Certificates may encode access restrictions similar to these key options. If both certificate restrictions and key options are present, the most restrictive union of the two is applied.</p> </dd> 
<dt><code>command=&quot;command&quot;</code></dt> 
<dd>Specifies that the command is executed whenever this key is used for authentication. The command supplied by the user (if any) is ignored. The command is run on a pty if the client requests a pty; otherwise it is run without a tty. If an 8-bit clean channel is required, one must not request a pty or should specify <code>no-pty</code>. A quote may be included in the command by quoting it with a backslash. <p>This option might be useful to restrict certain public keys to perform just a specific operation. An example might be a key that permits remote backups but nothing else. Note that the client may specify TCP and/or X11 forwarding unless they are explicitly prohibited, e.g. using the <code>restrict</code> key option.</p> <p>The command originally supplied by the client is available in the <code>SSH_ORIGINAL_COMMAND</code> environment variable. Note that this option applies to shell, command or subsystem execution. Also note that this command may be superseded by an <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5) <code>ForceCommand</code> directive.</p> <p>If a command is specified and a forced-command is embedded in a certificate used for authentication, then the certificate will be accepted only if the two commands are identical.</p> </dd> 
<dt><code>environment=&quot;NAME=value&quot;</code></dt> 
<dd>Specifies that the string is to be added to the environment when logging in using this key. Environment variables set this way override other default environment values. Multiple options of this type are permitted. Environment processing is disabled by default and is controlled via the <code>PermitUserEnvironment</code> option.</dd> 
<dt><code>expiry-time=&quot;timespec&quot;</code></dt> 
<dd>Specifies a time after which the key will not be accepted. The time may be specified as a YYYYMMDD[Z] date or a YYYYMMDDHHMM[SS][Z] time. Dates and times will be interpreted in the system time zone unless suffixed by a Z character, in which case they will be interpreted in the UTC time zone.</dd> 
<dt><code>from=&quot;pattern-list&quot;</code></dt> 
<dd>Specifies that in addition to public key authentication, either the canonical name of the remote host or its IP address must be present in the comma-separated list of patterns. See PATTERNS in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for more information on patterns. <p>In addition to the wildcard matching that may be applied to hostnames or addresses, a <code>from</code> stanza may match IP addresses using CIDR address/masklen notation.</p> <p>The purpose of this option is to optionally increase security: public key authentication by itself does not trust the network or name servers or anything (but the key); however, if somebody somehow steals the key, the key permits an intruder to log in from anywhere in the world. This additional option makes using a stolen key more difficult (name servers and/or routers would have to be compromised in addition to just the key).</p> </dd> 
<dt><code>no-agent-forwarding</code></dt> 
<dd>Forbids authentication agent forwarding when this key is used for authentication.</dd> 
<dt><code>no-port-forwarding</code></dt> 
<dd>Forbids TCP forwarding when this key is used for authentication. Any port forward requests by the client will return an error. This might be used, e.g. in connection with the <code>command</code> option.</dd> 
<dt><code>no-pty</code></dt> 
<dd>Prevents tty allocation (a request to allocate a pty will fail).</dd> 
<dt><code>no-user-rc</code></dt> 
<dd>Disables execution of ~/.ssh/rc.</dd> 
<dt><code>no-X11-forwarding</code></dt> 
<dd>Forbids X11 forwarding when this key is used for authentication. Any X11 forward requests by the client will return an error.</dd> 
<dt><code>permitlisten=&quot;[host:]port&quot;</code></dt> 
<dd>Limit remote port forwarding with the <a href="/docs/linux/man/1-ssh/">ssh</a>(1) <code>-R</code> option such that it may only listen on the specified host (optional) and port. IPv6 addresses can be specified by enclosing the address in square brackets. Multiple <code>permitlisten</code> options may be applied separated by commas. Hostnames may include wildcards as described in the PATTERNS section in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5). A port specification of <code>*</code> matches any port. Note that the setting of <code>GatewayPorts</code> may further restrict listen addresses. Note that <a href="/docs/linux/man/1-ssh/">ssh</a>(1) will send a hostname of “localhost” if a listen host was not specified when the forwarding was requested, and that this name is treated differently to the explicit localhost addresses “127.0.0.1” and “::1”.</dd> 
<dt><code>permitopen=&quot;host:port&quot;</code></dt> 
<dd>Limit local port forwarding with the <a href="/docs/linux/man/1-ssh/">ssh</a>(1) <code>-L</code> option such that it may only connect to the specified host and port. IPv6 addresses can be specified by enclosing the address in square brackets. Multiple <code>permitopen</code> options may be applied separated by commas. No pattern matching or name lookup is performed on the specified hostnames, they must be literal host names and/or addresses. A port specification of <code>*</code> matches any port.</dd> 
<dt><code>port-forwarding</code></dt> 
<dd>Enable port forwarding previously disabled by the <code>restrict</code> option.</dd> 
<dt><code>principals=&quot;principals&quot;</code></dt> 
<dd>On a <code>cert-authority</code> line, specifies allowed principals for certificate authentication as a comma-separated list. At least one name from the list must appear in the certificate's list of principals for the certificate to be accepted. This option is ignored for keys that are not marked as trusted certificate signers using the <code>cert-authority</code> option.</dd> 
<dt><code>pty</code></dt> 
<dd>Permits tty allocation previously disabled by the <code>restrict</code> option.</dd> 
<dt><code>no-touch-required</code></dt> 
<dd>Do not require demonstration of user presence for signatures made using this key. This option only makes sense for the FIDO authenticator algorithms <code>ecdsa-sk</code> and <code>ed25519-sk</code>.</dd> 
<dt><code>verify-required</code></dt> 
<dd>Require that signatures made using this key attest that they verified the user, e.g. via a PIN. This option only makes sense for the FIDO authenticator algorithms <code>ecdsa-sk</code> and <code>ed25519-sk</code>.</dd> 
<dt><code>restrict</code></dt> 
<dd>Enable all restrictions, i.e. disable port, agent and X11 forwarding, as well as disabling PTY allocation and execution of ~/.ssh/rc. If any future restriction capabilities are added to authorized_keys files, they will be included in this set.</dd> 
<dt><code>tunnel=&quot;n&quot;</code></dt> 
<dd>Force a tun(4) device on the server. Without this option, the next available device will be used if the client requests a tunnel.</dd> 
<dt><code>user-rc</code></dt> 
<dd>Enables execution of ~/.ssh/rc previously disabled by the <code>restrict</code> option.</dd> 
<dt><code>X11-forwarding</code></dt> 
<dd>Permits X11 forwarding previously disabled by the <code>restrict</code> option.</dd>
</dl>
<p>An example authorized_keys file:</p> <pre># Comments are allowed at start of line. Blank lines are allowed.
# Plain key, no restrictions
ssh-rsa ...
# Forced command, disable PTY and all forwarding
restrict,command=&quot;dump /home&quot; ssh-rsa ...
# Restriction of ssh -L forwarding destinations
permitopen=&quot;192.0.2.1:80&quot;,permitopen=&quot;192.0.2.2:25&quot; ssh-rsa ...
# Restriction of ssh -R forwarding listeners
permitlisten=&quot;localhost:8080&quot;,permitlisten=&quot;[::1]:22000&quot; ssh-rsa ...
# Configuration for tunnel forwarding
tunnel=&quot;0&quot;,command=&quot;sh /etc/netstart tun0&quot; ssh-rsa ...
# Override of restriction to allow PTY allocation
restrict,pty,command=&quot;nethack&quot; ssh-rsa ...
# Allow FIDO key without requiring touch
no-touch-required sk-ecdsa-sha2-nistp256@openssh.com ...
# Require user-verification (e.g. PIN or biometric) for FIDO key
verify-required sk-ecdsa-sha2-nistp256@openssh.com ...
# Trust CA key, allow touch-less FIDO if requested in certificate
cert-authority,no-touch-required,principals=&quot;user_a&quot; ssh-rsa ...</pre> <h2>SSH_KNOWN_HOSTS FILE FORMAT</h2>
<p>The /etc/ssh/ssh_known_hosts and ~/.ssh/known_hosts files contain host public keys for all known hosts. The global file should be prepared by the administrator (optional), and the per-user file is maintained automatically: whenever the user connects to an unknown host, its key is added to the per-user file.</p>
<p>Each line in these files contains the following fields: marker (optional), hostnames, keytype, base64-encoded key, comment. The fields are separated by spaces.</p>
<p>The marker is optional, but if it is present then it must be one of “@cert-authority”, to indicate that the line contains a certification authority (CA) key, or “@revoked”, to indicate that the key contained on the line is revoked and must not ever be accepted. Only one marker should be used on a key line.</p>
<p>Hostnames is a comma-separated list of patterns (‘<code>*</code>’ and ‘<code>?</code>’ act as wildcards); each pattern in turn is matched against the host name. When <code>sshd</code> is authenticating a client, such as when using <code>HostbasedAuthentication</code>, this will be the canonical client host name. When <a href="/docs/linux/man/1-ssh/">ssh</a>(1) is authenticating a server, this will be the host name given by the user, the value of the <a href="/docs/linux/man/1-ssh/">ssh</a>(1) <code>HostkeyAlias</code> if it was specified, or the canonical server hostname if the <a href="/docs/linux/man/1-ssh/">ssh</a>(1) <code>CanonicalizeHostname</code> option was used.</p>
<p>A pattern may also be preceded by ‘<code>!</code>’ to indicate negation: if the host name matches a negated pattern, it is not accepted (by that line) even if it matched another pattern on the line. A hostname or address may optionally be enclosed within ‘<code>[</code>’ and ‘<code>]</code>’ brackets then followed by ‘<code>:</code>’ and a non-standard port number.</p>
<p>Alternately, hostnames may be stored in a hashed form which hides host names and addresses should the file's contents be disclosed. Hashed hostnames start with a ‘<code>|</code>’ character. Only one hashed hostname may appear on a single line and none of the above negation or wildcard operators may be applied.</p>
<p>The keytype and base64-encoded key are taken directly from the host key; they can be obtained, for example, from /etc/ssh/ssh_host_rsa_key.pub. The optional comment field continues to the end of the line, and is not used.</p>
<p>Lines starting with ‘<code>#</code>’ and empty lines are ignored as comments.</p>
<p>When performing host authentication, authentication is accepted if any matching line has the proper key; either one that matches exactly or, if the server has presented a certificate for authentication, the key of the certification authority that signed the certificate. For a key to be trusted as a certification authority, it must use the “@cert-authority” marker described above.</p>
<p>The known hosts file also provides a facility to mark keys as revoked, for example when it is known that the associated private key has been stolen. Revoked keys are specified by including the “@revoked” marker at the beginning of the key line, and are never accepted for authentication or as certification authorities, but instead will produce a warning from <a href="/docs/linux/man/1-ssh/">ssh</a>(1) when they are encountered.</p>
<p>It is permissible (but not recommended) to have several lines or different host keys for the same names. This will inevitably happen when short forms of host names from different domains are put in the file. It is possible that the files contain conflicting information; authentication is accepted if valid information can be found from either file.</p>
<p>Note that the lines in these files are typically hundreds of characters long, and you definitely don't want to type in the host keys by hand. Rather, generate them by a script, <a href="/docs/linux/man/1-ssh-keyscan/">ssh-keyscan</a>(1) or by taking, for example, /etc/ssh/ssh_host_rsa_key.pub and adding the host names at the front. <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) also offers some basic automated editing for ~/.ssh/known_hosts including removing hosts matching a host name and converting all host names to their hashed representations.</p>
<p>An example ssh_known_hosts file:</p> <pre># Comments allowed at start of line
cvs.example.net,192.0.2.10 ssh-rsa AAAA1234.....=
# A hashed hostname
|1|JfKTdBh7rNbXkVAQCRp4OQoPfmI=|USECr3SWf1JUPsms5AqfD5QfxkM= ssh-rsa
AAAA1234.....=
# A revoked key
@revoked * ssh-rsa AAAAB5W...
# A CA key, accepted for any host in *.mydomain.com or *.mydomain.org
@cert-authority *.mydomain.org,*.mydomain.com ssh-rsa AAAAB5W...</pre> <h2>FILES</h2>
<dl> 
<dt>~/.hushlogin</dt> 
<dd>This file is used to suppress printing the last login time and /etc/motd, if <code>PrintLastLog</code> and <code>PrintMotd</code>, respectively, are enabled. It does not suppress printing of the banner specified by <code>Banner</code>.  </dd> 
<dt>~/.rhosts</dt> 
<dd>This file is used for host-based authentication (see <a href="/docs/linux/man/1-ssh/">ssh</a>(1) for more information). On some machines this file may need to be world-readable if the user's home directory is on an NFS partition, because <code>sshd</code> reads it as root. Additionally, this file must be owned by the user, and must not have write permissions for anyone else. The recommended permission for most machines is read/write for the user, and not accessible by others.  </dd> 
<dt>~/.shosts</dt> 
<dd>This file is used in exactly the same way as .rhosts, but allows host-based authentication without permitting login with rlogin/rsh.  </dd> 
<dt>~/.ssh/</dt> 
<dd>This directory is the default location for all user-specific configuration and authentication information. There is no general requirement to keep the entire contents of this directory secret, but the recommended permissions are read/write/execute for the user, and not accessible by others.  </dd> 
<dt>~/.ssh/authorized_keys</dt> 
<dd>Lists the public keys (ECDSA, Ed25519, RSA) that can be used for logging in as this user. The format of this file is described above. The content of the file is not highly sensitive, but the recommended permissions are read/write for the user, and not accessible by others. <p>If this file, the ~/.ssh directory, or the user's home directory are writable by other users, then the file could be modified or replaced by unauthorized users. In this case, <code>sshd</code> will not allow it to be used unless the <code>StrictModes</code> option has been set to “no”.</p>  </dd> 
<dt>~/.ssh/environment</dt> 
<dd>This file is read into the environment at login (if it exists). It can only contain empty lines, comment lines (that start with ‘<code>#</code>’), and assignment lines of the form name=value. The file should be writable only by the user; it need not be readable by anyone else. Environment processing is disabled by default and is controlled via the <code>PermitUserEnvironment</code> option.  </dd> 
<dt>~/.ssh/known_hosts</dt> 
<dd>Contains a list of host keys for all hosts the user has logged into that are not already in the systemwide list of known host keys. The format of this file is described above. This file should be writable only by root/the owner and can, but need not be, world-readable.  </dd> 
<dt>~/.ssh/rc</dt> 
<dd>Contains initialization routines to be run before the user's home directory becomes accessible. This file should be writable only by the user, and need not be readable by anyone else.  </dd> 
<dt>/etc/hosts.allow</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/hosts.deny</dt> 
<dd>Access controls that should be enforced by tcp-wrappers are defined here. Further details are described in <a href="/docs/linux/man/5-hosts_access/">hosts_access</a>(5).  </dd> 
<dt>/etc/hosts.equiv</dt> 
<dd>This file is for host-based authentication (see <a href="/docs/linux/man/1-ssh/">ssh</a>(1)). It should only be writable by root.  </dd> 
<dt>/etc/ssh/moduli</dt> 
<dd>Contains Diffie-Hellman groups used for the &quot;Diffie-Hellman Group Exchange&quot; key exchange method. The file format is described in <a href="/docs/linux/man/5-moduli/">moduli</a>(5). If no usable groups are found in this file then fixed internal groups will be used.  </dd> 
<dt>/etc/motd</dt> 
<dd>See <a href="/docs/linux/man/5-motd/">motd</a>(5).  </dd> 
<dt>/etc/nologin</dt> 
<dd>If this file exists, <code>sshd</code> refuses to let anyone except root log in. The contents of the file are displayed to anyone trying to log in, and non-root connections are refused. The file should be world-readable.  </dd> 
<dt>/etc/ssh/shosts.equiv</dt> 
<dd>This file is used in exactly the same way as hosts.equiv, but allows host-based authentication without permitting login with rlogin/rsh.  </dd> 
<dt>/etc/ssh/ssh_host_ecdsa_key</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_ed25519_key</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_mldsa44_ed25519_key</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_rsa_key</dt> 
<dd>These files contain the private parts of the host keys. These files should only be owned by root, readable only by root, and not accessible to others. Note that <code>sshd</code> does not start if these files are group/world-accessible.  </dd> 
<dt>/etc/ssh/ssh_host_ecdsa_key.pub</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_ed25519_key.pub</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_mldsa44_ed25519_key.pub</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_rsa_key.pub</dt> 
<dd>These files contain the public parts of the host keys. These files should be world-readable but writable only by root. Their contents should match the respective private parts. These files are not really used for anything; they are provided for the convenience of the user so their contents can be copied to known hosts files. These files are created using <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1).  </dd> 
<dt>/etc/ssh/ssh_known_hosts</dt> 
<dd>Systemwide list of known host keys. This file should be prepared by the system administrator to contain the public host keys of all machines in the organization. The format of this file is described above. This file should be writable only by root/the owner and should be world-readable.  </dd> 
<dt>/etc/ssh/sshd_config</dt> 
<dd>Contains configuration data for <code>sshd</code>. The file format and configuration options are described in <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5).  </dd> 
<dt>/etc/ssh/sshrc</dt> 
<dd>Similar to ~/.ssh/rc, it can be used to specify machine-specific login-time initializations globally. This file should be writable only by root, and should be world-readable.  </dd> 
<dt>/run/sshd</dt> 
<dd><a href="/docs/linux/man/2-chroot/">chroot</a>(2) directory used by <code>sshd</code> during privilege separation in the pre-authentication phase. The directory should not contain any files and must be owned by root and not group or world-writable.  </dd> 
<dt>/run/sshd.pid</dt> 
<dd>Contains the process ID of the <code>sshd</code> listening for connections (if there are several daemons running concurrently for different ports, this contains the process ID of the one started last). The content of this file is not sensitive; it can be world-readable.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-scp/">scp</a>(1), <a href="/docs/linux/man/1-sftp/">sftp</a>(1), <a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1), <a href="/docs/linux/man/1-ssh-keyscan/">ssh-keyscan</a>(1), <a href="/docs/linux/man/2-chroot/">chroot</a>(2), <a href="/docs/linux/man/5-hosts_access/">hosts_access</a>(5), <a href="/docs/linux/man/5-moduli/">moduli</a>(5), <a href="/docs/linux/man/5-sshd_config/">sshd_config</a>(5), inetd(8), <a href="/docs/linux/man/8-sftp-server/">sftp-server</a>(8)</p> <h2>AUTHORS</h2>
<p>OpenSSH is a derivative of the original and free ssh 1.2.12 release by Tatu Ylonen. Aaron Campbell, Bob Beck, Markus Friedl, Niels Provos, Theo de Raadt and Dug Song removed many bugs, re-added newer features and created OpenSSH. Markus Friedl contributed the support for SSH protocol versions 1.5 and 2.0. Niels Provos and Markus Friedl contributed support for privilege separation.</p>
