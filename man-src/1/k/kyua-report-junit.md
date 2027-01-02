---
title: "kyua-report-junit(1)"
name: "kyua-report-junit"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kyua-report-junit/"
description: "kyua report-junit – Generates a JUnit report with the results of a test suite run"
---

<p><code>kyua report-junit</code> – Generates a JUnit report with the results of a test suite run</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kyua report-junit</code></td> <td>[<code>--output</code> <var>path</var>] [<code>--results-file</code> <var>file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>kyua report-junit</code> command provides a simple mechanism to generate JUnit reports of the execution of a test suite. The command processes a results file and then generates a single XML file that complies with the JUnit XSchema.</p>
<p>The JUnit output is static and self-contained, so it can easily be plugged into any continuous integration system, like Jenkins.</p>
<p>The following subcommand options are recognized:</p>
<dl> 
<dt><code>--output</code> <var>directory</var></dt> 
<dd>Specifies the file into which to store the JUnit report.</dd> 
<dt><code>--results-file</code> <var>path</var>, <code>-s</code> <var>path</var></dt> 
<dd>Specifies the results file to operate on. Defaults to ‘LATEST’, which causes <code>kyua report-junit</code> to automatically load the latest results file from the current test suite. <p>The following values are accepted:</p> <dl> 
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
</dl> <h3>Caveats</h3>
<p>Because of limitations in the JUnit XML schema, not all the data collected by Kyua can be properly represented in JUnit reports. However, because test data are extremely useful for debugging purposes, the <code>kyua report-junit</code> command shovels these data into the JUnit output. In particular:</p>
<ul> <li>The test case metadata values are prepended to the test case's standard error output.</li> <li>Test cases that report expected failures as their results are recorded as passed. The fact that they failed as expected is recorded in the test case's standard error output along with the corresponding reason.</li>
</ul> <h3>Results files</h3>
<p>Results files contain, as their name implies, the results of the execution of a test suite. Each test suite executed by kyua-test(1) generates a new results file, and such results files can be loaded later on by inspection commands such as kyua-report(1) to analyze their contents.</p>
<p>Results files support identifier-based lookups and also path name lookups. The differences between the two are described below.</p>
<p>The default naming scheme for the results files provides simple support for identifier-based lookups and historical recording of test suite runs. Each results file is given an identifier derived from the test suite that generated it and the time the test suite was run. Kyua can later look up results files by these fields.</p>
<p>The identifier follows this pattern:</p> <pre>&lt;test_suite&gt;.&lt;YYYYMMDD&gt;-&lt;HHMMSS&gt;-&lt;uuuuuu&gt;</pre> <p>where ‘test_suite’ is the path to the root of the test suite that was run with all slashes replaced by underscores and ‘YYYYMMDD-HHMMSS-uuuuuu’ is a timestamp with microsecond resolution.</p>
<p>When using the default naming scheme, results files are stored in the ~/.kyua/store/ subdirectory and each file holds a name of the form:</p> <pre>~/.kyua/store/results.&lt;identifier&gt;.db</pre> <p>Results files are simple SQLite databases with the schema described in the /usr/share/kyua/store/schema_v?.sql files. For details on the schema, please refer to the heavily commented SQL file.</p> <h2>EXIT STATUS</h2>
<p>The <code>kyua report-junit</code> command always returns 0.</p>
<p>Additional exit codes may be returned as described in kyua(1).</p> <h2>EXAMPLES</h2> <h3>Workflow with results files</h3>
<p>If one runs the following command twice in a row:</p> <pre>kyua test -k /usr/tests/Kyuafile</pre> <p>the two executions will generate two different files with names like:</p> <pre>~/.kyua/store/results.usr_tests.20140731-150500-196784.db
~/.kyua/store/results.usr_tests.20140731-151730-997451.db</pre> <p>Taking advantage of the default naming scheme, the following commands would all generate a report for the results of the <i>latest</i> execution of the test suite:</p> <pre>cd /usr/tests &amp;&amp; kyua report-junit
cd /usr/tests &amp;&amp; kyua report-junit --results-file=LATEST
kyua report-junit --results-file=/usr/tests
kyua report-junit --results-file=usr_tests
kyua report-junit --results-file=usr_tests.20140731-151730-997451</pre> <p>But it is also possible to explicitly load data for older runs or from explicitly-named files:</p> <pre>kyua report-junit \
    --results-file=usr_tests.20140731-150500-196784
kyua report-junit \
    --results-file=~/.kyua/store/results.usr_tests.20140731-150500-196784.db</pre> <h2>SEE ALSO</h2>
<p>kyua(1), kyua-report(1), kyua-report-html(1)</p>
