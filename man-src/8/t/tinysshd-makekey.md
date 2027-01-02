---
title: "tinysshd-makekey(8)"
name: "tinysshd-makekey"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tinysshd-makekey/"
description: "tinysshd-makekey – create TinySSH key-directory"
---

<p>tinysshd-makekey – create TinySSH key-directory</p> <h2>SYNOPSIS</h2>
<pre><code>tinysshd-makekey [ options ] keydir</code></pre><h2>DESCRIPTION</h2>
<p><b>tinysshd-makekey</b> safely creates secret-keys and appropriate public-keys in directory <i>keydir</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>no error messages</dd> 
<dt><b>-Q</b></dt> 
<dd>print error messages (default)</dd> 
<dt><i>keydir</i></dt> 
<dd>directory for TinySSH keys, typically /etc/tinyssh/sshkeydir</dd>
</dl> <h2>EXAMPLE</h2>
<p>tinysshd-makekey /etc/tinyssh/sshkeydir</p> <h2>SEE ALSO</h2>
<p><b>tinysshd</b>(8), <b>tinysshd-printkey</b>(8)</p>

<pre>https://tinyssh.org/</pre>
