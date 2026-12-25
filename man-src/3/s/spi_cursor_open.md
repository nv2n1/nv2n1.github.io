---
title: "spi_cursor_open(3)"
name: "spi_cursor_open"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_cursor_open/"
description: "SPI_cursor_open – set up a cursor using a statement created with SPI_prepare"
---

<p>SPI_cursor_open – set up a cursor using a statement created with <b>SPI_prepare</b></p> <h2>SYNOPSIS</h2>
<pre><code>Portal SPI_cursor_open(const char * name, SPIPlanPtr plan,
                       Datum * values, const char * nulls,
                       bool read_only)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_cursor_open</b> sets up a cursor (internally, a portal) that will execute a statement prepared by <b>SPI_prepare</b>. The parameters have the same meanings as the corresponding parameters to <b>SPI_execute_plan</b>.</p>
<p>Using a cursor instead of executing the statement directly has two benefits. First, the result rows can be retrieved a few at a time, avoiding memory overrun for queries that return many rows. Second, a portal can outlive the current C function (it can, in fact, live to the end of the current transaction). Returning the portal name to the C function's caller provides a way of returning a row set as result.</p>
<p>The passed-in parameter data will be copied into the cursor's portal, so it can be freed while the cursor still exists.</p>
<p>In most cases, a cursor remains until it is explicitly closed, even after the function returns. As an exception, if ephemeral named relations or transition tables are registered on the SPI connection with <b>SPI_register_relation</b> or <b>SPI_register_trigger_data</b>, all cursors are automatically closed when the function exits.</p> <h2>ARGUMENTS</h2>
<p>const char * <i>name</i></p>
<p>name for portal, or NULL to let the system select a name</p>
<p>SPIPlanPtr <i>plan</i></p>
<p>prepared statement (returned by <b>SPI_prepare</b>)</p>
<p>Datum * <i>values</i></p>
<p>An array of actual parameter values. Must have same length as the statement's number of arguments.</p>
<p>const char * <i>nulls</i></p>
<p>An array describing which parameters are null. Must have same length as the statement's number of arguments.</p><p>If <i>nulls</i> is NULL then <b>SPI_cursor_open</b> assumes that no parameters are null. Otherwise, each entry of the <i>nulls</i> array should be ' ' if the corresponding parameter value is non-null, or 'n' if the corresponding parameter value is null. (In the latter case, the actual value in the corresponding <i>values</i> entry doesn't matter.) Note that <i>nulls</i> is not a text string, just an array: it does not need a '\0' terminator.</p> <p>bool <i>read_only</i></p>
<p>true for read-only execution</p> <h2>RETURN VALUE</h2>
<p>Pointer to portal containing the cursor. Note there is no error return convention; any error will be reported via <b>elog</b>.</p>
