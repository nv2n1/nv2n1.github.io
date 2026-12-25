---
title: "spi_cursor_fetch(3)"
name: "spi_cursor_fetch"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_cursor_fetch/"
description: "SPI_cursor_fetch – fetch some rows from a cursor"
---

<p>SPI_cursor_fetch – fetch some rows from a cursor</p> <h2>SYNOPSIS</h2>
<pre><code>void SPI_cursor_fetch(Portal portal, bool forward, long count)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_cursor_fetch</b> fetches some rows from a cursor. This is equivalent to a subset of the SQL command <b>FETCH</b> (see <b>SPI_scroll_cursor_fetch</b> for more functionality).</p> <h2>ARGUMENTS</h2>
<p>Portal <i>portal</i></p>
<p>portal containing the cursor</p>
<p>bool <i>forward</i></p>
<p>true for fetch forward, false for fetch backward</p>
<p>long <i>count</i></p>
<p>maximum number of rows to fetch</p> <h2>RETURN VALUE</h2>
<p><i>SPI_processed</i> and <i>SPI_tuptable</i> are set as in <b>SPI_execute</b> if successful.</p> <h2>NOTES</h2>
<p>Fetching backward may fail if the cursor's plan was not created with the CURSOR_OPT_SCROLL option.</p>
