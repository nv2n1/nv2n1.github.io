---

title: "pscp(1)"
name: "pscp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pscp/"
description: "pscp – command-line SCP (secure copy) / SFTP client"
---

<p><b>pscp</b> - command-line SCP (secure copy) / SFTP client</p> <h2>SYNOPSIS</h2>
<pre><code>pscp [options] [user@]host:source target
pscp [options] source [source...] [user@]host:target
pscp [options] -ls [user@]host:filespec</code></pre><h2>DESCRIPTION</h2>
<p><b>pscp</b> is a command-line client for the SSH-based SCP (secure copy) and SFTP (secure file transfer protocol) protocols.</p> <h2>OPTIONS</h2>
<p>The command-line options supported by <i>pscp</i> are:</p>
<dl> 
<dt><b>-V</b></dt> 
<dd>Show version information and exit.</dd> 
<dt><b>-pgpfp</b></dt> 
<dd>Display the fingerprints of the PuTTY PGP Master Keys and exit, to aid in verifying new files released by the PuTTY team.</dd> 
<dt><b>-ls</b></dt> 
<dd>Remote directory listing.</dd> 
<dt><b>-p</b></dt> 
<dd>Preserve file attributes.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet, don't show statistics.</dd> 
<dt><b>-r</b></dt> 
<dd>Copy directories recursively.</dd> 
<dt><b>-unsafe</b></dt> 
<dd>Allow server-side wildcards (DANGEROUS).</dd> 
<dt><b>-v</b></dt> 
<dd>Show verbose messages.</dd> 
<dt><b>-load</b> <i>session</i></dt> 
<dd>Load settings from saved session.</dd> 
<dt><b>-P</b> <i>port</i></dt> 
<dd>Connect to port <i>port</i>.</dd> 
<dt><b>-proxycmd</b> <i>command</i></dt> 
<dd>Instead of making a TCP connection, use <i>command</i> as a proxy; network traffic will be redirected to the standard input and output of <i>command</i>. <i>command</i> must be a single word, so is likely to need quoting by the shell.</dd>
</dl> <p>The special strings <b>%host</b> and <b>%port</b> in <i>command</i> will be replaced by the hostname and port number you want to connect to; to get a literal <b>%</b> sign, enter <b>%%</b>.</p>
<p>Backslash escapes are also supported, such as sequences like <b>\n</b> being replaced by a literal newline; to get a literal backslash, enter <b>\\</b>. (Further escaping may be required by the shell.)</p>
<p>(See the main PuTTY manual for full details of the supported <b>%</b>- and backslash-delimited tokens, although most of them are probably not very useful in this context.)</p> <dl> 
<dt><b>-preconnectcommand</b> <i>command</i></dt> 
<dd>Specify an external command to run just before making the main network connection. The syntax of <i>command</i> is similar to that for <b>-proxycmd</b>.</dd> 
<dt><b>-l</b> <i>user</i></dt> 
<dd>Set remote username to <i>user</i>.</dd> 
<dt><b>-batch</b></dt> 
<dd>Disable interactive prompts.</dd> 
<dt><b>-no-sanitise-stderr</b></dt> 
<dd>By default, PSCP will filter control characters from the standard error channel from the server, to prevent remote processes sending confusing escape sequences. This option forces the standard error channel to not be filtered.</dd> 
<dt><b>-pwfile</b> <i>filename</i></dt> 
<dd>Open the specified file, and use the first line of text read from it as the remote password.</dd> 
<dt><b>-pw</b> <i>password</i></dt> 
<dd>Set remote password to <i>password</i>. <i>CAUTION:</i> this will likely make the password visible to other users of the local machine (via commands such as `<b>ps</b>' or `<b>w</b>'). Use <b>-pwfile</b> instead.</dd> 
<dt><b>-1</b></dt> 
<dd>Force use of SSH protocol version 1.</dd> 
<dt><b>-2</b></dt> 
<dd>Force use of SSH protocol version 2.</dd> 
<dt><b>-ssh-connection</b></dt> 
<dd>Force use of the `bare <b>ssh-connection</b>' protocol. This is only likely to be useful when connecting to a <b>psusan</b>(<i>1</i>) server, most likely with an absolute path to a Unix-domain socket in place of <i>host</i>.</dd> 
<dt><b>-ssh</b></dt> 
<dd>Force use of the SSH protocol. (This is usually not needed; it's only likely to be useful if you need to override some other configuration of the `bare <b>ssh-connection</b>' protocol.)</dd> 
<dt><b>-4</b>, <b>-6</b></dt> 
<dd>Force use of IPv4 or IPv6 for network connections.</dd> 
<dt><b>-C</b></dt> 
<dd>Enable SSH compression.</dd> 
<dt><b>-i</b> <i>keyfile</i></dt> 
<dd>Private key file for user authentication. For SSH-2 keys, this key file must be in PuTTY's PPK format, not OpenSSH's format or anyone else's.</dd>
</dl> <p>If you are using an authentication agent, you can also specify a <i>public</i> key here (in RFC 4716 or OpenSSH format), to identify which of the agent's keys to use.</p> <dl> 
<dt><b>-noagent</b></dt> 
<dd>Don't try to use an authentication agent.</dd> 
<dt><b>-agent</b></dt> 
<dd>Allow use of an authentication agent. (This option is only necessary to override a setting in a saved session.)</dd> 
<dt><b>-no-trivial-auth</b></dt> 
<dd>Disconnect from any SSH server which accepts authentication without ever having asked for any kind of password or signature or token. (You might want to enable this for a server you always expect to challenge you, for instance to ensure you don't accidentally type your key file's passphrase into a compromised server spoofing PSCP's passphrase prompt.)</dd> 
<dt><b>-hostkey</b> <i>key</i></dt> 
<dd>Specify an acceptable host public key. This option may be specified multiple times; each key can be either a fingerprint (<b>SHA256:AbCdE...</b>, <b>99:aa:bb:...</b>, etc) or a base64-encoded blob in OpenSSH's one-line format.</dd>
</dl> <p>Specifying this option overrides automated host key management; <i>only</i> the key(s) specified on the command-line will be accepted (unless a saved session also overrides host keys, in which case those will be added to), and the host key cache will not be written.</p> <dl> 
<dt><b>-scp</b></dt> 
<dd>Force use of SCP protocol.</dd> 
<dt><b>-sftp</b></dt> 
<dd>Force use of SFTP protocol.</dd> 
<dt><b>-sshlog</b> <i>logfile</i></dt> 
 
<dt><b>-sshrawlog</b> <i>logfile</i></dt> 
<dd>These options make <b>pscp</b> log protocol details to a file. (Some of these may be sensitive, although by default an effort is made to suppress obvious passwords.)</dd>
</dl> <p><b>-sshlog</b> logs decoded SSH packets and other events (those that <b>-v</b> would print). <b>-sshrawlog</b> additionally logs the raw encrypted packet data.</p> <dl> 
<dt><b>-logoverwrite</b></dt> 
<dd>If PSCP is configured to write to a log file that already exists, discard the existing file.</dd> 
<dt><b>-logappend</b></dt> 
<dd>If PSCP is configured to write to a log file that already exists, append new log data to the existing file.</dd>
</dl> <h2>MORE INFORMATION</h2>
<p>For more information on <b>pscp</b> it's probably best to go and look at the manual on the PuTTY web page:</p>
<p><b>https://www.chiark.greenend.org.uk/~sgtatham/putty/</b></p> <h2>BUGS</h2>
<p>This man page isn't terribly complete. See the above web link for better documentation.</p>
