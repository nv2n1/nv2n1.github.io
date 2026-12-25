---
title: "spi_keepplan(3)"
name: "spi_keepplan"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_keepplan/"
description: "SPI_keepplan – save a prepared statement"
---

<p>SPI_keepplan – save a prepared statement</p> <h2>SYNOPSIS</h2>
<pre><code>int SPI_keepplan(SPIPlanPtr plan)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_keepplan</b> saves a passed statement (prepared by <b>SPI_prepare</b>) so that it will not be freed by <b>SPI_finish</b> nor by the transaction manager. This gives you the ability to reuse prepared statements in the subsequent invocations of your C function in the current session.</p> <h2>ARGUMENTS</h2>
<p>SPIPlanPtr <i>plan</i></p>
<p>the prepared statement to be saved</p> <h2>RETURN VALUE</h2>
<p>0 on success; SPI_ERROR_ARGUMENT if <i>plan</i> is NULL or invalid</p> <h2>NOTES</h2>
<p>The passed-in statement is relocated to permanent storage by means of pointer adjustment (no data copying is required). If you later wish to delete it, use <b>SPI_freeplan</b> on it.</p>
