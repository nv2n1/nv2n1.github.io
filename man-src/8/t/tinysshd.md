---
title: "tinysshd(8)"
name: "tinysshd"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tinysshd/"
description: "tinysshd – Tiny SSH daemon"
---

<p>tinysshd – Tiny SSH daemon</p> <h2>SYNOPSIS</h2>
<pre><code>tinysshd [ options ] keydir</code></pre><h2>DESCRIPTION</h2>
<p><b>tinysshd</b> is a minimalistic SSH server which implements only a subset of SSHv2 features.</p>
<p><b>tinysshd</b> supports only secure cryptography (minimum 128-bit security, protected against cache-timing attacks)</p>
<p><b>tinysshd</b> doesn't implement older crypto (such as RSA, DSA, HMAC-MD5, HMAC-SHA1, 3DES, RC4, ...)</p>
<p><b>tinysshd</b> doesn't implement unsafe features (such as password or hostbased authentication)</p>
<p><b>tinysshd</b> doesn't have features such: SSH1 protocol, compression, port forwarding, agent forwarding, X11 forwarding ...</p>
<p><b>tinysshd</b> doesn't use dynamic memory allocation (no allocation failures, etc.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>no error messages</dd> 
<dt><b>-Q</b></dt> 
<dd>print error messages (default)</dd> 
<dt><b>-v</b></dt> 
<dd>print extra information</dd> 
<dt><b>-s</b></dt> 
<dd>enable state-of-the-art crypto (default) <p>signing - ssh-ed25519</p> <p>key-exchange - curve25519-sha256</p> <p>symmetric - chacha20-poly1305@openssh.com</p> </dd> 
<dt><b>-S</b></dt> 
<dd>disable state-of-the-art crypto</dd> 
<dt><b>-p</b></dt> 
<dd>enable post-quantum crypto (default) <p>signing - TODO (not implemented yet)</p> <p>key-exchange - sntrup761x25519-sha512@openssh.com</p> <p>symmetric - chacha20-poly1305@openssh.com</p> </dd> 
<dt><b>-P</b></dt> 
<dd>disable post-quantum crypto</dd> 
<dt><b>-l</b></dt> 
<dd>use syslog instead of standard error output (useful for running from inetd)</dd> 
<dt><b>-L</b></dt> 
<dd>don't use syslog, use standard error output (default)</dd> 
<dt><b>-x <i>name=command</i></b></dt> 
<dd>add subsystem command (e.g.: sftp=/usr/libexec/openssh/sftp-server)</dd> 
<dt><b>-e <i>command</i></b></dt> 
<dd>execute the given command instead of spawning the shell (disables <i>exec</i>/<i>subsystem</i> channel requests)</dd> 
<dt><i>keydir</i></dt> 
<dd>directory containing TinySSH keys, typically /etc/tinyssh/sshkeydir</dd>
</dl> <h2>AUTHORIZATION</h2>
<p><b>tinysshd</b> supports only public-key authorization via <b>AuthorizedKeysFile</b> ~/.ssh/authorized_keys. Each line of the file contains one key in format &quot;keytype base64-encoded-key comment&quot;. <b>tinyssh</b> supports only &quot;ssh-ed25519&quot; keytype.</p>
<p>~/.ssh/authorized_keys example:</p> <pre>ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAILV5AGhGQ1QVXjBWhTKJP3vrqE3isL4ivisBailQ14gS comment</pre> <h2>RUNNING</h2>
<dl> 
<dt><b>TCPSERVER</b></dt> 
<dd>tcpserver -HRDl0 0.0.0.0 22 /usr/sbin/tinysshd -v /etc/tinyssh/sshkeydir &amp;</dd> 
<dt><b>BUSYBOX</b></dt> 
<dd>busybox tcpsvd 0 22 tinysshd -v /etc/tinyssh/sshkeydir &amp;</dd> 
<dt><b>INETD</b></dt> 

</dl>
<p>/etc/inetd.conf:</p><p>ssh stream tcp nowait root /usr/sbin/tinysshd tinysshd -l -v /etc/tinyssh/sshkeydir</p> <dl> 
<dt><b>SYSTEMD</b></dt> 

</dl>
<p>tinysshd.socket:</p>
<pre>[Unit]
Description=TinySSH server socket
ConditionPathExists=!/etc/tinyssh/disable_tinysshd
[Socket]
ListenStream=22
Accept=yes
[Install]
WantedBy=sockets.target</pre> 
<p>tinysshd@.service:</p>
<pre>[Unit]
Description=Tiny SSH server
After=network.target auditd.service
[Service]
ExecStartPre=-/usr/sbin/tinysshd-makekey -q /etc/tinyssh/sshkeydir
EnvironmentFile=-/etc/default/tinysshd
ExecStart=/usr/sbin/tinysshd ${TINYSSHDOPTS} -- /etc/tinyssh/sshkeydir
KillMode=process
SuccessExitStatus=111
StandardInput=socket
StandardError=journal
[Install]
WantedBy=multi-user.target</pre> <h2>SEE ALSO</h2>
<p><b>tinysshd-makekey</b>(8), <b>tinysshd-printkey</b>(8)</p>

<pre>https://tinyssh.org/</pre>
