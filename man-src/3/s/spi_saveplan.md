---
title: "spi_saveplan(3)"
name: "spi_saveplan"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_saveplan/"
description: "SPI_saveplan – save a prepared statement"
---

<p>SPI_saveplan – save a prepared statement</p> <h2>SYNOPSIS</h2>
<pre><code>SPIPlanPtr SPI_saveplan(SPIPlanPtr plan)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_saveplan</b> copies a passed statement (prepared by <b>SPI_prepare</b>) into memory that will not be freed by <b>SPI_finish</b> nor by the transaction manager, and returns a pointer to the copied statement. This gives you the ability to reuse prepared statements in the subsequent invocations of your C function in the current session.</p> <h2>ARGUMENTS</h2>
<p>SPIPlanPtr <i>plan</i></p>
<p>the prepared statement to be saved</p> <h2>RETURN VALUE</h2>
<p>Pointer to the copied statement; or NULL if unsuccessful. On error, <i>SPI_result</i> is set thus:</p>
<p>SPI_ERROR_ARGUMENT</p>
<p>if <i>plan</i> is NULL or invalid</p>
<p>SPI_ERROR_UNCONNECTED</p>
<p>if called from an unconnected C function</p> <h2>NOTES</h2>
<p>The originally passed-in statement is not freed, so you might wish to do <b>SPI_freeplan</b> on it to avoid leaking memory until <b>SPI_finish</b>.</p>
<p>In most cases, <b>SPI_keepplan</b> is preferred to this function, since it accomplishes largely the same result without needing to physically copy the prepared statement's data structures.</p>
