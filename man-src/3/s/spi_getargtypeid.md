---
title: "spi_getargtypeid(3)"
name: "spi_getargtypeid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_getargtypeid/"
description: "SPI_getargtypeid – return the data type OID for an argument of a statement prepared by SPI_prepare"
---

<p>SPI_getargtypeid – return the data type OID for an argument of a statement prepared by <b>SPI_prepare</b></p> <h2>SYNOPSIS</h2>
<pre><code>Oid SPI_getargtypeid(SPIPlanPtr plan, int argIndex)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_getargtypeid</b> returns the OID representing the type for the <i>argIndex</i>'th argument of a statement prepared by <b>SPI_prepare</b>. First argument is at index zero.</p> <h2>ARGUMENTS</h2>
<p>SPIPlanPtr <i>plan</i></p>
<p>prepared statement (returned by <b>SPI_prepare</b>)</p>
<p>int <i>argIndex</i></p>
<p>zero based index of the argument</p> <h2>RETURN VALUE</h2>
<p>The type OID of the argument at the given index. If the <i>plan</i> is NULL or invalid, or <i>argIndex</i> is less than 0 or not less than the number of arguments declared for the <i>plan</i>, <i>SPI_result</i> is set to SPI_ERROR_ARGUMENT and InvalidOid is returned.</p>
