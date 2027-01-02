---
title: "authpasswd(1)"
name: "authpasswd"
section: "1"
letter: "a"
url: "/docs/linux/man/1-authpasswd/"
description: "authpasswd – Generate login passwords"
---

<p>authpasswd – Generate login passwords</p> <h2>SYNOPSIS</h2>
<pre><code>authpasswd [method]</code></pre><h2>DESCRIPTION</h2>
<p><b>authpasswd</b> is a helper utility that generates encrypted passwords for the Courier authentication library. The Courier authentication library is capable of using several different encryption methods for storing passwords. <b>authpasswd</b> issues a password prompt. Enter the same password twice (for verification purposes). <b>authpasswd</b> computes and prints the encrypted password. The encrypted password can be inserted verbatim into the appropriate account record that's processed by the authentication library's authmysql, authpgsql, authsqlite, or authldap module.</p>
<p><i>method</i> may be set to one of the following literals:</p>
<p>crypt</p>
<p>Use the traditional DES-based encrypted password.</p>
<p>md5</p>
<p>Compute a base64-encoded MD5 password hash.</p>
<p>md5raw</p>
<p>Compute a hexadecimal-encoded MD5 password hash.</p>
<p>sha1</p>
<p>Compute a SHA1 password hash.</p>
<p>ssha</p>
<p>Compute a salted SHA1 password hash.</p>
<p>sha256</p>
<p>Compute a SHA256 password hash.</p>
<p>If not specified, <i>method</i> defaults to the modified-MD5 password encryption algorithm that's used in Linux (note that this is different from the “md5” password hash method).</p>
