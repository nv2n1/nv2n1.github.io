---

title: "bats(1)"
name: "bats"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bats/"
description: "bats – Bash Automated Testing System"
---

<p><b>bats</b> - Bash Automated Testing System</p> <h2>SYNOPSIS</h2>
<p>Usage: bats [OPTIONS] tests bats [-h | -v]</p><pre><code>tests is the path to a Bats test file, or the path to a directory containing Bats test files (ending with ".bats")</code></pre><h2>DESCRIPTION</h2>
<p>Bats is a TAP-compliant testing framework for Bash. It provides a simple way to verify that the UNIX programs you write behave as expected.</p>
<p>A Bats test file is a Bash script with special syntax for defining test cases. Under the hood, each test case is just a function with a description.</p>
<p>Test cases consist of standard shell commands. Bats makes use of Bash´s <b>errexit</b> (<b>set -e</b>) option when running test cases. If every command in the test case exits with a <b>0</b> status code (success), the test passes. In this way, each line is an assertion of truth.</p>
<p>See <b><a href="/docs/linux/man/7-bats/">bats</a></b>(7) for more information on writing Bats tests.</p> <h2>RUNNING TESTS</h2>
<p>To run your tests, invoke the <b>bats</b> interpreter with a path to a test file. The file´s test cases are run sequentially and in isolation. If all the test cases pass, <b>bats</b> exits with a <b>0</b> status code. If there are any failures, <b>bats</b> exits with a <b>1</b> status code.</p>
<p>You can invoke the <b>bats</b> interpreter with multiple test file arguments, or with a path to a directory containing multiple <b>.bats</b> files. Bats will run each test file individually and aggregate the results. If any test case fails, <b>bats</b> exits with a <b>1</b> status code.</p> <h2>FILTERING TESTS</h2>
<p>There are multiple mechanisms to filter which tests to execute:</p>
<dl> 
<dt>○</dt> 
<dd><b>--filter &lt;regex&gt;</b> to filter by test name</dd> 
<dt>○</dt> 
<dd><b>--filter-status &lt;status&gt;</b> to filter by the test´s status in the last run</dd> 
<dt>○</dt> 
<dd><b>--filter-tags &lt;tag-list&gt;</b> to filter by the tags of a test</dd> 
 

