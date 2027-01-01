---
title: "TIFFmemory(3)"
name: "tiffmemory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffmemory/"
description: "TIFFmemory – memory management-related functions for use with TIFF files"
---

<p>TIFFmemory – memory management-related functions for use with TIFF files</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>void *_TIFFmalloc(tmsize_t size)</b></dt> 

</dl><dl> 
<dt><b>void *_TIFFrealloc(void *buffer, tmsize_t size)</b></dt> 

</dl><dl> 
<dt><b>void _TIFFfree(void *buffer)</b></dt> 

</dl><dl> 
<dt><b>void _TIFFmemset(void *s, int c, tmsize_t n)</b></dt> 

</dl><dl> 
<dt><b>void _TIFFmemcpy(void *dest, const void *src, tmsize_t n)</b></dt> 

</dl><dl> 
<dt><b>int _TIFFmemcmp(const void *s1, const void *s2, tmsize_t n)</b></dt> 

</dl><dl> 
<dt><b>void *_TIFFCheckMalloc(TIFF *tif, tmsize_t nmemb, tmsize_t elem_size, const char *what)</b></dt> 

</dl><dl> 
<dt><b>void *_TIFFCheckRealloc(TIFF *tif, void *buffer, tmsize_t nmemb, tmsize_t elem_size, const char *what)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>These routines are provided for writing portable software that uses <b>libtiff</b>; they hide any memory-management related issues, such as dealing with segmented architectures found on 16-bit machines.</p>
<p><b>_TIFFmalloc()</b> and <b>_TIFFrealloc()</b> are used to dynamically allocate and reallocate memory used by <b>libtiff</b>; such as memory passed into the I/O routines. Memory allocated through these interfaces is released back to the system using the <b>_TIFFfree()</b> routine.</p>
<p>Memory allocated through one of the above interfaces can be set to a known value using <b>_TIFFmemset()</b>, copied to another memory location using <b>_TIFFmemcpy()</b>, or compared for equality using <b>_TIFFmemcmp()</b>. These routines conform to the equivalent C routines: <b>memset()</b>, <b>memcpy()</b>, <b>memcmp()</b>, respectively.</p>
<p><b>_TIFFCheckMalloc()</b> and <b>_TIFFCheckRealloc()</b> are checking for integer overflow before calling <b>_TIFFmalloc()</b> and <b>_TIFFrealloc()</b>, respectively.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>malloc (3), memory (3), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
