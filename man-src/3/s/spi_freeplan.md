---
title: "spi_freeplan(3)"
name: "spi_freeplan"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_freeplan/"
description: "SPI_freeplan – free a previously saved prepared statement"
---

<p>SPI_freeplan – free a previously saved prepared statement</p> <h2>SYNOPSIS</h2>
<pre><code>int SPI_freeplan(SPIPlanPtr plan)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_freeplan</b> releases a prepared statement previously returned by <b>SPI_prepare</b> or saved by <b>SPI_keepplan</b> or <b>SPI_saveplan</b>.</p> <h2>ARGUMENTS</h2>
<p>SPIPlanPtr <i>plan</i></p>
<p>pointer to statement to free</p> <h2>RETURN VALUE</h2>
<p>0 on success; SPI_ERROR_ARGUMENT if <i>plan</i> is NULL or invalid</p>
