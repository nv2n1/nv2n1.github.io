---
title: "tinysshnoneauthd(8)"
name: "tinysshnoneauthd"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tinysshnoneauthd/"
description: "tinysshnoneauthd – Tiny SSH daemon with 'none' auth. enabled"
---

<p>tinysshnoneauthd – Tiny SSH daemon with 'none' auth. enabled</p> <h2>SYNOPSIS</h2>
<pre><code>tinysshnoneauthd [ options ] keydir</code></pre><h2>DESCRIPTION</h2>
<p><b>tinysshnoneauthd</b> creates encrypted (but not authenticated) SSH connection. It's used to protect older protocols which uses e.g. telnet etc.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>no error messages</dd> 
<dt><b>-Q</b></dt> 
<dd>print error messages (default)</dd> 
<dt><b>-v</b></dt> 
<dd>print extra information</dd> 
<dt><b>-l</b></dt> 
<dd>use syslog instead of standard error output (useful for running from inetd)</dd> 
<dt><b>-L</b></dt> 
<dd>don't use syslog, use standard error output (default)</dd> 
<dt><b>-e <i>command</i></b></dt> 
<dd>execute the given command instead of spawning the shell (disables <i>exec</i>/<i>subsystem</i> channel requests)</dd> 
<dt><i>keydir</i></dt> 
<dd>directory containing TinySSH keys, typically /etc/tinyssh/sshkeydir</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>TCPSERVER</b></dt> 
<dd> <pre>useradd tinysshnoneauth
mkdir -p /home/tinysshnoneauth/
tinysshd-makekey /home/tinysshnoneauth/sshkeydir
chown -R tinysshnoneauth /home/tinysshnoneauth/sshkeydir
envuidgid tinysshnoneauth tcpserver -UHRDl0 0 2222 /usr/sbin/tinysshnoneauthd -vv -e 'cat /etc/motd' /home/tinysshnoneauth/sshkeydir</pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tinysshd</b>(8), <b>tinysshd-makekey</b>(8), <b>tinysshd-printkey</b>(8)</p>

<pre>https://tinyssh.org/</pre>
