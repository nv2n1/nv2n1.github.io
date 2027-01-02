---
title: "HTML::Mason::Tests(3)"
name: "html-mason-tests"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-tests/"
description: "HTML::Mason::Tests – Test harness for testing Mason"
---

<p>HTML::Mason::Tests – Test harness for testing Mason</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Mason::Tests;
 my $group = HTML::Mason::Tests-&gt;new( name =&gt; 'name of group', description =&gt; 'tests something' );
 $group-&gt;add_test( name =&gt; 'foo',
                   description =&gt; 'tests foo',
                   component =&gt; &lt;&lt;'EOF'
 &lt;%args&gt;
 $foo =&gt; 1
 &lt;/%args&gt;
 &lt;% $foo %&gt;
 EOF
                   expect =&gt; &lt;&lt;'EOF',
 1
 EOF
                 );
 $group-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This module is designed to automate as much as possible of the Mason test suite. It does tasks like write component files to disk, call them, compare the actual results to the expected results, and more. In addition, it also is capable of printing out useful information about test failures when run in verbose mode. See the ADDITIONAL RUN MODES section for more information.</p>
<p>It also makes sure that any given group of tests provides all the information needed to run them (test names, components and results, etc.).</p>
<p>Now you have no excuse for writing new tests (and that goes double for me!).</p> <h2>METHODS</h2> <h3>new</h3>
<p>Takes the following parameters:</p>
<ul> <li>name (required) <p>The name of the entire group of tests.</p> </li> <li>description (required) <p>What this group tests.</p> </li> <li>pre_test_cleanup (optional, default=1) <p>If this is true (the default), the component root and data directory will be deleted both before and after running tests.</p> </li>
</ul> <h3>add_support</h3>
<p>Takes the following parameters:</p>
<ul> <li>path (required) <p>The path that other components will expect this component to be reachable at. All paths are prepended with the group name. So '/bar' as a support component in the 'foo' group's ultimate path would be '/foo/bar'.</p> </li> <li>component <p>Text of the support component. This parameter must have a value unless the skip_component parameter is true.</p> </li> <li>skip_component <p>If true, then the test harness will not write a component to disk for this test.</p> </li>
</ul> <h3>add_test</h3>
<p>Takes the following parameters:</p>
<ul> <li>name (required) <p>The name of this test.</p> </li> <li>description (required) <p>What this test is testing.</p> </li> <li>component (required) <p>Text of the component.</p> </li> <li>path (optional) <p>The path that this component should written to. As with support components, this path is prepended with the group's name. If no path is given, it uses call_path, if given, otherwise it uses the name parameter.</p> </li> <li>call_path (optional) <p>The path that should be used to call the component. If none is given, it will be /&lt;group name&gt;/&lt;test name&gt;. If a value is given, it is still prepended by /&lt;group name&gt;/.</p> </li> <li>call_args (optional) <p>The arguments that should be passed to the component, in list or hash reference form. If none is given, no arguments are passed.</p> </li> <li>compiler_params <p>This is a hash reference of parameters to be passed to the Compiler-&gt;new method.</p> </li> <li>interp_params <p>This is a hash reference of parameters to be passed to the Interp-&gt;new method.</p> </li> <li>interp <p>Provide an HTML::Mason::Interp object to be used for the test.</p> </li> <li>todo <p>If this is given, the test will be treated as a todo test, so it will be expected to fail. This should be a string.</p> </li>
</ul>
<p>One of the following three options is required:</p>
<ul> <li>expect <p>The text expected as a result of calling the component. This parameter is _not_ required when running in Create mode.</p> </li> <li>expect_error <p>A regex that will be matched against the error returned from the component execution.</p> </li> <li>no_warnings <p>If true, this means that the test expects to run without generating any warnings. If warnings are generated, the test fails.</p> </li> <li>expect_warnings <p>A regex that will be matched against any warnings output when running the component.</p> </li> <li>skip_expect <p>This causes the component to be run but its output is ignored. However, if the component execution causes an error this will cause the test to fail. This is used in a few situations where it is necessary to just run a component as part the preparation for another test.</p> </li>
</ul> <h3>run</h3>
<p>Run the tests in the group.</p> <h3>Class methods</h3>
<p>These methods are provided since some tests may need to know these values.</p> <h3>base_path</h3>
<p>The base path under which the component root and data directory for the tests are created.</p> <h3>comp_root</h3>
<p>Returns the component root directory.</p> <h3>data_dir</h3>
<p>Return the data directory</p> <h3>check_output ( actual =&gt; $actual_output, expect =&gt; $expected_output )</h3>
<p>Given the parameters shown above, this method will check to see if the two are equal. If they're not equal, it will print out an error message attempting to highlight the difference.</p> <h2>ADDITIONAL RUN MODES</h2>
<p>The following additional modes are available for running tests.</p> <h3>Verbose mode</h3>
<p>To turn this on, set the environment variables MASON_VERBOSE or MASON_DEBUG as true or run the tests as 'make test TEST_VERBOSE=1'. In this mode, the &quot;run&quot; method will output information about tests as they are run. If a test fails, then it will also show the cause of the failure.</p> <h3>Debug mode</h3>
<p>To turn this on, set the MASON_DEBUG environment variable to a true value. In this mode, the &quot;run&quot; method will print detailed information of its actions. This mode includes the output printed in VERBOSE mode.</p> <h3>No cleanup mode</h3>
<p>Setting the MASON_NO_CLEANUP environment variable will tell the module to not clean up generated data from running the tests. This includes the components written to disk and the data directory used during testing. This can be useful when debugging.</p> <h3>Create mode</h3>
<p>If the individual tests are run from the command line with the '--create' flag, then instead of checking the output of a component, the test harness will simply output its results. This allows you to cut and paste these results back into the test file (assuming they are correct!).</p> <h3>Running and/or skipping selected tests</h3>
<p>You can run just some of a test file with the '--tests-to-run' flag or the MASON_TESTS_TO_RUN environment variable. Similarly you can skip specific tests with the '--tests-to-skip' flag or the MASON_TESTS_TO_SKIP environment variable.</p>
<p>The value of either flag is a comma-separated list of one or more of</p>

<pre>   [test_file_name:](test_number|test_name|*)
</pre>
<p>e.g.</p>

<pre>    perl ./01-syntax.t --tests-to-run=3,5
    MASON_TESTS_TO_SKIP=fake_percent,empty_percents perl ./01-syntax.t
    MASON_TESTS_TO_RUN=&quot;misc:autohandler, request:*, interp:private1&quot; make test
</pre> <h3>Subclassing this module</h3>
<p>You can run tests with your own Tests.pm subclass using the '--tests-class' flag or the MASON_TESTS_CLASS environment variable. The value is a fully qualified package name that will be loaded before each test file is run. e.g.</p>

<pre>    perl ./01-syntax.t --tests-class=HTML::Mason::Tests::MyTests
    MASON_TESTS_CLASS=HTML::Mason::Tests::MyTests make test
</pre>
<p>For example, if you have created your own lexer subclass and want to make sure that tests still pass with it, create a Tests subclass that overrides the _make_interp method to use your subclass:</p>

<pre>    sub _make_interp
    {
        my ($self, %interp_params) = @_;
        return HTML::Mason::Interp-&gt;new
            ( lexer_class =&gt; HTML::Mason::MyLexer,
              %interp_params );
    }
</pre>
