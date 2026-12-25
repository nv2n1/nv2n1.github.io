---
title: "spi_palloc(3)"
name: "spi_palloc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_palloc/"
description: "SPI_palloc – allocate memory in the upper executor context"
---

<p>SPI_palloc – allocate memory in the upper executor context</p> <h2>SYNOPSIS</h2>
<pre><code>void * SPI_palloc(Size size)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_palloc</b> allocates memory in the upper executor context.</p>
<p>This function can only be used while connected to SPI. Otherwise, it throws an error.</p> <h2>ARGUMENTS</h2>
<p>Size <i>size</i></p>
<p>size in bytes of storage to allocate</p> <h2>RETURN VALUE</h2>
<p>pointer to new storage space of the specified size</p>
