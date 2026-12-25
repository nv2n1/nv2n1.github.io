---
title: "spi_pfree(3)"
name: "spi_pfree"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_pfree/"
description: "SPI_pfree – free memory in the upper executor context"
---

<p>SPI_pfree – free memory in the upper executor context</p> <h2>SYNOPSIS</h2>
<pre><code>void SPI_pfree(void * pointer)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_pfree</b> frees memory previously allocated using <b>SPI_palloc</b> or <b>SPI_repalloc</b>.</p>
<p>This function is no longer different from plain <b>pfree</b>. It's kept just for backward compatibility of existing code.</p> <h2>ARGUMENTS</h2>
<p>void * <i>pointer</i></p>
<p>pointer to existing storage to free</p>
