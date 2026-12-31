---
title: "sasldblistusers2(8)"
name: "sasldblistusers2"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sasldblistusers2/"
description: "sasldblistusers2 – list users in sasldb"
---

<p>sasldblistusers2 – list users in sasldb</p> <h2>SYNOPSIS</h2>
<pre><code>sasldblistusers2 [-f file] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><i>sasldblistusers2</i> is used to list the users in the SASL password database (usually /etc/sasldb2). This will NOT list all the users in /etc/passwd, shadow, PAM, etc. only those created by SASL (via <i>saslpasswd2</i>).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f file</b></dt> 
<dd>use <b>file</b> for sasldb</dd> 
<dt><b>-v</b></dt> 
<dd>Print libsasl2 version number and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-saslpasswd2/">saslpasswd2</a>(8)</p>
<dl> 
<dt>rfc4422 - Simple Authentication and Security Layer (SASL)</dt> 

</dl>
