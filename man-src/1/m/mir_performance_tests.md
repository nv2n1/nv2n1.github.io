---
title: "mir_performance_tests(1)"
name: "mir_performance_tests"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mir_performance_tests/"
description: "mir_performance_tests – Run Mir Display Server performance tests"
---

<p>mir_performance_tests – Run Mir Display Server performance tests</p>
 <h2>DESCRIPTION</h2>
<p>This program contains Mir Display Server tests written using Google Test. You can use the following command line flags to control its behavior:</p>
 <h2>OPTIONS</h2> <h3>Test Selection:</h3>
<p><b>--gtest_list_tests</b></p>
<dl> 
 
<dd>List the names of all tests instead of running them. The name of TEST(Foo, Bar) is &quot;Foo.Bar&quot;.</dd>
</dl>
<p><b>--gtest_filter</b>=<i>POSTIVE_PATTERNS[-NEGATIVE_PATTERNS]</i></p>
<dl> 
 
<dd>Run only the tests whose name matches one of the positive patterns but none of the negative patterns. '?' matches any single character; '*' matches any substring; ':' separates two patterns.</dd>
</dl>
<p><b>--gtest_also_run_disabled_tests</b></p>
<dl> 
 
<dd>Run all disabled tests too.  </dd>
</dl> <h3>Test Execution:</h3>
<p><b>--gtest_repeat</b>=<i>[COUNT]</i></p>
<dl> 
 
<dd>Run the tests repeatedly; use a negative count to repeat forever.</dd>
</dl>
<p><b>--gtest_shuffle</b></p>
<dl> 
 
<dd>Randomize tests' orders on every iteration.</dd>
</dl>
<p><b>--gtest_random_seed</b>=<i>[NUMBER]</i></p>
<dl> 
 
<dd>Random number seed to use for shuffling test orders (between 1 and 99999, or 0 to use a seed based on the current time).  </dd>
</dl> <h3>Test Output:</h3>
<p><b>--gtest_color=</b>(yes|no|auto)</p>
<dl> 
 
<dd>Enable/disable colored output. The default is auto.</dd>
</dl>
<p><b>--gtest_print_time</b>=<i>0</i></p>
<dl> 
 
<dd>Don't print the elapsed time of each test.</dd>
</dl>
<p><b>--gtest_output=</b>(json|xml)[:DIRECTORY_PATH/|:FILE_PATH]</p>
<dl> 
 
<dd>Generate a JSON or XML report in the given directory or with the given file name. FILE_PATH defaults to test_detail.xml.</dd>
</dl>
<p><b>--gtest_stream_result_to</b>=<i>HOST</i>:PORT</p>
<dl> 
 
<dd>Stream test results to the given server.  </dd>
</dl> <h3>Assertion Behavior:</h3>
<p><b>--gtest_death_test_style=</b>(fast|threadsafe)</p>
<dl> 
 
<dd>Set the default death test style.</dd>
</dl>
<p><b>--gtest_break_on_failure</b></p>
<dl> 
 
<dd>Turn assertion failures into debugger break-points.</dd>
</dl>
<p><b>--gtest_throw_on_failure</b></p>
<dl> 
 
<dd>Turn assertion failures into C++ exceptions for use by an external test framework.</dd>
</dl>
<p><b>--gtest_catch_exceptions</b>=<i>0</i></p>
<dl> 
 
<dd>Do not report exceptions as test failures. Instead, allow them to crash the program or throw a pop-up (on Windows).</dd>
</dl>
<p>Except for <b>--gtest_list_tests</b>, you can alternatively set the corresponding environment variable of a flag (all letters in upper-case). For example, to disable colored text output, you can either specify <b>--gtest_color</b>=<i>no</i> or set the GTEST_COLOR environment variable to no.</p>
<p>For more information, please read the Google Test documentation at https://github.com/google/googletest/. If you find a bug in Google Test (not one in your own code or tests), please report it to &lt;googletestframework@googlegroups.com&gt;.</p>
