---
title: "IM::MD5(3)"
name: "im-md5"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-md5/"
description: "IM::MD5 – MD5 message-digesting"
---

<p>IM::MD5 – MD5 message-digesting</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::MD5;
 $digest = &amp;md5_str($text);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>IM::MD5</i> module handles MD5 message-digest algorithm.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>EXAMPLES</h2>
<pre> &amp;md5_str(&quot;&quot;) returns d41d8cd98f00b204e9800998ecf8427e.
 &amp;md5_str(&quot;a&quot;) returns 0cc175b9c0f1b6a831c399e269772661.
 &amp;md5_str(&quot;abc&quot;) returns 900150983cd24fb0d6963f7d28e17f72.
 &amp;md5_str(&quot;message digest&quot;) returns f96b697d7cb7938d525a2f31aaf161d0.
 &amp;md5_str(&quot;abcdefghijklmnopqrstuvwxyz&quot;) returns c3fcd3d76192e4007dfb496cca67e13b.
 &amp;md5_str(&quot;ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789&quot;) returns d174ab98d277d9f5a5611c2c9f419d9f.
 &amp;md5_str(&quot;12345678901234567890123456789012345678901234567890123456789012345678901234567890&quot;) returns 57edf4a22be3c955ac49da2e2107b67a.
 % perl -MIM::MD5 -e 'IM::MD5::MD5_TEST()'
</pre> <h2>COPYRIGHT</h2>
<p>This modules is derived from md5.pl copyrighted by NAKAMURA, Motonori &lt;motonori@econ.kyoto-u.ac.jp&gt;. It is converted to Perl4 from C version derived from the RSA Data Security, Inc. MD5 Message-Digest Algorithm.</p>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
