---
title: "kyua-report-html(1)"
name: "kyua-report-html"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kyua-report-html/"
description: "kyua report-html – Generates an HTML report with the results of a test suite run"
---

<p><code>kyua report-html</code> – Generates an HTML report with the results of a test suite run</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kyua report-html</code></td> <td>[<code>--force</code>] [<code>--output</code> <var>path</var>] [<code>--results-file</code> <var>file</var>] [<code>--results-filter</code> <var>types</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>kyua report-html</code> command provides a simple mechanism to generate HTML reports of the execution of a test suite. The command processes a results file and then populates a directory with multiple HTML and supporting files to describe the results recorded in that results file.</p>
<p>The HTML output is static and self-contained, so it can easily be served by any simple web server. The command expects the target directory to not exist, because it would overwrite any contents if not careful.</p>
<p>The following subcommand options are recognized:</p>
<dl> 
<dt><code>--force</code></dt> 
<dd>Forces the deletion of the output directory if it exists. Use care, as this effectively means a ‘rm -rf’.</dd> 
<dt><code>--output</code> <var>directory</var></dt> 
<dd>Specifies the target directory into which to generate the HTML files. The directory must not exist unless the <code>--force</code> option is provided. The default is ./html.</dd> 
<dt><code>--results-file</code> <var>path</var>, <code>-s</code> <var>path</var></dt> 
<dd>Specifies the results file to operate on. Defaults to ‘LATEST’, which causes <code>kyua report-html</code> to automatically load the latest results file from the current test suite. <p>The following values are accepted:</p> <dl> 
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
<dt><code>--results-filter</code> <var>types</var></dt> 
<dd>Comma-separated list of the test result types to include in the report. The ordering of the values is respected so that you can determine how you want the list of tests to be shown. <p>The valid values are: ‘broken’, ‘failed’, ‘passed’, ‘skipped’ and ‘xfail’. If the parameter supplied to the option is empty, filtering is suppressed and all result types are shown in the report.</p> <p>The default value for this flag includes all the test results except the passed tests. Showing the passed tests by default clutters the report with too much information, so only abnormal conditions are included.</p> </dd>
</dl> <h3>Results files</h3>
<p>Results files contain, as their name implies, the results of the execution of a test suite. Each test suite executed by kyua-test(1) generates a new results file, and such results files can be loaded later on by inspection commands such as kyua-report(1) to analyze their contents.</p>
<p>Results files support identifier-based lookups and also path name lookups. The differences between the two are described below.</p>
<p>The default naming scheme for the results files provides simple support for identifier-based lookups and historical recording of test suite runs. Each results file is given an identifier derived from the test suite that generated it and the time the test suite was run. Kyua can later look up results files by these fields.</p>
<p>The identifier follows this pattern:</p> <pre>&lt;test_suite&gt;.&lt;YYYYMMDD&gt;-&lt;HHMMSS&gt;-&lt;uuuuuu&gt;</pre> <p>where ‘test_suite’ is the path to the root of the test suite that was run with all slashes replaced by underscores and ‘YYYYMMDD-HHMMSS-uuuuuu’ is a timestamp with microsecond resolution.</p>
<p>When using the default naming scheme, results files are stored in the ~/.kyua/store/ subdirectory and each file holds a name of the form:</p> <pre>~/.kyua/store/results.&lt;identifier&gt;.db</pre> <p>Results files are simple SQLite databases with the schema described in the /usr/share/kyua/store/schema_v?.sql files. For details on the schema, please refer to the heavily commented SQL file.</p> <h2>EXIT STATUS</h2>
<p>The <code>kyua report-html</code> command always returns 0.</p>
<p>Additional exit codes may be returned as described in kyua(1).</p> <h2>EXAMPLES</h2> <h3>Workflow with results files</h3>
<p>If one runs the following command twice in a row:</p> <pre>kyua test -k /usr/tests/Kyuafile</pre> <p>the two executions will generate two different files with names like:</p> <pre>~/.kyua/store/results.usr_tests.20140731-150500-196784.db
~/.kyua/store/results.usr_tests.20140731-151730-997451.db</pre> <p>Taking advantage of the default naming scheme, the following commands would all generate a report for the results of the <i>latest</i> execution of the test suite:</p> <pre>cd /usr/tests &amp;&amp; kyua report-html
cd /usr/tests &amp;&amp; kyua report-html --results-file=LATEST
kyua report-html --results-file=/usr/tests
kyua report-html --results-file=usr_tests
kyua report-html --results-file=usr_tests.20140731-151730-997451</pre> <p>But it is also possible to explicitly load data for older runs or from explicitly-named files:</p> <pre>kyua report-html \
    --results-file=usr_tests.20140731-150500-196784
kyua report-html \
    --results-file=~/.kyua/store/results.usr_tests.20140731-150500-196784.db</pre> <h2>SEE ALSO</h2>
<p>kyua(1), kyua-report(1), kyua-report-junit(1)</p>
