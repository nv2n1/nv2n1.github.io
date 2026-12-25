---
title: "spi_cursor_open_with_args(3)"
name: "spi_cursor_open_with_args"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_cursor_open_with_args/"
description: "SPI_cursor_open_with_args – set up a cursor using a query and parameters"
---

<p>SPI_cursor_open_with_args – set up a cursor using a query and parameters</p> <h2>SYNOPSIS</h2>
<pre><code>Portal SPI_cursor_open_with_args(const char *name,
                                 const char *command,
                                 int nargs, Oid *argtypes,
                                 Datum *values, const char *nulls,
                                 bool read_only, int cursorOptions)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_cursor_open_with_args</b> sets up a cursor (internally, a portal) that will execute the specified query. Most of the parameters have the same meanings as the corresponding parameters to <b>SPI_prepare_cursor</b> and <b>SPI_cursor_open</b>.</p>
<p>For one-time query execution, this function should be preferred over <b>SPI_prepare_cursor</b> followed by <b>SPI_cursor_open</b>. If the same command is to be executed with many different parameters, either method might be faster, depending on the cost of re-planning versus the benefit of custom plans.</p>
<p>The passed-in parameter data will be copied into the cursor's portal, so it can be freed while the cursor still exists.</p>
<p>This function is now deprecated in favor of <b>SPI_cursor_parse_open</b>, which provides equivalent functionality using a more modern API for handling query parameters.</p> <h2>ARGUMENTS</h2>
<p>const char * <i>name</i></p>
<p>name for portal, or NULL to let the system select a name</p>
<p>const char * <i>command</i></p>
<p>command string</p>
<p>int <i>nargs</i></p>
<p>number of input parameters ($1, $2, etc.)</p>
<p>Oid * <i>argtypes</i></p>
<p>an array of length <i>nargs</i>, containing the OIDs of the data types of the parameters</p>
<p>Datum * <i>values</i></p>
<p>an array of length <i>nargs</i>, containing the actual parameter values</p>
<p>const char * <i>nulls</i></p>
<p>an array of length <i>nargs</i>, describing which parameters are null</p><p>If <i>nulls</i> is NULL then <b>SPI_cursor_open_with_args</b> assumes that no parameters are null. Otherwise, each entry of the <i>nulls</i> array should be ' ' if the corresponding parameter value is non-null, or 'n' if the corresponding parameter value is null. (In the latter case, the actual value in the corresponding <i>values</i> entry doesn't matter.) Note that <i>nulls</i> is not a text string, just an array: it does not need a '\0' terminator.</p> <p>bool <i>read_only</i></p>
<p>true for read-only execution</p>
<p>int <i>cursorOptions</i></p>
<p>integer bit mask of cursor options; zero produces default behavior</p> <h2>RETURN VALUE</h2>
<p>Pointer to portal containing the cursor. Note there is no error return convention; any error will be reported via <b>elog</b>.</p>
