---
title: "spi_cursor_move(3)"
name: "spi_cursor_move"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_cursor_move/"
description: "SPI_cursor_move – move a cursor"
---

<p>SPI_cursor_move – move a cursor</p> <h2>SYNOPSIS</h2>
<pre><code>void SPI_cursor_move(Portal portal, bool forward, long count)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_cursor_move</b> skips over some number of rows in a cursor. This is equivalent to a subset of the SQL command <b>MOVE</b> (see <b>SPI_scroll_cursor_move</b> for more functionality).</p> <h2>ARGUMENTS</h2>
<p>Portal <i>portal</i></p>
<p>portal containing the cursor</p>
<p>bool <i>forward</i></p>
<p>true for move forward, false for move backward</p>
<p>long <i>count</i></p>
<p>maximum number of rows to move</p> <h2>NOTES</h2>
<p>Moving backward may fail if the cursor's plan was not created with the CURSOR_OPT_SCROLL option.</p>
