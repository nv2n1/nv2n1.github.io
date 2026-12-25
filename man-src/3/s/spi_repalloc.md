---
title: "spi_repalloc(3)"
name: "spi_repalloc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_repalloc/"
description: "SPI_repalloc – reallocate memory in the upper executor context"
---

<p>SPI_repalloc – reallocate memory in the upper executor context</p> <h2>SYNOPSIS</h2>
<pre><code>void * SPI_repalloc(void * pointer, Size size)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_repalloc</b> changes the size of a memory segment previously allocated using <b>SPI_palloc</b>.</p>
<p>This function is no longer different from plain <b>repalloc</b>. It's kept just for backward compatibility of existing code.</p> <h2>ARGUMENTS</h2>
<p>void * <i>pointer</i></p>
<p>pointer to existing storage to change</p>
<p>Size <i>size</i></p>
<p>size in bytes of storage to allocate</p> <h2>RETURN VALUE</h2>
<p>pointer to new storage space of specified size with the contents copied from the existing area</p>
