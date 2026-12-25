---
title: "spi_prepare_cursor(3)"
name: "spi_prepare_cursor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_prepare_cursor/"
description: "SPI_prepare_cursor – prepare a statement, without executing it yet"
---

<p>SPI_prepare_cursor – prepare a statement, without executing it yet</p> <h2>SYNOPSIS</h2>
<pre><code>SPIPlanPtr SPI_prepare_cursor(const char * command, int nargs,
                              Oid * argtypes, int cursorOptions)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_prepare_cursor</b> is identical to <b>SPI_prepare</b>, except that it also allows specification of the planner's “cursor options” parameter. This is a bit mask having the values shown in nodes/parsenodes.h for the options field of DeclareCursorStmt. <b>SPI_prepare</b> always takes the cursor options as zero.</p>
<p>This function is now deprecated in favor of <b>SPI_prepare_extended</b>.</p> <h2>ARGUMENTS</h2>
<p>const char * <i>command</i></p>
<p>command string</p>
<p>int <i>nargs</i></p>
<p>number of input parameters ($1, $2, etc.)</p>
<p>Oid * <i>argtypes</i></p>
<p>pointer to an array containing the OIDs of the data types of the parameters</p>
<p>int <i>cursorOptions</i></p>
<p>integer bit mask of cursor options; zero produces default behavior</p> <h2>RETURN VALUE</h2>
<p><b>SPI_prepare_cursor</b> has the same return conventions as <b>SPI_prepare</b>.</p> <h2>NOTES</h2>
<p>Useful bits to set in <i>cursorOptions</i> include CURSOR_OPT_SCROLL, CURSOR_OPT_NO_SCROLL, CURSOR_OPT_FAST_PLAN, CURSOR_OPT_GENERIC_PLAN, and CURSOR_OPT_CUSTOM_PLAN. Note in particular that CURSOR_OPT_HOLD is ignored.</p>
