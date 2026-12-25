---
title: "spi_getargcount(3)"
name: "spi_getargcount"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_getargcount/"
description: "SPI_getargcount – return the number of arguments needed by a statement prepared by SPI_prepare"
---

<p>SPI_getargcount – return the number of arguments needed by a statement prepared by <b>SPI_prepare</b></p> <h2>SYNOPSIS</h2>
<pre><code>int SPI_getargcount(SPIPlanPtr plan)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_getargcount</b> returns the number of arguments needed to execute a statement prepared by <b>SPI_prepare</b>.</p> <h2>ARGUMENTS</h2>
<p>SPIPlanPtr <i>plan</i></p>
<p>prepared statement (returned by <b>SPI_prepare</b>)</p> <h2>RETURN VALUE</h2>
<p>The count of expected arguments for the <i>plan</i>. If the <i>plan</i> is NULL or invalid, <i>SPI_result</i> is set to SPI_ERROR_ARGUMENT and -1 is returned.</p>
