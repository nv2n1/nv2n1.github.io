---
title: "spi_scroll_cursor_fetch(3)"
name: "spi_scroll_cursor_fetch"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_scroll_cursor_fetch/"
description: "SPI_scroll_cursor_fetch – fetch some rows from a cursor"
---

<p>SPI_scroll_cursor_fetch – fetch some rows from a cursor</p> <h2>SYNOPSIS</h2>
<pre><code>void SPI_scroll_cursor_fetch(Portal portal, FetchDirection direction,
                             long count)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_scroll_cursor_fetch</b> fetches some rows from a cursor. This is equivalent to the SQL command <b>FETCH</b>.</p> <h2>ARGUMENTS</h2>
<p>Portal <i>portal</i></p>
<p>portal containing the cursor</p>
<p>FetchDirection <i>direction</i></p>
<p>one of FETCH_FORWARD, FETCH_BACKWARD, FETCH_ABSOLUTE or FETCH_RELATIVE</p>
<p>long <i>count</i></p>
<p>number of rows to fetch for FETCH_FORWARD or FETCH_BACKWARD; absolute row number to fetch for FETCH_ABSOLUTE; or relative row number to fetch for FETCH_RELATIVE</p> <h2>RETURN VALUE</h2>
<p><i>SPI_processed</i> and <i>SPI_tuptable</i> are set as in <b>SPI_execute</b> if successful.</p> <h2>NOTES</h2>
<p>See the SQL <b><a href="/docs/linux/man/7-fetch/">FETCH</a></b>(7) command for details of the interpretation of the <i>direction</i> and <i>count</i> parameters.</p>
<p>Direction values other than FETCH_FORWARD may fail if the cursor's plan was not created with the CURSOR_OPT_SCROLL option.</p>
