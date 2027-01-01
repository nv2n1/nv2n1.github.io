---
title: "Digest::HMAC_SHA1(3)"
name: "digest-hmac_sha1"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-hmac_sha1/"
description: "Digest::HMAC_SHA1 – Keyed-Hashing for Message Authentication"
---

<p>Digest::HMAC_SHA1 – Keyed-Hashing for Message Authentication</p> <h2>SYNOPSIS</h2>
<pre><code> # Functional style
 use Digest::HMAC_SHA1 qw(hmac_sha1 hmac_sha1_hex);
 $digest = hmac_sha1($data, $key);
 print hmac_sha1_hex($data, $key);
 # OO style
 use Digest::HMAC_SHA1;
 $hmac = Digest::HMAC_SHA1-&gt;new($key);
 $hmac-&gt;add($data);
 $hmac-&gt;addfile(*FILE);
 $digest = $hmac-&gt;digest;
 $digest = $hmac-&gt;hexdigest;
 $digest = $hmac-&gt;b64digest;</code></pre><h2>DESCRIPTION</h2>
<p>This module provide HMAC-SHA-1 hashing.</p> <h2>SEE ALSO</h2>
<p>Digest::HMAC, Digest::SHA, Digest::HMAC_MD5</p> <h2>MAINTAINER</h2>
<p>Andrew Rodland &lt;arodland@cpan.org&gt;</p> <h2>ORIGINAL AUTHOR</h2>
<p>Gisle Aas &lt;gisle@aas.no&gt;</p>
