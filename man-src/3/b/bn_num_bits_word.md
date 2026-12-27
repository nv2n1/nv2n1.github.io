---
title: "BN_num_bits_word(3)"
name: "bn_num_bits_word"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_num_bits_word/"
description: "BN_num_bits, BN_num_bytes, BN_num_bits_word – get BIGNUM size"
---

<p>BN_num_bits, BN_num_bytes, BN_num_bits_word – get BIGNUM size</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 int BN_num_bytes(const BIGNUM *a);
 int BN_num_bits(const BIGNUM *a);
 int BN_num_bits_word(BN_ULONG w);</code></pre><h2>DESCRIPTION</h2>
<p><b>BN_num_bytes()</b> returns the size of a <b>BIGNUM</b> in bytes.</p>
<p><b>BN_num_bits_word()</b> returns the number of significant bits in a word. If we take 0x00000432 as an example, it returns 11, not 16, not 32. Basically, except for a zero, it returns <i>floor(log2(w))+1</i>.</p>
<p><b>BN_num_bits()</b> returns the number of significant bits in a <b>BIGNUM</b>, following the same principle as <b>BN_num_bits_word()</b>.</p>
<p><b>BN_num_bytes()</b> is a macro.</p> <h2>RETURN VALUES</h2>
<p>The size.</p> <h2>NOTES</h2>
<p>Some have tried using <b>BN_num_bits()</b> on individual numbers in RSA keys, DH keys and DSA keys, and found that they don't always come up with the number of bits they expected (something like 512, 1024, 2048, ...). This is because generating a number with some specific number of bits doesn't always set the highest bits, thereby making the number of <i>significant</i> bits a little lower. If you want to know the &quot;key size&quot; of such a key, either use functions like <b>RSA_size()</b>, <b>DH_size()</b> and <b>DSA_size()</b>, or use <b>BN_num_bytes()</b> and multiply with 8 (although there's no real guarantee that will match the &quot;key size&quot;, just a lot more probability).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dh_size/">DH_size</a></b>(3), <b>DSA_size</b>(3), <b>RSA_size</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
