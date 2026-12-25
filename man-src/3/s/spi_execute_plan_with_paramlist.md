---
title: "spi_execute_plan_with_paramlist(3)"
name: "spi_execute_plan_with_paramlist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_execute_plan_with_paramlist/"
description: "SPI_execute_plan_with_paramlist – execute a statement prepared by SPI_prepare"
---

<p>SPI_execute_plan_with_paramlist – execute a statement prepared by <b>SPI_prepare</b></p> <h2>SYNOPSIS</h2>
<pre><code>int SPI_execute_plan_with_paramlist(SPIPlanPtr plan,
                                    ParamListInfo params,
                                    bool read_only,
                                    long count)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_execute_plan_with_paramlist</b> executes a statement prepared by <b>SPI_prepare</b>. This function is equivalent to <b>SPI_execute_plan</b> except that information about the parameter values to be passed to the query is presented differently. The ParamListInfo representation can be convenient for passing down values that are already available in that format. It also supports use of dynamic parameter sets via hook functions specified in ParamListInfo.</p>
<p>This function is now deprecated in favor of <b>SPI_execute_plan_extended</b>.</p> <h2>ARGUMENTS</h2>
<p>SPIPlanPtr <i>plan</i></p>
<p>prepared statement (returned by <b>SPI_prepare</b>)</p>
<p>ParamListInfo <i>params</i></p>
<p>data structure containing parameter types and values; NULL if none</p>
<p>bool <i>read_only</i></p>
<p>true for read-only execution</p>
<p>long <i>count</i></p>
<p>maximum number of rows to return, or 0 for no limit</p> <h2>RETURN VALUE</h2>
<p>The return value is the same as for <b>SPI_execute_plan</b>.</p>
<p><i>SPI_processed</i> and <i>SPI_tuptable</i> are set as in <b>SPI_execute_plan</b> if successful.</p>
