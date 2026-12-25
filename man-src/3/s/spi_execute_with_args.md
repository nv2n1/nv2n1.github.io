---
title: "spi_execute_with_args(3)"
name: "spi_execute_with_args"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_execute_with_args/"
description: "SPI_execute_with_args – execute a command with out-of-line parameters"
---

<p>SPI_execute_with_args – execute a command with out-of-line parameters</p> <h2>SYNOPSIS</h2>
<pre><code>int SPI_execute_with_args(const char *command,
                          int nargs, Oid *argtypes,
                          Datum *values, const char *nulls,
                          bool read_only, long count)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_execute_with_args</b> executes a command that might include references to externally supplied parameters. The command text refers to a parameter as $<i>n</i>, and the call specifies data types and values for each such symbol. <i>read_only</i> and <i>count</i> have the same interpretation as in <b>SPI_execute</b>.</p>
<p>The main advantage of this routine compared to <b>SPI_execute</b> is that data values can be inserted into the command without tedious quoting/escaping, and thus with much less risk of SQL-injection attacks.</p>
<p>Similar results can be achieved with <b>SPI_prepare</b> followed by <b>SPI_execute_plan</b>; however, when using this function the query plan is always customized to the specific parameter values provided. For one-time query execution, this function should be preferred. If the same command is to be executed with many different parameters, either method might be faster, depending on the cost of re-planning versus the benefit of custom plans.</p> <h2>ARGUMENTS</h2>
<p>const char * <i>command</i></p>
<p>command string</p>
<p>int <i>nargs</i></p>
<p>number of input parameters ($1, $2, etc.)</p>
<p>Oid * <i>argtypes</i></p>
<p>an array of length <i>nargs</i>, containing the OIDs of the data types of the parameters</p>
<p>Datum * <i>values</i></p>
<p>an array of length <i>nargs</i>, containing the actual parameter values</p>
<p>const char * <i>nulls</i></p>
<p>an array of length <i>nargs</i>, describing which parameters are null</p><p>If <i>nulls</i> is NULL then <b>SPI_execute_with_args</b> assumes that no parameters are null. Otherwise, each entry of the <i>nulls</i> array should be ' ' if the corresponding parameter value is non-null, or 'n' if the corresponding parameter value is null. (In the latter case, the actual value in the corresponding <i>values</i> entry doesn't matter.) Note that <i>nulls</i> is not a text string, just an array: it does not need a '\0' terminator.</p> <p>bool <i>read_only</i></p>
<p>true for read-only execution</p>
<p>long <i>count</i></p>
<p>maximum number of rows to return, or 0 for no limit</p> <h2>RETURN VALUE</h2>
<p>The return value is the same as for <b>SPI_execute</b>.</p>
<p><i>SPI_processed</i> and <i>SPI_tuptable</i> are set as in <b>SPI_execute</b> if successful.</p>
