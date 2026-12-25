---
title: "spi_execute_plan(3)"
name: "spi_execute_plan"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_execute_plan/"
description: "SPI_execute_plan – execute a statement prepared by SPI_prepare"
---

<p>SPI_execute_plan – execute a statement prepared by <b>SPI_prepare</b></p> <h2>SYNOPSIS</h2>
<pre><code>int SPI_execute_plan(SPIPlanPtr plan, Datum * values, const char * nulls,
                     bool read_only, long count)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_execute_plan</b> executes a statement prepared by <b>SPI_prepare</b> or one of its siblings. <i>read_only</i> and <i>count</i> have the same interpretation as in <b>SPI_execute</b>.</p> <h2>ARGUMENTS</h2>
<p>SPIPlanPtr <i>plan</i></p>
<p>prepared statement (returned by <b>SPI_prepare</b>)</p>
<p>Datum * <i>values</i></p>
<p>An array of actual parameter values. Must have same length as the statement's number of arguments.</p>
<p>const char * <i>nulls</i></p>
<p>An array describing which parameters are null. Must have same length as the statement's number of arguments.</p><p>If <i>nulls</i> is NULL then <b>SPI_execute_plan</b> assumes that no parameters are null. Otherwise, each entry of the <i>nulls</i> array should be ' ' if the corresponding parameter value is non-null, or 'n' if the corresponding parameter value is null. (In the latter case, the actual value in the corresponding <i>values</i> entry doesn't matter.) Note that <i>nulls</i> is not a text string, just an array: it does not need a '\0' terminator.</p> <p>bool <i>read_only</i></p>
<p>true for read-only execution</p>
<p>long <i>count</i></p>
<p>maximum number of rows to return, or 0 for no limit</p> <h2>RETURN VALUE</h2>
<p>The return value is the same as for <b>SPI_execute</b>, with the following additional possible error (negative) results:</p>
<p>SPI_ERROR_ARGUMENT</p>
<p>if <i>plan</i> is NULL or invalid, or <i>count</i> is less than 0</p>
<p>SPI_ERROR_PARAM</p>
<p>if <i>values</i> is NULL and <i>plan</i> was prepared with some parameters</p>
<p><i>SPI_processed</i> and <i>SPI_tuptable</i> are set as in <b>SPI_execute</b> if successful.</p>
