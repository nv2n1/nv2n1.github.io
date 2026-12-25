---
title: "spi_prepare(3)"
name: "spi_prepare"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_prepare/"
description: "SPI_prepare – prepare a statement, without executing it yet"
---

<p>SPI_prepare – prepare a statement, without executing it yet</p> <h2>SYNOPSIS</h2>
<pre><code>SPIPlanPtr SPI_prepare(const char * command, int nargs, Oid * argtypes)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_prepare</b> creates and returns a prepared statement for the specified command, but doesn't execute the command. The prepared statement can later be executed repeatedly using <b>SPI_execute_plan</b>.</p>
<p>When the same or a similar command is to be executed repeatedly, it is generally advantageous to perform parse analysis only once, and might furthermore be advantageous to re-use an execution plan for the command. <b>SPI_prepare</b> converts a command string into a prepared statement that encapsulates the results of parse analysis. The prepared statement also provides a place for caching an execution plan if it is found that generating a custom plan for each execution is not helpful.</p>
<p>A prepared command can be generalized by writing parameters ($1, $2, etc.) in place of what would be constants in a normal command. The actual values of the parameters are then specified when <b>SPI_execute_plan</b> is called. This allows the prepared command to be used over a wider range of situations than would be possible without parameters.</p>
<p>The statement returned by <b>SPI_prepare</b> can be used only in the current invocation of the C function, since <b>SPI_finish</b> frees memory allocated for such a statement. But the statement can be saved for longer using the functions <b>SPI_keepplan</b> or <b>SPI_saveplan</b>.</p> <h2>ARGUMENTS</h2>
<p>const char * <i>command</i></p>
<p>command string</p>
<p>int <i>nargs</i></p>
<p>number of input parameters ($1, $2, etc.)</p>
<p>Oid * <i>argtypes</i></p>
<p>pointer to an array containing the OIDs of the data types of the parameters</p> <h2>RETURN VALUE</h2>
<p><b>SPI_prepare</b> returns a non-null pointer to an SPIPlan, which is an opaque struct representing a prepared statement. On error, NULL will be returned, and <i>SPI_result</i> will be set to one of the same error codes used by <b>SPI_execute</b>, except that it is set to SPI_ERROR_ARGUMENT if <i>command</i> is NULL, or if <i>nargs</i> is less than 0, or if <i>nargs</i> is greater than 0 and <i>argtypes</i> is NULL.</p> <h2>NOTES</h2>
<p>If no parameters are defined, a generic plan will be created at the first use of <b>SPI_execute_plan</b>, and used for all subsequent executions as well. If there are parameters, the first few uses of <b>SPI_execute_plan</b> will generate custom plans that are specific to the supplied parameter values. After enough uses of the same prepared statement, <b>SPI_execute_plan</b> will build a generic plan, and if that is not too much more expensive than the custom plans, it will start using the generic plan instead of re-planning each time. If this default behavior is unsuitable, you can alter it by passing the CURSOR_OPT_GENERIC_PLAN or CURSOR_OPT_CUSTOM_PLAN flag to <b>SPI_prepare_cursor</b>, to force use of generic or custom plans respectively.</p>
<p>Although the main point of a prepared statement is to avoid repeated parse analysis and planning of the statement, PostgreSQL will force re-analysis and re-planning of the statement before using it whenever database objects used in the statement have undergone definitional (DDL) changes since the previous use of the prepared statement. Also, if the value of search_path changes from one use to the next, the statement will be re-parsed using the new <i>search_path</i>. (This latter behavior is new as of PostgreSQL 9.3.) See <b><a href="/docs/linux/man/7-prepare/">PREPARE</a></b>(7) for more information about the behavior of prepared statements.</p>
<p>This function should only be called from a connected C function.</p>
<p>SPIPlanPtr is declared as a pointer to an opaque struct type in spi.h. It is unwise to try to access its contents directly, as that makes your code much more likely to break in future revisions of PostgreSQL.</p>
<p>The name SPIPlanPtr is somewhat historical, since the data structure no longer necessarily contains an execution plan.</p>
