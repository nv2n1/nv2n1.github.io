---
title: "spi_cursor_open_with_paramlist(3)"
name: "spi_cursor_open_with_paramlist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_cursor_open_with_paramlist/"
description: "SPI_cursor_open_with_paramlist – set up a cursor using parameters"
---

<p>SPI_cursor_open_with_paramlist – set up a cursor using parameters</p> <h2>SYNOPSIS</h2>
<pre><code>Portal SPI_cursor_open_with_paramlist(const char *name,
                                      SPIPlanPtr plan,
                                      ParamListInfo params,
                                      bool read_only)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_cursor_open_with_paramlist</b> sets up a cursor (internally, a portal) that will execute a statement prepared by <b>SPI_prepare</b>. This function is equivalent to <b>SPI_cursor_open</b> except that information about the parameter values to be passed to the query is presented differently. The ParamListInfo representation can be convenient for passing down values that are already available in that format. It also supports use of dynamic parameter sets via hook functions specified in ParamListInfo.</p>
<p>The passed-in parameter data will be copied into the cursor's portal, so it can be freed while the cursor still exists.</p> <h2>ARGUMENTS</h2>
<p>const char * <i>name</i></p>
<p>name for portal, or NULL to let the system select a name</p>
<p>SPIPlanPtr <i>plan</i></p>
<p>prepared statement (returned by <b>SPI_prepare</b>)</p>
<p>ParamListInfo <i>params</i></p>
<p>data structure containing parameter types and values; NULL if none</p>
<p>bool <i>read_only</i></p>
<p>true for read-only execution</p> <h2>RETURN VALUE</h2>
<p>Pointer to portal containing the cursor. Note there is no error return convention; any error will be reported via <b>elog</b>.</p>
