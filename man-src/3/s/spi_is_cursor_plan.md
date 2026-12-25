---
title: "spi_is_cursor_plan(3)"
name: "spi_is_cursor_plan"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_is_cursor_plan/"
description: "SPI_is_cursor_plan – return true if a statement prepared by SPI_prepare can be used with SPI_cursor_open"
---

<p>SPI_is_cursor_plan – return true if a statement prepared by <b>SPI_prepare</b> can be used with <b>SPI_cursor_open</b></p> <h2>SYNOPSIS</h2>
<pre><code>bool SPI_is_cursor_plan(SPIPlanPtr plan)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_is_cursor_plan</b> returns true if a statement prepared by <b>SPI_prepare</b> can be passed as an argument to <b>SPI_cursor_open</b>, or false if that is not the case. The criteria are that the <i>plan</i> represents one single command and that this command returns tuples to the caller; for example, <b>SELECT</b> is allowed unless it contains an INTO clause, and <b>UPDATE</b> is allowed only if it contains a RETURNING clause.</p> <h2>ARGUMENTS</h2>
<p>SPIPlanPtr <i>plan</i></p>
<p>prepared statement (returned by <b>SPI_prepare</b>)</p> <h2>RETURN VALUE</h2>
<p>true or false to indicate if the <i>plan</i> can produce a cursor or not, with <i>SPI_result</i> set to zero. If it is not possible to determine the answer (for example, if the <i>plan</i> is NULL or invalid, or if called when not connected to SPI), then <i>SPI_result</i> is set to a suitable error code and false is returned.</p>