</dl> <h2>--FILTER-TAGS &lt;var&gt;TAG-LIST&lt;/var&gt;</h2>
<p>Tags can be used for finegrained filtering of which tests to run via <b>--filter-tags</b>. This accepts a comma separated list of tags. Only tests that match all of these tags will be executed. For example, <b>bats --filter-tags a,b,c</b> will pick up tests with tags <b>a,b,c</b>, but not tests that miss one or more of those tags.</p>
<p>Additionally, you can specify negative tags via <b>bats --filter-tags a,!b,c</b>, which now won´t match tests with tags <b>a,b,c</b>, due to the <b>b</b>, but will select <b>a,c</b>. To put it more formally, <b>--filter-tags</b> is a boolean conjunction.</p>
<p>To allow for more complex queries, you can specify multiple <b>--filter-tags</b>. A test will be executed, if it matches at least one of them. This means multiple <b>--filter-tags</b> form a boolean disjunction.</p>
<p>A query of <b>--filter-tags a,!b --filter-tags b,c</b> can be translated to: Execute only tests that (have tag a, but not tag b) or (have tag b and c).</p>
<p>An empty tag list matches tests without tags.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--count</b></dt> 
<dd>Count the number of test cases without running any tests</dd> 
<dt><b>--code-quote-style &lt;style&gt;</b></dt> 
<dd>A two character string of code quote delimiters or <b>custom</b> which requires setting <b>$BATS_BEGIN_CODE_QUOTE</b> and <b>$BATS_END_CODE_QUOTE</b>. Can also be set via <b>$BATS_CODE_QUOTE_STYLE</b>.</dd> 
<dt><b>-f</b>, <b>--filter &lt;regex&gt;</b></dt> 
<dd>Filter test cases by names matching the regular expression</dd> 
<dt><b>-F</b>, <b>--formatter &lt;type&gt;</b></dt> 
<dd>Switch between formatters: pretty (default), tap (default w/o term), tap13, junit, <b>/&lt;absolute path to formatter&gt;</b></dd> 
<dt><b>--filter-status &lt;status&gt;</b></dt> 
<dd>Only run tests with the given status in the last completed (no CTRL+C/SIGINT) run. Valid <i>status</i> values are: failed - runs tests that failed or were not present in the last run missed - runs tests that were not present in the last run</dd> 
<dt><b>--filter-tags &lt;comma-separated-tag-list&gt;</b></dt> 
<dd>Only run tests that match all the tags in the list (<b>&amp;&amp;</b>). You can negate a tag via prepending <b>!</b>. Specifying this flag multiple times allows for logical or (<b>||</b>): <b>--filter-tags A,B --filter-tags A,!C</b> matches tags <b>(A &amp;&amp; B) || (A &amp;&amp; !C)</b></dd> 
<dt><b>--gather-test-outputs-in &lt;directory&gt;</b></dt> 
<dd>Gather the output of failing <i>and</i> passing tests as files in directory</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help message</dd> 
<dt><b>-j</b>, <b>--jobs &lt;jobs&gt;</b></dt> 
<dd>Number of parallel jobs (requires GNU parallel)</dd> 
<dt><b>--no-tempdir-cleanup</b></dt> 
<dd>Preserve test output temporary directory</dd> 
<dt><b>--no-parallelize-across-files</b></dt> 
<dd>Serialize test file execution instead of running them in parallel (requires --jobs &gt;1)</dd> 
<dt><b>--no-parallelize-within-files</b></dt> 
<dd>Serialize test execution within files instead of running them in parallel (requires --jobs &gt;1)</dd> 
<dt><b>--report-formatter &lt;type&gt;</b></dt> 
<dd>Switch between reporters (same options as --formatter)</dd> 
<dt><b>-o</b>, <b>--output &lt;dir&gt;</b></dt> 
<dd>Directory to write report files</dd> 
<dt><b>-p</b>, <b>--pretty</b></dt> 
<dd>Shorthand for &quot;--formatter pretty&quot;</dd> 
<dt><b>--print-output-on-failure</b></dt> 
<dd>Automatically print the value of <b>$output</b> on failed tests</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>Include tests in subdirectories</dd> 
<dt><b>--show-output-of-passing-tests</b></dt> 
<dd>Print output of passing tests</dd> 
<dt><b>-t</b>, <b>--tap</b></dt> 
<dd>Shorthand for &quot;--formatter tap&quot;</dd> 
<dt><b>-T</b>, <b>--timing</b></dt> 
<dd>Add timing information to tests</dd> 
<dt><b>-x</b>, <b>--trace</b></dt> 
<dd>Print test commands as they are executed (like <b>set -x</b>)</dd> 
<dt><b>--verbose-run</b></dt> 
<dd>Make <b>run</b> print <b>$output</b> by default</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display the version number</dd>
</dl> <h2>OUTPUT</h2>
<p>When you run Bats from a terminal, you´ll see output as each test is performed, with a check-mark next to the test´s name if it passes or an &quot;X&quot; if it fails.</p>
<dl> 
 
<dd> <pre>$ bats addition.bats
 ✓ addition using bc
 ✓ addition using dc
2 tests, 0 failures</pre> </dd> 
 

</dl>
<p>If Bats is not connected to a terminal--in other words, if you run it from a continuous integration system or redirect its output to a file--the results are displayed in human-readable, machine-parsable TAP format. You can force TAP output from a terminal by invoking Bats with the <b>--tap</b> option.</p>
<dl> 
 
<dd> <pre>$ bats --tap addition.bats
1..2
ok 1 addition using bc
ok 2 addition using dc</pre> </dd> 
 

</dl> <h2>EXIT STATUS</h2>
<p>The <b>bats</b> interpreter exits with a value of <b>0</b> if all test cases pass, or <b>1</b> if one or more test cases fail.</p> <h2>SEE ALSO</h2>
<p>Bats wiki: <i>https://github.com/bats-core/bats-core/wiki/</i></p>
<p><b><a href="/docs/linux/man/1-bash/">bash</a></b>(1), <b><a href="/docs/linux/man/7-bats/">bats</a></b>(7)</p> <h2>COPYRIGHT</h2>
<p>(c) 2017-2022 bats-core organization <br/> (c) 2011-2016 Sam Stephenson</p>
<p>Bats is released under the terms of an MIT-style license.</p>
