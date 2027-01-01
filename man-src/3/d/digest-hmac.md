---
title: "Digest::HMAC(3)"
name: "digest-hmac"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-hmac/"
description: "Digest::HMAC – Keyed-Hashing for Message Authentication"
---

<p>Digest::HMAC – Keyed-Hashing for Message Authentication</p> <h2>SYNOPSIS</h2>
<pre><code> # Functional style
 use Digest::HMAC qw(hmac hmac_hex);
 $digest = hmac($data, $key, \&amp;myhash);
 print hmac_hex($data, $key, \&amp;myhash);
 # OO style
 use Digest::HMAC;
 $hmac = Digest::HMAC-&gt;new($key, "Digest::MyHash");
 $hmac-&gt;add($data);
 $hmac-&gt;addfile(*FILE);
 $digest = $hmac-&gt;digest;
 $digest = $hmac-&gt;hexdigest;
 $digest = $hmac-&gt;b64digest;</code></pre><h2>DESCRIPTION</h2>
<p>HMAC is used for message integrity checks between two parties that share a secret key, and works in combination with some other Digest algorithm, usually MD5 or SHA-1. The HMAC mechanism is described in RFC 2104.</p>
<p>HMAC follow the common &quot;Digest::&quot; interface, but the constructor takes the secret key and the name of some other simple &quot;Digest::&quot; as argument.</p>
<p>The <b>hmac()</b> and <b>hmac_hex()</b> functions and the Digest::HMAC-&gt;<b>new()</b> constructor takes an optional $blocksize argument as well. The HMAC algorithm assumes the digester to hash by iterating a basic compression function on blocks of data and the $blocksize should match the byte-length of such blocks.</p>
<p>The default $blocksize is 64 which is suitable for the MD5 and SHA-1 digest functions. For stronger algorithms the blocksize probably needs to be increased.</p> <h2>SEE ALSO</h2>
<p>Digest::HMAC_MD5, Digest::HMAC_SHA1</p>
<p>RFC 2104</p> <h2>MAINTAINER</h2>
<p>Andrew Rodland &lt;arodland@cpan.org&gt;</p> <h2>ORIGINAL AUTHORS</h2>
<p>Graham Barr &lt;gbarr@ti.com&gt;, Gisle Aas &lt;gisle@aas.no&gt;</p>
