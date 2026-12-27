---
title: "SDL_crc32(3)"
name: "sdl_crc32"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_crc32/"
description: "SDL_crc32 – Calculate a CRC-32 value."
---

<p>SDL_crc32 – Calculate a CRC-32 value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
Uint32 SDL_crc32(Uint32 crc, const void *data, size_t len);</code></pre><h2>DESCRIPTION</h2>
<p>https://en.wikipedia.org/wiki/Cyclic_redundancy_check</p>
<p>This function can be called multiple times, to stream data to be checksummed in blocks. Each call must provide the previous CRC-32 return value to be updated with the next block. The first call to this function for a set of blocks should pass in a zero CRC value.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>crc</i></dt> 
<dd>the current checksum for this data set, or 0 for a new data set.</dd> 
<dt><i>data</i></dt> 
<dd>a new block of data to add to the checksum.</dd> 
<dt><i>len</i></dt> 
<dd>the size, in bytes, of the new block of data.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a CRC-32 checksum value of all blocks in the data set.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
