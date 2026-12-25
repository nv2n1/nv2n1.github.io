---
title: "spi_copytuple(3)"
name: "spi_copytuple"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_copytuple/"
description: "SPI_copytuple – make a copy of a row in the upper executor context"
---

<p>SPI_copytuple – make a copy of a row in the upper executor context</p> <h2>SYNOPSIS</h2>
<pre><code>HeapTuple SPI_copytuple(HeapTuple row)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_copytuple</b> makes a copy of a row in the upper executor context. This is normally used to return a modified row from a trigger. In a function declared to return a composite type, use <b>SPI_returntuple</b> instead.</p>
<p>This function can only be used while connected to SPI. Otherwise, it returns NULL and sets <i>SPI_result</i> to SPI_ERROR_UNCONNECTED.</p> <h2>ARGUMENTS</h2>
<p>HeapTuple <i>row</i></p>
<p>row to be copied</p> <h2>RETURN VALUE</h2>
<p>the copied row, or NULL on error (see <i>SPI_result</i> for an error indication)</p>
