---
title: "kyua-db-exec(1)"
name: "kyua-db-exec"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kyua-db-exec/"
description: "kyua db-exec – Executes a SQL statement in a results file"
---

<p><code>kyua db-exec</code> – Executes a SQL statement in a results file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kyua db-exec</code></td> <td>[<code>--no-headers</code>] [<code>--results-file</code> <var>file</var>] <var>statement</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>kyua db-exec</code> command provides a way to execute an arbitrary SQL statement within the database. This command is mostly intended to aid in debugging, but can also be used to extract information from the database when the current interfaces do not provide the desired functionality.</p>
<p>The input database must exist. It makes no sense to use <code>kyua db-exec</code> on a nonexistent or empty database.</p>
<p>The <code>kyua db-exec</code> command takes one or more arguments, all of which are concatenated to form a single SQL statement. Once the statement is executed, <code>kyua db-exec</code> prints the resulting table on the screen, if any.</p>
<p>The following subcommand options are recognized:</p>
<dl> 
<dt><code>--no-headers</code></dt> 
<dd>Avoids printing the headers of the table in the output of the command.</dd> 
<dt><code>--results-file</code> <var>path</var>, <code>-s</code> <var>path</var></dt> 
<dd>Specifies the results file to operate on. Defaults to ‘LATEST’, which causes <code>kyua db-exec</code> to automatically load the latest results file from the current test suite. <p>The following values are accepted:</p> <dl> 
<dt>‘LATEST’</dt> 
<dd>Requests the load of the latest results file available for the test suite rooted at the current directory.</dd> 
<dt>Directory</dt> 
<dd>Requests the load of the latest results file available for the test suite rooted at the given directory.</dd> 
<dt>Test suite name</dt> 
<dd>Requests the load of the latest results file available for the given test suite.</dd> 
<dt>Results identifier</dt> 
<dd>Requests the load of a specific results file.</dd> 
<dt>Explicit file name (aka everything else)</dt> 
<dd>Load the specified results file.</dd> </dl> <p>See Results files for more details.</p> </dd>
</dl> <h3>Results files</h3>
<p>Results files contain, as their name implies, the results of the execution of a test suite. Each test suite executed by kyua-test(1) generates a new results file, and such results files can be loaded later on by inspection commands such as kyua-report(1) to analyze their contents.</p>
<p>Results files support identifier-based lookups and also path name lookups. The differences between the two are described below.</p>
<p>The default naming scheme for the results files provides simple support for identifier-based lookups and historical recording of test suite runs. Each results file is given an identifier derived from the test suite that generated it and the time the test suite was run. Kyua can later look up results files by these fields.</p>
<p>The identifier follows this pattern:</p> <pre>&lt;test_suite&gt;.&lt;YYYYMMDD&gt;-&lt;HHMMSS&gt;-&lt;uuuuuu&gt;</pre> <p>where ‘test_suite’ is the path to the root of the test suite that was run with all slashes replaced by underscores and ‘YYYYMMDD-HHMMSS-uuuuuu’ is a timestamp with microsecond resolution.</p>
<p>When using the default naming scheme, results files are stored in the ~/.kyua/store/ subdirectory and each file holds a name of the form:</p> <pre>~/.kyua/store/results.&lt;identifier&gt;.db</pre> <p>Results files are simple SQLite databases with the schema described in the /usr/share/kyua/store/schema_v?.sql files. For details on the schema, please refer to the heavily commented SQL file.</p> <h2>EXIT STATUS</h2>
<p>The <code>kyua db-exec</code> command returns 0 on success or 1 if the SQL statement is invalid or fails to run.</p>
<p>Additional exit codes may be returned as described in kyua(1).</p> <h2>SEE ALSO</h2>
<p>kyua(1), kyua-test(1)</p>
