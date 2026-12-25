---
title: "spi_returntuple(3)"
name: "spi_returntuple"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_returntuple/"
description: "SPI_returntuple – prepare to return a tuple as a Datum"
---

<p>SPI_returntuple – prepare to return a tuple as a Datum</p> <h2>SYNOPSIS</h2>
<pre><code>HeapTupleHeader SPI_returntuple(HeapTuple row, TupleDesc rowdesc)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_returntuple</b> makes a copy of a row in the upper executor context, returning it in the form of a row type Datum. The returned pointer need only be converted to Datum via <b>PointerGetDatum</b> before returning.</p>
<p>This function can only be used while connected to SPI. Otherwise, it returns NULL and sets <i>SPI_result</i> to SPI_ERROR_UNCONNECTED.</p>
<p>Note that this should be used for functions that are declared to return composite types. It is not used for triggers; use <b>SPI_copytuple</b> for returning a modified row in a trigger.</p> <h2>ARGUMENTS</h2>
<p>HeapTuple <i>row</i></p>
<p>row to be copied</p>
<p>TupleDesc <i>rowdesc</i></p>
<p>descriptor for row (pass the same descriptor each time for most effective caching)</p> <h2>RETURN VALUE</h2>
<p>HeapTupleHeader pointing to copied row, or NULL on error (see <i>SPI_result</i> for an error indication)</p>
