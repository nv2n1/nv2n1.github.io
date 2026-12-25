---
title: "spi_fname(3)"
name: "spi_fname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_fname/"
description: "SPI_fname – determine the column name for the specified column number"
---

<p>SPI_fname – determine the column name for the specified column number</p> <h2>SYNOPSIS</h2>
<pre><code>char * SPI_fname(TupleDesc rowdesc, int colnumber)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_fname</b> returns a copy of the column name of the specified column. (You can use <b>pfree</b> to release the copy of the name when you don't need it anymore.)</p> <h2>ARGUMENTS</h2>
<p>TupleDesc <i>rowdesc</i></p>
<p>input row description</p>
<p>int <i>colnumber</i></p>
<p>column number (count starts at 1)</p> <h2>RETURN VALUE</h2>
<p>The column name; NULL if <i>colnumber</i> is out of range. <i>SPI_result</i> set to SPI_ERROR_NOATTRIBUTE on error.</p>
