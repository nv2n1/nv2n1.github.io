---
title: "spi_gettype(3)"
name: "spi_gettype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_gettype/"
description: "SPI_gettype – return the data type name of the specified column"
---

<p>SPI_gettype – return the data type name of the specified column</p> <h2>SYNOPSIS</h2>
<pre><code>char * SPI_gettype(TupleDesc rowdesc, int colnumber)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_gettype</b> returns a copy of the data type name of the specified column. (You can use <b>pfree</b> to release the copy of the name when you don't need it anymore.)</p> <h2>ARGUMENTS</h2>
<p>TupleDesc <i>rowdesc</i></p>
<p>input row description</p>
<p>int <i>colnumber</i></p>
<p>column number (count starts at 1)</p> <h2>RETURN VALUE</h2>
<p>The data type name of the specified column, or NULL on error. <i>SPI_result</i> is set to SPI_ERROR_NOATTRIBUTE on error.</p>
