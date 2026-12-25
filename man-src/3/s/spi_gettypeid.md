---
title: "spi_gettypeid(3)"
name: "spi_gettypeid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_gettypeid/"
description: "SPI_gettypeid – return the data type OID of the specified column"
---

<p>SPI_gettypeid – return the data type OID of the specified column</p> <h2>SYNOPSIS</h2>
<pre><code>Oid SPI_gettypeid(TupleDesc rowdesc, int colnumber)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_gettypeid</b> returns the OID of the data type of the specified column.</p> <h2>ARGUMENTS</h2>
<p>TupleDesc <i>rowdesc</i></p>
<p>input row description</p>
<p>int <i>colnumber</i></p>
<p>column number (count starts at 1)</p> <h2>RETURN VALUE</h2>
<p>The OID of the data type of the specified column or InvalidOid on error. On error, <i>SPI_result</i> is set to SPI_ERROR_NOATTRIBUTE.</p>
