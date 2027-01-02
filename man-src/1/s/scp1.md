---
title: "scp1(1)"
name: "scp1"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scp1/"
description: "scp – secure copy (remote file copy program)"
---

<p><code>scp</code> – secure copy (remote file copy program)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>scp</code></td> <td>[<code>-12346BCpqrv</code>] [<code>-c</code> <var>cipher</var>] [<code>-F</code> <var>ssh_config</var>] [<code>-i</code> <var>identity_file</var>] [<code>-l</code> <var>limit</var>] [<code>-o</code> <var>ssh_option</var>] [<code>-P</code> <var>port</var>] [<code>-S</code> <var>program</var>] [[<var>user</var>@]<var>host1</var>:]<var>file1</var> <var>...</var> [[<var>user</var>@]<var>host2</var>:]<var>file2</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>scp</code> copies files between hosts on a network. It uses <a href="/docs/linux/man/1-ssh/">ssh</a>(1) for data transfer, and uses the same authentication and provides the same security as <a href="/docs/linux/man/1-ssh/">ssh</a>(1). <code>scp</code> will ask for passwords or passphrases if they are needed for authentication.</p>
<p>File names may contain a user and host specification to indicate that the file is to be copied to/from that host. Local file names can be made explicit using absolute or relative pathnames to avoid <code>scp</code> treating file names containing ‘:’ as host specifiers. Copies between two remote hosts are also permitted.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-1</code></dt> 
<dd>Forces <code>scp</code> to use protocol 1.</dd> 
<dt><code>-2</code></dt> 
<dd>Forces <code>scp</code> to use protocol 2.</dd> 
<dt><code>-3</code></dt> 
<dd>Copies between two remote hosts are transferred through the local host. Without this option the data is copied directly between the two remote hosts. Note that this option disables the progress meter.</dd> 
<dt><code>-4</code></dt> 
<dd>Forces <code>scp</code> to use IPv4 addresses only.</dd> 
<dt><code>-6</code></dt> 
<dd>Forces <code>scp</code> to use IPv6 addresses only.</dd> 
<dt><code>-B</code></dt> 
<dd>Selects batch mode (prevents asking for passwords or passphrases).</dd> 
<dt><code>-C</code></dt> 
<dd>Compression enable. Passes the <code>-C</code> flag to <a href="/docs/linux/man/1-ssh/">ssh</a>(1) to enable compression.</dd> 
<dt><code>-c</code> <var>cipher</var></dt> 
<dd>Selects the cipher to use for encrypting the data transfer. This option is directly passed to <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</dd> 
<dt><code>-F</code> <var>ssh_config</var></dt> 
<dd>Specifies an alternative per-user configuration file for <code>ssh</code>. This option is directly passed to <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</dd> 
<dt><code>-i</code> <var>identity_file</var></dt> 
<dd>Selects the file from which the identity (private key) for public key authentication is read. This option is directly passed to <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</dd> 
<dt><code>-l</code> <var>limit</var></dt> 
<dd>Limits the used bandwidth, specified in Kbit/s.</dd> 
<dt><code>-o</code> <var>ssh_option</var></dt> 
<dd>Can be used to pass options to <code>ssh</code> in the format used in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5). This is useful for specifying options for which there is no separate <code>scp</code> command-line flag. For full details of the options listed below, and their possible values, see <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5).  <dl> 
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
<dt>Compression</dt> <dd style="width: auto;"> </dd> 
<dt>CompressionLevel</dt> <dd style="width: auto;"> </dd> 
<dt>ConnectionAttempts</dt> <dd style="width: auto;"> </dd> 
<dt>ConnectTimeout</dt> <dd style="width: auto;"> </dd> 
<dt>ControlMaster</dt> <dd style="width: auto;"> </dd> 
<dt>ControlPath</dt> <dd style="width: auto;"> </dd> 
<dt>ControlPersist</dt> <dd style="width: auto;"> </dd> 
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
<dt>IPQoS</dt> <dd style="width: auto;"> </dd> 
<dt>KbdInteractiveAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>KbdInteractiveDevices</dt> <dd style="width: auto;"> </dd> 
<dt>KexAlgorithms</dt> <dd style="width: auto;"> </dd> 
<dt>LogLevel</dt> <dd style="width: auto;"> </dd> 
<dt>MACs</dt> <dd style="width: auto;"> </dd> 
<dt>NoHostAuthenticationForLocalhost</dt> <dd style="width: auto;"> </dd> 
<dt>NumberOfPasswordPrompts</dt> <dd style="width: auto;"> </dd> 
<dt>PasswordAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>PKCS11Provider</dt> <dd style="width: auto;"> </dd> 
<dt>Port</dt> <dd style="width: auto;"> </dd> 
<dt>PreferredAuthentications</dt> <dd style="width: auto;"> </dd> 
<dt>Protocol</dt> <dd style="width: auto;"> </dd> 
<dt>ProxyCommand</dt> <dd style="width: auto;"> </dd> 
<dt>ProxyJump</dt> <dd style="width: auto;"> </dd> 
<dt>PubkeyAcceptedKeyTypes</dt> <dd style="width: auto;"> </dd> 
<dt>PubkeyAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>RekeyLimit</dt> <dd style="width: auto;"> </dd> 
<dt>RhostsRSAAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>RSAAuthentication</dt> <dd style="width: auto;"> </dd> 
<dt>SendEnv</dt> <dd style="width: auto;"> </dd> 
<dt>ServerAliveInterval</dt> <dd style="width: auto;"> </dd> 
<dt>ServerAliveCountMax</dt> <dd style="width: auto;"> </dd> 
<dt>StrictHostKeyChecking</dt> <dd style="width: auto;"> </dd> 
<dt>TCPKeepAlive</dt> <dd style="width: auto;"> </dd> 
<dt>UpdateHostKeys</dt> <dd style="width: auto;"> </dd> 
<dt>UsePrivilegedPort</dt> <dd style="width: auto;"> </dd> 
<dt>User</dt> <dd style="width: auto;"> </dd> 
<dt>UserKnownHostsFile</dt> <dd style="width: auto;"> </dd> 
<dt>VerifyHostKeyDNS</dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt><code>-P</code> <var>port</var></dt> 
<dd>Specifies the port to connect to on the remote host. Note that this option is written with a capital ‘P’, because <code>-p</code> is already reserved for preserving the times and modes of the file.</dd> 
<dt><code>-p</code></dt> 
<dd>Preserves modification times, access times, and modes from the original file.</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode: disables the progress meter as well as warning and diagnostic messages from <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</dd> 
<dt><code>-r</code></dt> 
<dd>Recursively copy entire directories. Note that <code>scp</code> follows symbolic links encountered in the tree traversal.</dd> 
<dt><code>-S</code> <var>program</var></dt> 
<dd>Name of <var>program</var> to use for the encrypted connection. The program must understand <a href="/docs/linux/man/1-ssh/">ssh</a>(1) options.</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose mode. Causes <code>scp</code> and <a href="/docs/linux/man/1-ssh/">ssh</a>(1) to print debugging messages about their progress. This is helpful in debugging connection, authentication, and configuration problems.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>scp</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sftp/">sftp</a>(1), <a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1), <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5), <a href="/docs/linux/man/8-sshd/">sshd</a>(8)</p> <h2>HISTORY</h2>
<p><code>scp</code> is based on the rcp program in BSD source code from the Regents of the University of California.</p> <h2>AUTHORS</h2>
<p>Timo Rinne &lt;<a href="mailto:tri@iki.fi">tri@iki.fi</a>&gt; <br/> Tatu Ylonen &lt;<a href="mailto:ylo@cs.hut.fi">ylo@cs.hut.fi</a>&gt;</p>
