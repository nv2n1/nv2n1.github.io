---
title: "spi_cursor_close(3)"
name: "spi_cursor_close"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_cursor_close/"
description: "SPI_cursor_close – close a cursor"
---

<p>SPI_cursor_close – close a cursor</p> <h2>SYNOPSIS</h2>
<pre><code>void SPI_cursor_close(Portal portal)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_cursor_close</b> closes a previously created cursor and releases its portal storage.</p>
<p>All open cursors are closed automatically at the end of a transaction. <b>SPI_cursor_close</b> need only be invoked if it is desirable to release resources sooner.</p> <h2>ARGUMENTS</h2>
<p>Portal <i>portal</i></p>
<p>portal containing the cursor</p>
