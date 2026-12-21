---

title: "sftp(1)"
name: "sftp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sftp/"
description: "sftp – OpenSSH secure file transfer"
---

<p><code>sftp</code> – OpenSSH secure file transfer</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sftp</code></td> <td>[<code>-46AaCfNpqrv</code>] [<code>-B</code> <var>buffer_size</var>] [<code>-b</code> <var>batchfile</var>] [<code>-c</code> <var>cipher</var>] [<code>-D</code> <var>sftp_server_command</var>] [<code>-F</code> <var>ssh_config</var>] [<code>-i</code> <var>identity_file</var>] [<code>-J</code> <var>destination</var>] [<code>-l</code> <var>limit</var>] [<code>-o</code> <var>ssh_option</var>] [<code>-P</code> <var>port</var>] [<code>-R</code> <var>num_requests</var>] [<code>-S</code> <var>program</var>] [<code>-s</code> <var>subsystem</var> | <var>sftp_server</var>] [<code>-X</code> <var>sftp_option</var>] <var>destination</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sftp</code> is a file transfer program, similar to <a href="/docs/linux/man/1-ftp/">ftp</a>(1), which performs all operations over an encrypted <a href="/docs/linux/man/1-ssh/">ssh</a>(1) transport. It may also use many features of ssh, such as public key authentication and compression.</p>
<p>The <var>destination</var> may be specified either as [user@]host[:path] or as a URI in the form sftp://[user@]host[:port][/path].</p>
<p>If the <var>destination</var> includes a <var>path</var> and it is not a directory, <code>sftp</code> will retrieve files automatically if a non-interactive authentication method is used; otherwise it will do so after successful interactive authentication.</p>
<p>If no <var>path</var> is specified, or if the <var>path</var> is a directory, <code>sftp</code> will log in to the specified <var>host</var> and enter interactive command mode, changing to the remote directory if one was specified. An optional trailing slash can be used to force the <var>path</var> to be interpreted as a directory.</p>
<p>Since the destination formats use colon characters to delimit host names from path names or port numbers, IPv6 addresses must be enclosed in square brackets to avoid ambiguity.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-4</code></dt> 
<dd>Forces <code>sftp</code> to use IPv4 addresses only.</dd> 
<dt><code>-6</code></dt> 
<dd>Forces <code>sftp</code> to use IPv6 addresses only.</dd> 
<dt><code>-A</code></dt> 
<dd>Allows forwarding of <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1) to the remote system. The default is not to forward an authentication agent.</dd> 
<dt><code>-a</code></dt> 
<dd>Attempt to continue interrupted transfers rather than overwriting existing partial or complete copies of files. If the partial contents differ from those being transferred, then the resultant file is likely to be corrupt.</dd> 
<dt><code>-B</code> <var>buffer_size</var></dt> 
<dd>Specify the size of the buffer that <code>sftp</code> uses when transferring files. Larger buffers require fewer round trips at the cost of higher memory consumption. The default is 32768 bytes.</dd> 
<dt><code>-b</code> <var>batchfile</var></dt> 
<dd>Batch mode reads a series of commands from an input <var>batchfile</var> instead of <i>stdin</i>. Since it lacks user interaction, it should be used in conjunction with non-interactive authentication to obviate the need to enter a password at connection time (see <a href="/docs/linux/man/8-sshd/">sshd</a>(8) and <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) for details). <p>A <var>batchfile</var> of ‘-’ may be used to indicate standard input. <code>sftp</code> will abort if any of the following commands fail: <code>get</code>, <code>put</code>, <code>reget</code>, <code>reput</code>, <code>rename</code>, <code>ln</code>, <code>rm</code>, <code>mkdir</code>, <code>chdir</code>, <code>ls</code>, <code>lchdir</code>, <code>copy</code>, <code>cp</code>, <code>chmod</code>, <code>chown</code>, <code>chgrp</code>, <code>lpwd</code>, <code>df</code>, <code>symlink</code>, and <code>lmkdir</code>.</p> <p>Termination on error can be suppressed on a command by command basis by prefixing the command with a ‘-’ character (for example, <code>-rm /tmp/blah*</code>). Echo of the command may be suppressed by prefixing the command with a ‘@’ character. These two prefixes may be combined in any order, for example <code>-@ls /bsd</code>.</p> </dd> 
<dt><code>-C</code></dt> 
<dd>Enables compression (via ssh's <code>-C</code> flag).</dd> 
<dt><code>-c</code> <var>cipher</var></dt> 
<dd>Selects the cipher to use for encrypting the data transfers. This option is directly passed to <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</dd> 
<dt><code>-D</code> <var>sftp_server_command</var></dt> 
<dd>Connect directly to a local sftp server (rather than via <a href="/docs/linux/man/1-ssh/">ssh</a>(1)). A command and arguments may be specified, for example &quot;/path/sftp-server -el debug3&quot;. This option may be useful in debugging the client and server.</dd> 
<dt><code>-F</code> <var>ssh_config</var></dt> 
<dd>Specifies an alternative per-user configuration file for <a href="/docs/linux/man/1-ssh/">ssh</a>(1). This option is directly passed to <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</dd> 
<dt><code>-f</code></dt> 
<dd>Requests that files be flushed to disk immediately after transfer. When uploading files, this feature is only enabled if the server implements the &quot;fsync@openssh.com&quot; extension.</dd> 
<dt><code>-i</code> <var>identity_file</var></dt> 
<dd>Selects the file from which the identity (private key) for public key authentication is read. This option is directly passed to <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</dd> 
<dt><code>-J</code> <var>destination</var></dt> 
<dd>Connect to the target host by first making an <code>sftp</code> connection to the jump host described by <var>destination</var> and then establishing a TCP forwarding to the ultimate destination from there. Multiple jump hops may be specified separated by comma characters. This is a shortcut to specify a <code>ProxyJump</code> configuration directive. This option is directly passed to <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</dd> 
<dt><code>-l</code> <var>limit</var></dt> 
<dd>Limits the used bandwidth, specified in Kbit/s.</dd> 
<dt><code>-N</code></dt> 
<dd>Disables quiet mode, e.g. to override the implicit quiet mode set by the <code>-b</code> flag.</dd> 
<dt><code>-o</code> <var>ssh_option</var></dt> 
<dd>Can be used to pass options to <code>ssh</code> in the format used in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5). This is useful for specifying options for which there is no separate <code>sftp</code> command-line flag. For example, to specify an alternate port use: <code>sftp -oPort=24</code>. For full details of the options listed below, and their possible values, see <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5).  <dl> 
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
<dd>Specifies the port to connect to on the remote host.</dd> 
<dt><code>-p</code></dt> 
<dd>Preserves modification times, access times, and modes from the original files transferred.</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode: disables the progress meter as well as warning and diagnostic messages from <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</dd> 
<dt><code>-R</code> <var>num_requests</var></dt> 
<dd>Specify how many requests may be outstanding at any one time. Increasing this may slightly improve file transfer speed but will increase memory usage. The default is 64 outstanding requests.</dd> 
<dt><code>-r</code></dt> 
<dd>Recursively copy entire directories when uploading and downloading. Note that <code>sftp</code> does not follow symbolic links encountered in the tree traversal.</dd> 
<dt><code>-S</code> <var>program</var></dt> 
<dd>Name of the <var>program</var> to use for the encrypted connection. The program must understand <a href="/docs/linux/man/1-ssh/">ssh</a>(1) options.</dd> 
<dt><code>-s</code> <var>subsystem</var> | <var>sftp_server</var></dt> 
<dd>Specifies the SSH2 subsystem or the path for an sftp server on the remote host. A path is useful when the remote <a href="/docs/linux/man/8-sshd/">sshd</a>(8) does not have an sftp subsystem configured.</dd> 
<dt><code>-v</code></dt> 
<dd>Raise logging level. This option is also passed to ssh.</dd> 
<dt><code>-X</code> <var>sftp_option</var></dt> 
<dd>Specify an option that controls aspects of SFTP protocol behaviour. The valid options are: <dl> 
<dt><code>nrequests</code>=<var>value</var></dt> 
<dd>Controls how many concurrent SFTP read or write requests may be in progress at any point in time during a download or upload. By default 64 requests may be active concurrently.</dd> 
<dt><code>buffer</code>=<var>value</var></dt> 
<dd>Controls the maximum buffer size for a single SFTP read/write operation used during download or upload. By default a 32KB buffer is used.</dd> </dl> </dd>
</dl> <h2>INTERACTIVE COMMANDS</h2>
<p>Once in interactive mode, <code>sftp</code> understands a set of commands similar to those of <a href="/docs/linux/man/1-ftp/">ftp</a>(1). Commands are case insensitive. Pathnames that contain spaces must be enclosed in quotes. Any special characters contained within pathnames that are recognized by <a href="/docs/linux/man/3-glob/">glob</a>(3) must be escaped with backslashes (‘\’).</p>
<dl> 
<dt><code>bye</code></dt> 
<dd>Quit <code>sftp</code>.</dd> 
<dt><code>cd</code> [<var>path</var>]</dt> 
<dd>Change remote directory to <var>path</var>. If <var>path</var> is not specified, then change directory to the one the session started in.</dd> 
<dt><code>chgrp</code> [<code>-h</code>] <var>grp</var> <var>path</var></dt> 
<dd>Change group of file <var>path</var> to <var>grp</var>. <var>path</var> may contain <a href="/docs/linux/man/7-glob/">glob</a>(7) characters and may match multiple files. <var>grp</var> must be a numeric GID. <p>If the <code>-h</code> flag is specified, then symlinks will not be followed. Note that this is only supported by servers that implement the &quot;lsetstat@openssh.com&quot; extension.</p> </dd> 
<dt><code>chmod</code> [<code>-h</code>] <var>mode</var> <var>path</var></dt> 
<dd>Change permissions of file <var>path</var> to <var>mode</var>. <var>path</var> may contain <a href="/docs/linux/man/7-glob/">glob</a>(7) characters and may match multiple files. <p>If the <code>-h</code> flag is specified, then symlinks will not be followed. Note that this is only supported by servers that implement the &quot;lsetstat@openssh.com&quot; extension.</p> </dd> 
<dt><code>chown</code> [<code>-h</code>] <var>own</var> <var>path</var></dt> 
<dd>Change owner of file <var>path</var> to <var>own</var>. <var>path</var> may contain <a href="/docs/linux/man/7-glob/">glob</a>(7) characters and may match multiple files. <var>own</var> must be a numeric UID. <p>If the <code>-h</code> flag is specified, then symlinks will not be followed. Note that this is only supported by servers that implement the &quot;lsetstat@openssh.com&quot; extension.</p> </dd> 
<dt><code>copy</code> <var>oldpath</var> <var>newpath</var></dt> 
<dd>Copy remote file from <var>oldpath</var> to <var>newpath</var>. <p>Note that this is only supported by servers that implement the &quot;copy-data&quot; extension.</p> </dd> 
<dt><code>cp</code> <var>oldpath</var> <var>newpath</var></dt> 
<dd>Alias to <code>copy</code> command.</dd> 
<dt><code>df</code> [<code>-hi</code>] [<var>path</var>]</dt> 
<dd>Display usage information for the filesystem holding the current directory (or <var>path</var> if specified). If the <code>-h</code> flag is specified, the capacity information will be displayed using &quot;human-readable&quot; suffixes. The <code>-i</code> flag requests display of inode information in addition to capacity information. This command is only supported on servers that implement the “statvfs@openssh.com” extension.</dd> 
<dt><code>exit</code></dt> 
<dd>Quit <code>sftp</code>.</dd> 
<dt><code>get</code> [<code>-afpR</code>] <var>remote-path</var> [<var>local-path</var>]</dt> 
<dd>Retrieve the <var>remote-path</var> and store it on the local machine. If the local path name is not specified, it is given the same name it has on the remote machine. <var>remote-path</var> may contain <a href="/docs/linux/man/7-glob/">glob</a>(7) characters and may match multiple files. If it does and <var>local-path</var> is specified, then <var>local-path</var> must specify a directory. <p>If the <code>-a</code> flag is specified, then attempt to resume partial transfers of existing files. Note that resumption assumes that any partial copy of the local file matches the remote copy. If the remote file contents differ from the partial local copy then the resultant file is likely to be corrupt.</p> <p>If the <code>-f</code> flag is specified, then <a href="/docs/linux/man/2-fsync/">fsync</a>(2) will be called after the file transfer has completed to flush the file to disk.</p> <p>If the <code>-p</code> flag is specified, then full file permissions and access times are copied too.</p> <p>If the <code>-R</code> flag is specified then directories will be copied recursively. Note that <code>sftp</code> does not follow symbolic links when performing recursive transfers.</p> </dd> 
<dt><code>help</code></dt> 
<dd>Display help text.</dd> 
<dt><code>lcd</code> [<var>path</var>]</dt> 
<dd>Change local directory to <var>path</var>. If <var>path</var> is not specified, then change directory to the local user's home directory.</dd> 
<dt><code>lls</code> [<var>ls-options</var> [<var>path</var>]]</dt> 
<dd>Display local directory listing of either <var>path</var> or current directory if <var>path</var> is not specified. <var>ls-options</var> may contain any flags supported by the local system's <a href="/docs/linux/man/1-ls/">ls</a>(1) command. <var>path</var> may contain <a href="/docs/linux/man/7-glob/">glob</a>(7) characters and may match multiple files.</dd> 
<dt><code>lmkdir</code> <var>path</var></dt> 
<dd>Create local directory specified by <var>path</var>.</dd> 
<dt><code>ln</code> [<code>-s</code>] <var>oldpath</var> <var>newpath</var></dt> 
<dd>Create a link from <var>oldpath</var> to <var>newpath</var>. If the <code>-s</code> flag is specified the created link is a symbolic link, otherwise it is a hard link.</dd> 
<dt><code>lpwd</code></dt> 
<dd>Print local working directory.</dd> 
<dt><code>ls</code> [<code>-1afhlnrSt</code>] [<var>path</var>]</dt> 
<dd>Display a remote directory listing of either <var>path</var> or the current directory if <var>path</var> is not specified. <var>path</var> may contain <a href="/docs/linux/man/7-glob/">glob</a>(7) characters and may match multiple files. <p>The following flags are recognized and alter the behaviour of <code>ls</code> accordingly:</p> <dl> 
<dt><code>-1</code></dt> 
<dd>Produce single columnar output.</dd> 
<dt><code>-a</code></dt> 
<dd>List files beginning with a dot (‘.’).</dd> 
<dt><code>-f</code></dt> 
<dd>Do not sort the listing. The default sort order is lexicographical.</dd> 
<dt><code>-h</code></dt> 
<dd>When used with a long format option, use unit suffixes: Byte, Kilobyte, Megabyte, Gigabyte, Terabyte, Petabyte, and Exabyte in order to reduce the number of digits to four or fewer using powers of 2 for sizes (K=1024, M=1048576, etc.).</dd> 
<dt><code>-l</code></dt> 
<dd>Display additional details including permissions and ownership information.</dd> 
<dt><code>-n</code></dt> 
<dd>Produce a long listing with user and group information presented numerically.</dd> 
<dt><code>-r</code></dt> 
<dd>Reverse the sort order of the listing.</dd> 
<dt><code>-S</code></dt> 
<dd>Sort the listing by file size.</dd> 
<dt><code>-t</code></dt> 
<dd>Sort the listing by last modification time.</dd> </dl> </dd> 
<dt><code>lumask</code> <var>umask</var></dt> 
<dd>Set local umask to <var>umask</var>.</dd> 
<dt><code>mkdir</code> <var>path</var></dt> 
<dd>Create remote directory specified by <var>path</var>.</dd> 
<dt><code>progress</code></dt> 
<dd>Toggle display of progress meter.</dd> 
<dt><code>put</code> [<code>-afpR</code>] <var>local-path</var> [<var>remote-path</var>]</dt> 
<dd>Upload <var>local-path</var> and store it on the remote machine. If the remote path name is not specified, it is given the same name it has on the local machine. <var>local-path</var> may contain <a href="/docs/linux/man/7-glob/">glob</a>(7) characters and may match multiple files. If it does and <var>remote-path</var> is specified, then <var>remote-path</var> must specify a directory. <p>If the <code>-a</code> flag is specified, then attempt to resume partial transfers of existing files. Note that resumption assumes that any partial copy of the remote file matches the local copy. If the local file contents differ from the remote local copy then the resultant file is likely to be corrupt.</p> <p>If the <code>-f</code> flag is specified, then a request will be sent to the server to call <a href="/docs/linux/man/2-fsync/">fsync</a>(2) after the file has been transferred. Note that this is only supported by servers that implement the &quot;fsync@openssh.com&quot; extension.</p> <p>If the <code>-p</code> flag is specified, then full file permissions and access times are copied too.</p> <p>If the <code>-R</code> flag is specified then directories will be copied recursively. Note that <code>sftp</code> does not follow symbolic links when performing recursive transfers.</p> </dd> 
<dt><code>pwd</code></dt> 
<dd>Display remote working directory.</dd> 
<dt><code>quit</code></dt> 
<dd>Quit <code>sftp</code>.</dd> 
<dt><code>reget</code> [<code>-fpR</code>] <var>remote-path</var> [<var>local-path</var>]</dt> 
<dd>Resume download of <var>remote-path</var>. Equivalent to <code>get</code> with the <code>-a</code> flag set.</dd> 
<dt><code>reput</code> [<code>-fpR</code>] <var>local-path</var> [<var>remote-path</var>]</dt> 
<dd>Resume upload of <var>local-path</var>. Equivalent to <code>put</code> with the <code>-a</code> flag set.</dd> 
<dt><code>rename</code> <var>oldpath newpath</var></dt> 
<dd>Rename remote file from <var>oldpath</var> to <var>newpath</var>.</dd> 
<dt><code>rm</code> <var>path</var></dt> 
<dd>Delete remote file specified by <var>path</var>.</dd> 
<dt><code>rmdir</code> <var>path</var></dt> 
<dd>Remove remote directory specified by <var>path</var>.</dd> 
<dt><code>symlink</code> <var>oldpath newpath</var></dt> 
<dd>Create a symbolic link from <var>oldpath</var> to <var>newpath</var>.</dd> 
<dt><code>version</code></dt> 
<dd>Display the <code>sftp</code> protocol version.</dd> 
<dt><code>!</code><var>command</var></dt> 
<dd>Execute <var>command</var> in local shell.</dd> 
<dt><code>!</code></dt> 
<dd>Escape to local shell.</dd> 
<dt><code>?</code></dt> 
<dd>Synonym for help.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ftp/">ftp</a>(1), <a href="/docs/linux/man/1-ls/">ls</a>(1), <a href="/docs/linux/man/1-scp/">scp</a>(1), <a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1), <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1), <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5), <a href="/docs/linux/man/7-glob/">glob</a>(7), <a href="/docs/linux/man/8-sftp-server/">sftp-server</a>(8), <a href="/docs/linux/man/8-sshd/">sshd</a>(8)</p>
<p><cite>T. Ylonen and S. Lehtinen, SSH File Transfer Protocol, draft-ietf-secsh-filexfer-00.txt, January 2001, work in progress material.</cite></p>
