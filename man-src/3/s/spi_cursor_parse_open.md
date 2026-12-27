---
title: "SPI_cursor_parse_open(3)"
name: "spi_cursor_parse_open"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_cursor_parse_open/"
description: "SPI_cursor_parse_open – set up a cursor using a query string and parameters"
---

<p>SPI_cursor_parse_open – set up a cursor using a query string and parameters</p> <h2>SYNOPSIS</h2>
<pre><code>Portal SPI_cursor_parse_open(const char *name,
                             const char *command,
                             const SPIParseOpenOptions * options)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_cursor_parse_open</b> sets up a cursor (internally, a portal) that will execute the specified query string. This is comparable to <b>SPI_prepare_cursor</b> followed by <b>SPI_cursor_open_with_paramlist</b>, except that parameter references within the query string are handled entirely by supplying a ParamListInfo object.</p>
<p>For one-time query execution, this function should be preferred over <b>SPI_prepare_cursor</b> followed by <b>SPI_cursor_open_with_paramlist</b>. If the same command is to be executed with many different parameters, either method might be faster, depending on the cost of re-planning versus the benefit of custom plans.</p>
<p>The <i>options-&gt;params</i> object should normally mark each parameter with the PARAM_FLAG_CONST flag, since a one-shot plan is always used for the query.</p>
<p>The passed-in parameter data will be copied into the cursor's portal, so it can be freed while the cursor still exists.</p> <h2>ARGUMENTS</h2>
<p>const char * <i>name</i></p>
<p>name for portal, or NULL to let the system select a name</p>
<p>const char * <i>command</i></p>
<p>command string</p>
<p>const SPIParseOpenOptions * <i>options</i></p>
<p>struct containing optional arguments</p>
<p>Callers should always zero out the entire <i>options</i> struct, then fill whichever fields they want to set. This ensures forward compatibility of code, since any fields that are added to the struct in future will be defined to behave backwards-compatibly if they are zero. The currently available <i>options</i> fields are:</p>
<p>ParamListInfo <i>params</i></p>
<p>data structure containing query parameter types and values; NULL if none</p>
<p>int <i>cursorOptions</i></p>
<p>integer bit mask of cursor options; zero produces default behavior</p>
<p>bool <i>read_only</i></p>
<p>true for read-only execution</p> <h2>RETURN VALUE</h2>
<p>Pointer to portal containing the cursor. Note there is no error return convention; any error will be reported via <b>elog</b>.</p>
