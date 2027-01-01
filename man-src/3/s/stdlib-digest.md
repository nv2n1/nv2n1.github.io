---
title: "Stdlib.Digest(3)"
name: "stdlib-digest"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-digest/"
description: "Stdlib.Digest – no description"
---

<p>Stdlib.Digest – no description</p> <h2>Module</h2>
<p>Module Stdlib.Digest</p> <h2>Documentation</h2>
<p>Module <b>Digest</b> <br/> : <b>(module Stdlib__Digest)</b></p>

 <h3>Basic functions</h3>
<p>The functions in this section use the MD5 hash function to produce 128-bit digests (16 bytes). MD5 is not cryptographically secure. Hence, these functions should not be used for security-sensitive applications. The BLAKE2 functions below are cryptographically secure.</p>
<p><i>type t</i> = <b>string</b></p>

<p>The type of digests: 16-byte strings.</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>
<p>The comparison function for 16-byte digests, with the same specification as <b>compare</b> and the implementation shared with <b>String.compare</b> . Along with the type <b>t</b> , this function <b>compare</b> allows the module <b>Digest</b> to be passed as argument to the functors <b>Set.Make</b> and <b>Map.Make</b> .</p>

<p><b>Since</b> 4.00</p>

<p><i>val equal</i> : <b>t -&gt; t -&gt; bool</b></p>
<p>The equal function for 16-byte digests.</p>

<p><b>Since</b> 4.03</p>

<p><i>val string</i> : <b>string -&gt; t</b></p>
<p>Return the digest of the given string.</p>

<p><i>val bytes</i> : <b>bytes -&gt; t</b></p>
<p>Return the digest of the given byte sequence.</p>

<p><b>Since</b> 4.02</p>

<p><i>val substring</i> : <b>string -&gt; int -&gt; int -&gt; t</b></p>

<p><b>Digest.substring s ofs len</b> returns the digest of the substring of <b>s</b> starting at index <b>ofs</b> and containing <b>len</b> characters.</p>

<p><i>val subbytes</i> : <b>bytes -&gt; int -&gt; int -&gt; t</b></p>

<p><b>Digest.subbytes s ofs len</b> returns the digest of the subsequence of <b>s</b> starting at index <b>ofs</b> and containing <b>len</b> bytes.</p>

<p><b>Since</b> 4.02</p>

<p><i>val channel</i> : <b>in_channel -&gt; int -&gt; t</b></p>
<p>If <b>len</b> is nonnegative, <b>Digest.channel ic len</b> reads <b>len</b> characters from channel <b>ic</b> and returns their digest, or raises <b>End_of_file</b> if end-of-file is reached before <b>len</b> characters are read. If <b>len</b> is negative, <b>Digest.channel ic len</b> reads all characters from <b>ic</b> until end-of-file is reached and return their digest.</p>

<p><i>val file</i> : <b>string -&gt; t</b></p>
<p>Return the digest of the file whose name is given.</p>

<p><i>val output</i> : <b>out_channel -&gt; t -&gt; unit</b></p>
<p>Write a digest on the given output channel.</p>

<p><i>val input</i> : <b>in_channel -&gt; t</b></p>
<p>Read a digest from the given input channel.</p>

<p><i>val to_hex</i> : <b>t -&gt; string</b></p>
<p>Return the printable hexadecimal representation of the given digest.</p>

<p><b>Raises Invalid_argument</b> if the argument is not exactly 16 bytes.</p>

<p><i>val of_hex</i> : <b>string -&gt; t</b></p>
<p>Convert a hexadecimal representation back into the corresponding digest.</p>

<p><b>Since</b> 5.2</p>

<p><b>Raises Invalid_argument</b> if the argument is not exactly 32 hexadecimal characters.</p>

<p><i>val from_hex</i> : <b>string -&gt; t</b></p>
<p>Same function as <b>Digest.of_hex</b> .</p>

<p><b>Since</b> 4.00</p>

 <h3>Generic interface</h3>
<p><i>module type S =</i> <b>sig end</b></p>

<p>The signature for a hash function that produces digests of length <b>hash_length</b> from character strings, byte arrays, and files.</p>

<p><b>Since</b> 5.2</p>

 <h3>Specific hash functions</h3>
<p><i>module BLAKE128 :</i> <b>S</b></p>

<p><b>BLAKE128</b> is the BLAKE2b hash function producing 128-bit (16-byte) digests. It is cryptographically secure. However, the small size of the digests enables brute-force attacks in <b>2{^64}</b> attempts.</p>

<p><b>Since</b> 5.2</p>

<p><i>module BLAKE256 :</i> <b>S</b></p>

<p><b>BLAKE256</b> is the BLAKE2b hash function producing 256-bit (32-byte) digests. It is cryptographically secure, and the digests are large enough to thwart brute-force attacks.</p>

<p><b>Since</b> 5.2</p>

<p><i>module BLAKE512 :</i> <b>S</b></p>

<p><b>BLAKE512</b> is the BLAKE2b hash function producing 512-bit (64-byte) digests. It is cryptographically secure, and the digests are large enough to thwart brute-force attacks.</p>

<p><b>Since</b> 5.2</p>

<p><i>module MD5 :</i> <b>S</b></p>

<p><b>MD5</b> is the MD5 hash function. It produces 128-bit (16-byte) digests and is not cryptographically secure at all. It should be used only for compatibility with earlier designs that mandate the use of MD5.</p>

<p><b>Since</b> 5.2</p>
