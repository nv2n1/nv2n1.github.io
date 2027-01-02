---
title: "Crypt::PasswdMD5(3)"
name: "crypt-passwdmd5"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-passwdmd5/"
description: "Crypt::PasswdMD5 – Provide interoperable MD5-based crypt() functions"
---

<p>Crypt::PasswdMD5 – Provide interoperable MD5-based crypt() functions</p> <h2>SYNOPSIS</h2>
<pre><code>        use strict;
        use warnings;
        use Crypt::PasswdMD5;
        my($password)       = 'seekrit';
        my($salt)           = 'pepperoni';
        my($unix_crypted)   = unix_md5_crypt($password, $salt);
        my($apache_crypted) = apache_md5_crypt($password, $salt);
        Or:
        use strict;
        use warnings;
        use Crypt::PasswdMD5 'random_md5_salt';
        my($length) = 7;
        my($salt_1) = random_md5_salt($length);
        my($salt_2) = random_md5_salt(); # Default to $length == 8.</code></pre><h2>DESCRIPTION</h2>
<p>apache_md5_crypt() provides a function compatible with Apache's &quot;.htpasswd&quot; files. This was contributed by Bryan Hart &lt;bryan@eai.com&gt;. This function is exported by default.</p>
<p>The unix_md5_crypt() provides a <b>crypt()</b>-compatible interface to the rather new MD5-based <b>crypt()</b> function found in modern operating systems. It's based on the implementation found on FreeBSD 2.2.[56]-RELEASE. This function is also exported by default.</p>
<p>For both functions, if a salt value is not supplied, a random salt will be generated, using the function <b>random_md5_salt()</b>. This function is not exported by default.</p> <h2>METHODS</h2> <h3>apache_md5_crypt($password, $salt)</h3>
<p>This sets a magic variable, and then passes all the calling parameters to &quot;unix_md5_crypt($password, $salt)&quot;.</p>
<p>Returns an encrypted version of the given password.</p>
<p>Basically, it's a very poor choice for anything other than password authentication.</p> <h3>random_md5_salt([$length])</h3>
<p>Here, [] indicate an optional parameter.</p>
<p>Returns a random salt of the given length.</p>
<p>The maximum length is 8.</p>
<p>If $length is omitted, it defaults to 8.</p> <h3>unix_md5_crypt($password, $salt)</h3>
<p>Returns an encrypted version of the given password.</p>
<p>Basically, it's a very poor choice for anything other than password authentication.</p> <h2>Repository</h2>
<p>&lt;https://github.com/ronsavage/Crypt-PasswdMD5.git&gt;</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;https://github.com/ronsavage/Crypt-PasswdMD5/issues&gt;</p> <h2>LICENSE, AND DISCLAIMER</h2>
<p>See the accompanying LICENSE file.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Luis E. Muñoz &lt;luismunoz@cpan.org&gt;.</p>
<p>Maintenance by Ron Savage &lt;rsavage@cpan.org&gt; as of V 1.40.</p>
