---
title: "saslpasswd2(8)"
name: "saslpasswd2"
section: "8"
letter: "s"
url: "/docs/linux/man/8-saslpasswd2/"
description: "saslpasswd2 – set a user's sasl password"
---

<p>saslpasswd2 – set a user's sasl password</p> <h2>SYNOPSIS</h2>
<pre><code>saslpasswd2 [-p] [-d] [-c] [-n] [-f file] [-u domain] [-a appname] [-v] userid</code></pre><h2>DESCRIPTION</h2>
<p><i>saslpasswd2</i> is used by a server administrator to set a user's sasl password for server programs and SASL mechanisms which use the standard libsasl database of user secrets.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd>Pipe mode - saslpasswd2 will neither prompt for the password nor verify that it was entered correctly. This is the default when standard input is not a terminal.</dd> 
<dt><b>-c</b></dt> 
<dd>Creates an entry for the user if the user doesn't already exist. This is mutually exclusive with the <b>-d</b> (delete user) flag.</dd> 
<dt><b>-d</b></dt> 
<dd>Deletes the entry for the user. This is mutually exclusive with the <b>-c</b> (create user) flag.</dd> 
<dt><b>-n</b></dt> 
<dd>Don't set the plaintext <i>userPassword</i> property for the user. Only mechanism-specific secrets will be set (e.g. OTP, SCRAM, SRP)</dd> 
<dt><b>-u domain</b></dt> 
<dd>use <b>domain</b> for user domain (realm).</dd> 
<dt><b>-f file</b></dt> 
<dd>use <b>file</b> for sasldb</dd> 
<dt><b>-a appname</b></dt> 
<dd>use <b>appname</b> as application name.</dd> 
<dt><b>-v</b></dt> 
<dd>Print libsasl2 version number and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-sasldblistusers2/">sasldblistusers2</a>(8)</p>
<dl> 
<dt>rfc4422 - Simple Authentication and Security Layer (SASL)</dt> 

</dl>
