---
title: "spi_execp(3)"
name: "spi_execp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_execp/"
description: "SPI_execp – execute a statement in read/write mode"
---

<p>SPI_execp – execute a statement in read/write mode</p> <h2>SYNOPSIS</h2>
<pre><code>int SPI_execp(SPIPlanPtr plan, Datum * values, const char * nulls, long count)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_execp</b> is the same as <b>SPI_execute_plan</b>, with the latter's <i>read_only</i> parameter always taken as false.</p> <h2>ARGUMENTS</h2>
<p>SPIPlanPtr <i>plan</i></p>
<p>prepared statement (returned by <b>SPI_prepare</b>)</p>
<p>Datum * <i>values</i></p>
<p>An array of actual parameter values. Must have same length as the statement's number of arguments.</p>
<p>const char * <i>nulls</i></p>
<p>An array describing which parameters are null. Must have same length as the statement's number of arguments.</p><p>If <i>nulls</i> is NULL then <b>SPI_execp</b> assumes that no parameters are null. Otherwise, each entry of the <i>nulls</i> array should be ' ' if the corresponding parameter value is non-null, or 'n' if the corresponding parameter value is null. (In the latter case, the actual value in the corresponding <i>values</i> entry doesn't matter.) Note that <i>nulls</i> is not a text string, just an array: it does not need a '\0' terminator.</p> <p>long <i>count</i></p>
<p>maximum number of rows to return, or 0 for no limit</p> <h2>RETURN VALUE</h2>
<p>See <b>SPI_execute_plan</b>.</p>
<p><i>SPI_processed</i> and <i>SPI_tuptable</i> are set as in <b>SPI_execute</b> if successful.</p>
