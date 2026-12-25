---
title: "spi_getvalue(3)"
name: "spi_getvalue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_getvalue/"
description: "SPI_getvalue – return the string value of the specified column"
---

<p>SPI_getvalue – return the string value of the specified column</p> <h2>SYNOPSIS</h2>
<pre><code>char * SPI_getvalue(HeapTuple row, TupleDesc rowdesc, int colnumber)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_getvalue</b> returns the string representation of the value of the specified column.</p>
<p>The result is returned in memory allocated using <b>palloc</b>. (You can use <b>pfree</b> to release the memory when you don't need it anymore.)</p> <h2>ARGUMENTS</h2>
<p>HeapTuple <i>row</i></p>
<p>input row to be examined</p>
<p>TupleDesc <i>rowdesc</i></p>
<p>input row description</p>
<p>int <i>colnumber</i></p>
<p>column number (count starts at 1)</p> <h2>RETURN VALUE</h2>
<p>Column value, or NULL if the column is null, <i>colnumber</i> is out of range (<i>SPI_result</i> is set to SPI_ERROR_NOATTRIBUTE), or no output function is available (<i>SPI_result</i> is set to SPI_ERROR_NOOUTFUNC).</p>
