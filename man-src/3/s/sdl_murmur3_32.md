---
title: "SDL_murmur3_32(3)"
name: "sdl_murmur3_32"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_murmur3_32/"
description: "SDL_murmur3_32 – Calculate a 32-bit MurmurHash3 value for a block of data."
---

<p>SDL_murmur3_32 – Calculate a 32-bit MurmurHash3 value for a block of data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
Uint32 SDL_murmur3_32(const void *data, size_t len, Uint32 seed);</code></pre><h2>DESCRIPTION</h2>
<p>https://en.wikipedia.org/wiki/MurmurHash</p>
<p>A seed may be specified, which changes the final results consistently, but this does not work like <b>SDL_crc16</b> and <b>SDL_crc32</b>: you can't feed a previous result from this function back into itself as the next seed value to calculate a hash in chunks; it won't produce the same hash as it would if the same data was provided in a single call.</p>
<p>If you aren't sure what to provide for a seed, zero is fine. Murmur3 is not cryptographically secure, so it shouldn't be used for hashing top-secret data.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>the data to be hashed.</dd> 
<dt><i>len</i></dt> 
<dd>the size of data, in bytes.</dd> 
<dt><i>seed</i></dt> 
<dd>a value that alters the final hash value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a Murmur3 32-bit hash value.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
