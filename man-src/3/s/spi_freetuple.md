---
title: "spi_freetuple(3)"
name: "spi_freetuple"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_freetuple/"
description: "SPI_freetuple – free a row allocated in the upper executor context"
---

<p>SPI_freetuple – free a row allocated in the upper executor context</p> <h2>SYNOPSIS</h2>
<pre><code>void SPI_freetuple(HeapTuple row)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_freetuple</b> frees a row previously allocated in the upper executor context.</p>
<p>This function is no longer different from plain <b>heap_freetuple</b>. It's kept just for backward compatibility of existing code.</p> <h2>ARGUMENTS</h2>
<p>HeapTuple <i>row</i></p>
<p>row to free</p>
