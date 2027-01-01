---
title: "userdbpw(8)"
name: "userdbpw"
section: "8"
letter: "u"
url: "/docs/linux/man/8-userdbpw/"
description: "userdbpw – create an encrypted password"
---

<p>userdbpw – create an encrypted password</p> <h2>SYNOPSIS</h2>
<pre><code>userdbpw [[-md5] | [-hmac-md5] | [-hmac-sha1]] |userdb {name} set {field}</code></pre><h2>DESCRIPTION</h2>
<p><b>userdbpw</b> enables secure entry of encrypted passwords into /etc/courier/userdb.</p>
<p><b>userdbpw</b> reads a single line of text on standard input, encrypts it, and prints the encrypted result to standard output.</p>
<p>If standard input is attached to a terminal device, <b>userdbpw</b> explicitly issues a &quot;Password: &quot; prompt on standard error, and turns off echo while the password is entered.</p>
<p>The <b>-md5</b> option is available on systems that use MD5-hashed passwords (such as systems that use the current version of the PAM library for authenticating, with MD5 passwords enabled). This option creates an MD5 password hash, instead of using the traditional <b>crypt()</b> function.</p>
<p><b>-hmac-md5</b> and <b>-hmac-sha1</b> options are available only if the userdb library is installed by an application that uses a challenge/response authentication mechanism. <b>-hmac-md5</b> creates an intermediate HMAC context using the MD5 hash function. <b>-hmac-sha1</b> uses the SHA1 hash function instead. Whether either HMAC function is actually available depends on the actual application that installs the <b>userdb</b> library.</p>
<p>Note that even though the result of HMAC hashing looks like an encrypted password, it's really not. HMAC-based challenge/response authentication mechanisms require the cleartext password to be available as cleartext. Computing an intermediate HMAC context does scramble the cleartext password, however if its compromised, it WILL be possible for an attacker to successfully authenticate. Therefore, applications that use challenge/response authentication will store intermediate HMAC contexts in the &quot;pw&quot; fields in the userdb database, which will be compiled into the userdbshadow.dat database, which has group and world permissions turned off. The userdb library also requires that the cleartext userdb source for the userdb.dat and userdbshadow.dat databases is also stored with the group and world permissions turned off.</p>
<p><b>userdbpw</b> is usually used together in a pipe with <b>userdb</b>, which reads from standard input. For example:</p>
 <pre><b>userdbpw -md5 | userdb users/john set systempw</b></pre> <p>or:</p>
 <pre><b>userdbpw -hmac-md5 | userdb users/john set hmac-md5pw</b></pre> <p>These commands set the <b>systempw</b> field in the record for the user <b>john</b> in /etc/courier/userdb/users file, and the <b>hmac-md5pw</b> field. Don't forget to run <b>makeuserdb</b> for the change to take effect.</p>
<p>The following command does the same thing:</p>
 <pre><b>userdb users/john set systempw=</b><b></b><b>SECRETPASSWORD</b></pre> <p>However, this command passes the secret password as an argument to the <b>userdb</b> command, which can be viewed by anyone who happens to run <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) at the same time. Using <b>userdbpw</b> allows the secret password to be specified in a way that cannot be easily viewed by <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b></b><b>userdb</b>(8)[1], <b></b><b>makeuserdb</b>(8)[2]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>userdb</b>(8)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/userdb.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>makeuserdb</b>(8)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/makeuserdb.html</p>
