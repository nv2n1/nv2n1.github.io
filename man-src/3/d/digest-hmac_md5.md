---
title: "Digest::HMAC_MD5(3)"
name: "digest-hmac_md5"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-hmac_md5/"
description: "Digest::HMAC_MD5 – Keyed-Hashing for Message Authentication"
---

<p>Digest::HMAC_MD5 – Keyed-Hashing for Message Authentication</p> <h2>SYNOPSIS</h2>
<pre><code> # Functional style
 use Digest::HMAC_MD5 qw(hmac_md5 hmac_md5_hex);
 $digest = hmac_md5($data, $key);
 print hmac_md5_hex($data, $key);
 # OO style
 use Digest::HMAC_MD5;
 $hmac = Digest::HMAC_MD5-&gt;new($key);
 $hmac-&gt;add($data);
 $hmac-&gt;addfile(*FILE);
 $digest = $hmac-&gt;digest;
 $digest = $hmac-&gt;hexdigest;
 $digest = $hmac-&gt;b64digest;</code></pre><h2>DESCRIPTION</h2>
<p>This module provide HMAC-MD5 hashing.</p> <h2>SEE ALSO</h2>
<p>Digest::HMAC, Digest::MD5, Digest::HMAC_SHA1</p> <h2>MAINTAINER</h2>
<p>Andrew Rodland &lt;arodland@cpan.org&gt;</p> <h2>ORIGINAL AUTHOR</h2>
<p>Gisle Aas &lt;gisle@aas.no&gt;</p>
