---
title: "Digest.BLAKE128(3)"
name: "digest-blake128"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-blake128/"
description: "Digest.BLAKE128 – BLAKE128 is the BLAKE2b hash function producing 128-bit (16-byte) digests."
---

<p>Digest.BLAKE128 – BLAKE128 is the BLAKE2b hash function producing 128-bit (16-byte) digests.</p> <h2>Module</h2>
<p>Module Digest.BLAKE128</p> <h2>Documentation</h2>
<p>Module <b>BLAKE128</b> <br/> : <b>S</b></p>

<p><b>BLAKE128</b> is the BLAKE2b hash function producing 128-bit (16-byte) digests. It is cryptographically secure. However, the small size of the digests enables brute-force attacks in <b>2{^64}</b> attempts.</p>

<p><b>Since</b> 5.2</p>

<p><i>type t</i> = <b>string</b></p>

<p>The type of digests.</p>

<p><i>val hash_length</i> : <b>int</b></p>
<p>The length of digests, in bytes.</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>
<p>Compare two digests, with the same specification as <b>compare</b> .</p>

<p><i>val equal</i> : <b>t -&gt; t -&gt; bool</b></p>
<p>Test two digests for equality.</p>

<p><i>val string</i> : <b>string -&gt; t</b></p>
<p>Return the digest of the given string.</p>

<p><i>val bytes</i> : <b>bytes -&gt; t</b></p>
<p>Return the digest of the given byte sequence.</p>

<p><i>val substring</i> : <b>string -&gt; int -&gt; int -&gt; t</b></p>

<p><b>substring s ofs len</b> returns the digest of the substring of <b>s</b> starting at index <b>ofs</b> and containing <b>len</b> characters.</p>

<p><i>val subbytes</i> : <b>bytes -&gt; int -&gt; int -&gt; t</b></p>

<p><b>subbytes s ofs len</b> returns the digest of the subsequence of <b>s</b> starting at index <b>ofs</b> and containing <b>len</b> bytes.</p>

<p><i>val channel</i> : <b>in_channel -&gt; int -&gt; t</b></p>
<p>Read characters from the channel and return their digest. See <b>Digest.channel</b> for the full specification.</p>

<p><i>val file</i> : <b>string -&gt; t</b></p>
<p>Return the digest of the file whose name is given.</p>

<p><i>val output</i> : <b>out_channel -&gt; t -&gt; unit</b></p>
<p>Write a digest on the given output channel.</p>

<p><i>val input</i> : <b>in_channel -&gt; t</b></p>
<p>Read a digest from the given input channel.</p>

<p><i>val to_hex</i> : <b>t -&gt; string</b></p>
<p>Return the printable hexadecimal representation of the given digest.</p>

<p><b>Raises Invalid_argument</b> if the length of the argument is not <b>hash_length</b> ,</p>

<p><i>val of_hex</i> : <b>string -&gt; t</b></p>
<p>Convert a hexadecimal representation back into the corresponding digest.</p>

<p><b>Raises Invalid_argument</b> if the length of the argument is not <b>2 * hash_length</b> , or if the arguments contains non-hexadecimal characters.</p>
