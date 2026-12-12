---
title: "snd_dma_alloc_pages_fallback(9)"
name: "snd_dma_alloc_pages_fallback"
section: "9"
letter: "s"
url: "/docs/linux/man/9-snd_dma_alloc_pages_fallback/"
description: "snd_dma_alloc_pages_fallback - allocate the buffer area according to the given type with fallback"
---

snd_dma_alloc_pages_fallback - allocate the buffer area according to the given type with fallback

<h2>Synopsis</h2>

<pre><code>int snd_dma_alloc_pages_fallback(int type, struct device *device, size_t size, struct snd_dma_buffer *dmab);</code></pre>

<h2>Arguments</h2>

<i>type</i>
<dl><dd>the DMA buffer type</dd></dl>
 

 <i>device</i>
<dl><dd>the device pointer</dd></dl>
 

 <i>size</i>
<dl><dd>the buffer size to allocate</dd></dl>
 

 <i>dmab</i>
<dl><dd>buffer allocation record to store the allocated data</dd></dl>

<h2>Description</h2>

Calls the memory-allocator function for the corresponding buffer type. When no space is left, this function reduces the size and tries to allocate again. The size actually allocated is stored in res_size argument.

<h2>Return</h2>

Zero if the buffer with the given size is allocated successfully, otherwise a negative value on error.

<h2>Copyright</h2>


