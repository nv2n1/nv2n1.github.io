---
title: "Crypt::SmbHash(3)"
name: "crypt-smbhash"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-smbhash/"
description: "Crypt::SmbHash – Perl-only implementation of lanman and nt md4 hash functions, for use in Samba style smbpasswd entries"
---

<p>Crypt::SmbHash – Perl-only implementation of lanman and nt md4 hash functions, for use in Samba style smbpasswd entries</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::SmbHash;
  ntlmgen SCALAR, LMSCALAR, NTSCALAR;</code></pre><h2>DESCRIPTION</h2>
<p>This module generates Lanman and NT MD4 style password hashes, using perl-only code for portability. The module aids in the administration of Samba style systems.</p>
<p>In the Samba distribution, authentication is referred to a private smbpasswd file. Entries have similar forms to the following:</p>
<p>username:unixuid:LM:NT</p>
<p>Where LM and NT are one-way password hashes of the same password.</p>
<p>ntlmgen generates the hashes given in the first argument, and places the result in the second and third arguments.</p>
<p>Example: To generate a smbpasswd entry:</p>

<pre>   #!/usr/local/bin/perl 
   use Crypt::SmbHash;
   $username = $ARGV[0];
   $password = $ARGV[1];
   if ( !$password ) {
           print &quot;Not enough arguments\n&quot;;
           print &quot;Usage: $0 username password\n&quot;;
           exit 1;
   }
   $uid = (getpwnam($username))[2];
   my ($login,undef,$uid) = getpwnam($ARGV[0]);
   ntlmgen $password, $lm, $nt;
   printf &quot;%s:%d:%s:%s:[%-11s]:LCT-%08X\n&quot;, $login, $uid, $lm, $nt, &quot;U&quot;, time;
</pre>
<p>ntlmgen returns returns the hash values in a list context, so the alternative method of using it is:</p>

<pre>   ( $lm, $nt ) = ntlmgen $password;
</pre>
<p>The functions lmhash and nthash are used by ntlmgen to generate the hashes, and are available when requested:</p>

<pre>   use Crypt::SmbHash qw(lmhash nthash)
   $lm = lmhash($pass);
   $nt = nthash($pass);
</pre>
<p>If Encoding is available (part of perl-5.8) the $pass argument to ntlmgen, lmhash and nthash must be a perl string. In double use this:</p>

<pre>   use Crypt::SmbHash qw(ntlmgen lmhash nthash);
   use Encode;
   ( $lm, $nt ) = ntlmgen decode('iso-8859-1', $pass);
   $lm = lmhash(decode_utf8($pass), $pwenc);
   $nt = nthash(decode_utf8($pass));
</pre>
<p>The $pwenc parameter to <b>lmhash()</b> is optional and defaults to 'iso-8859-1'. It specifies the encoding to which the password is encoded before hashing.</p> <h2>MD4</h2>
<p>The algorithm used in nthash requires the md4 algorithm. This algorithm is included in this module for completeness, but because it is written in all-perl code ( rather than in C ), it's not very quick.</p>
<p>However if you have the Digest::MD4 module installed, Crypt::SmbHash will try to use that module instead, making it much faster.</p>
<p>A simple test compared calling nthash without Digest::MD4 installed, and with, this showed that using nthash on a system with Digest::MD4 installed proved to be over 90 times faster.</p> <h2>AUTHOR</h2>
<p>Ported from Samba by Benjamin Kuit &lt;lt&gt;bj@it.uts.edu.au&lt;gt&gt;.</p>
<p>Samba is Copyright(C) Andrew Tridgell 1997-1998</p>
<p>Because this module is a direct port of code within the Samba distribution, it follows the same license, that is:</p>

<pre>   This program is free software; you can redistribute it and/or modify
   it under the terms of the GNU General Public License as published by
   the Free Software Foundation; either version 2 of the License, or
   (at your option) any later version.
   This program is distributed in the hope that it will be useful,
   but WITHOUT ANY WARRANTY; without even the implied warranty of
   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
   GNU General Public License for more details.
</pre>
