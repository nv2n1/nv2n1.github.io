---
title: "bats(7)"
name: "bats"
section: "7"
letter: "b"
url: "/docs/linux/man/7-bats/"
description: "bats – Bats test file format"
---

<p><b>bats</b> - Bats test file format</p> <h2>DESCRIPTION</h2>
<p>A Bats test file is a Bash script with special syntax for defining test cases. Under the hood, each test case is just a function with a description.</p>
<dl> 
 
<dd> <pre>#!/usr/bin/env bats
@test &quot;addition using bc&quot; {
  result=&quot;$(echo 2+2 | bc)&quot;
  [ &quot;$result&quot; -eq 4 ]
}
@test &quot;addition using dc&quot; {
  result=&quot;$(echo 2 2+p | dc)&quot;
  [ &quot;$result&quot; -eq 4 ]
}</pre> </dd> 
 

</dl>
<p>Each Bats test file is evaluated n+1 times, where <i>n</i> is the number of test cases in the file. The first run counts the number of test cases, then iterates over the test cases and executes each one in its own process.</p> <h2>Tagging tests</h2>
<p>Each test has a list of tags attached to it. Without specification, this list is empty. Tags can be defined in two ways. The first being <b># bats test_tags=</b>:</p>
<p># bats test_tags=tag:1, tag:2, tag:3 @test &quot;second test&quot; { # ... }</p>
<p>@test &quot;second test&quot; { # ... }</p>
<p>These tags (<b>tag:1</b>, <b>tag:2</b>, <b>tag:3</b>) will be attached to the test <b>first test</b>. The second test will have no tags attached. Values defined in the <b># bats test_tags=</b> directive will be assigned to the next <b>@test</b> that is being encountered in the file and forgotten after that. Only the value of the last <b># bats test_tags=</b> directive before a given test will be used.</p>
<p>Sometimes, we want to give all tests in a file a set of the same tags. This can be achieved via <b># bats file_tags=</b>. They will be added to all tests in the file after that directive. An additional <b># bats file_tags=</b> directive will override the previously defined values:</p>
<dl> 
 
<dd> <pre>@test &quot;Zeroth test&quot; {
  # will have no tags
}
# bats file_tags=a:b
# bats test_tags=c:d
@test &quot;First test&quot; {
  # will be tagged a:b, c:d
}
# bats file_tags=
@test &quot;Second test&quot; {
  # will have no tags
}</pre> </dd> 
 

</dl>
<p>Tags are case sensitive and must only consist of alphanumeric characters and <b>_</b>, <b>-</b>, or <b>:</b>. They must not contain whitespaces! The colon is intended as a separator for (recursive) namespacing.</p>
<p>Tag lists must be separated by commas and are allowed to contain whitespace. They must not contain empty tags like <b>test_tags=,b</b> (first tag is empty), <b>test_tags=a,,c</b>, <b>test_tags=a, ,c</b> (second tag is only whitespace/empty), <b>test_tags=a,b,</b> (third tag is empty).</p>
<p>Every tag starting with <b>bats:</b> (case insensitive!) is reserved for Bats´ internal use:</p>
<dl> 
<dt><b>bats:focus</b></dt> 
<dd>If any test with the tag <b>bats:focus</b> is encountered in a test suite, only those tagged with this tag will be executed. To prevent the CI from silently running on a subset of tests due to an accidentally committed <b>bats:focus</b> tag, the exit code of successful runs will be overridden to 1.</dd>
<dd>Should you require the true exit code, e.g. for a <b>git bisect</b> operation, you can disable this behavior by setting <b>BATS_NO_FAIL_FOCUS_RUN=1</b> when running <b>bats</b>, but make sure to not commit this to CI!</dd></dl> <h2>THE RUN HELPER</h2>
<p>Usage: run [OPTIONS] [--]</p>
<p>Many Bats tests need to run a command and then make assertions about its exit status and output. Bats includes a <b>run</b> helper that invokes its arguments as a command, saves the exit status and output into special global variables, and (optionally) checks exit status against a given expected value. If successful, <b>run</b> returns with a <b>0</b> status code so you can continue to make assertions in your test case.</p>
<p>For example, let´s say you´re testing that the <b>foo</b> command, when passed a nonexistent filename, exits with a <b>1</b> status code and prints an error message.</p>
<dl> 
 
<dd> <pre>@test &quot;invoking foo with a nonexistent file prints an error&quot; {
  run -1 foo nonexistent_filename
  [ &quot;$output&quot; = &quot;foo: no such file ´nonexistent_filename´&quot; ]
}</pre> </dd> 
 

</dl>
<p>The <b>-1</b> as first argument tells <b>run</b> to expect 1 as an exit status, and to fail if the command exits with any other value. On failure, both actual and expected values will be displayed, along with the invoked command and its output:</p>
<dl> 
 
<dd> <pre>(in test file test.bats, line 2)
 `run -1 foo nonexistent_filename´ failed, expected exit code 1, got 127</pre> </dd> 
 

</dl>
<p>This error indicates a possible problem with the installation or configuration of <b>foo</b>; note that a simple <b>[ $status != 0 ]</b> test would not have caught this kind of failure.</p>
<p>The <b>$status</b> variable contains the status code of the command, and the <b>$output</b> variable contains the combined contents of the command´s standard output and standard error streams.</p>
<p>A third special variable, the <b>$lines</b> array, is available for easily accessing individual lines of output. For example, if you want to test that invoking <b>foo</b> without any arguments prints usage information on the first line:</p>
<dl> 
 
<dd> <pre>@test &quot;invoking foo without arguments prints usage&quot; {
  run -1 foo
  [ &quot;${lines[0]}&quot; = &quot;usage: foo &lt;filename&gt;&quot; ]
}</pre> </dd> 
 

</dl>
<p>By default <b>run</b> leaves out empty lines in <b>${lines[@]}</b>. Use <b>run --keep-empty-lines</b> to retain them.</p>
<p>Additionally, you can use <b>--separate-stderr</b> to split stdout and stderr into <b>$output</b>/<b>$stderr</b> and <b>${lines[@]}</b>/<b>${stderr_lines[@]}</b>.</p>
<p>All additional parameters to run should come before the command. If you want to run a command that starts with <b>-</b>, prefix it with <b>--</b> to prevent <b>run</b> from parsing it as an option.</p> <h2>THE LOAD COMMAND</h2>
<p>You may want to share common code across multiple test files. Bats includes a convenient <b>load</b> command for sourcing a Bash source file relative to the location of the current test file. For example, if you have a Bats test in <b>test/foo.bats</b>, the command</p>
<dl> 
 
<dd> <pre>load test_helper</pre> </dd> 
 

</dl>
<p>will source the script <b>test/test_helper.bash</b> in your test file. This can be useful for sharing functions to set up your environment or load fixtures.</p> <h2>THE BATS_LOAD_LIBRARY COMMAND</h2>
<p>Some libraries are installed on the system, e.g. by <b>npm</b> or <b>brew</b>. These should not be <b>load</b>ed, as their path depends on the installation method. Instead, one should use <b>bats_load_library</b> together with setting <b>BATS_LIB_PATH</b>, a <b>PATH</b>-like colon-delimited variable.</p>
<p><b>bats_load_library</b> has two modes of resolving requests:</p>
<dl> 
<dt>1.</dt> 
<dd>by relative path from the <b>BATS_LIB_PATH</b> to a file in the library</dd> 
<dt>2.</dt> 
<dd>by library name, expecting libraries to have a <b>load.bash</b> entrypoint</dd> 
 

</dl>
<p>For example if your <b>BATS_LIB_PATH</b> is set to <b>~/.bats/libs:/usr/lib/bats</b>, then <b>bats_load_library test_helper</b> would look for existing files with the following paths:</p>
<dl> 
<dt>○</dt> 
<dd><b>~/.bats/libs/test_helper</b></dd> 
<dt>○</dt> 
<dd><b>~/.bats/libs/test_helper/load.bash</b></dd> 
<dt>○</dt> 
<dd><b>/usr/lib/bats/test_helper</b></dd> 
<dt>○</dt> 
<dd><b>/usr/lib/bats/test_helper/load.bash</b></dd> 
 

</dl>
<p>The first existing file in this list will be sourced.</p>
<p>If you want to load only part of a library or the entry point is not named <b>load.bash</b>, you have to include it in the argument: <b>bats_load_library library_name/file_to_load</b> will try</p>
<dl> 
<dt>○</dt> 
<dd><b>~/.bats/libs/library_name/file_to_load</b></dd> 
<dt>○</dt> 
<dd><b>~/.bats/libs/library_name/file_to_load/load.bash</b></dd> 
<dt>○</dt> 
<dd><b>/usr/lib/bats/library_name/file_to_load</b></dd> 
<dt>○</dt> 
<dd><b>/usr/lib/bats/library_name/file_to_load/load.bash</b></dd> 
 

</dl>
<p>Apart from the changed lookup rules, <b>bats_load_library</b> behaves like <b>load</b>.</p>
<p><b>Note</b>: As seen above <b>load.bash</b> is the entry point for libraries and meant to load more files from its directory or other libraries.</p>
<p><b>Note</b>: Obviously, the actual <b>BATS_LIB_PATH</b> is highly dependent on the environment. To maintain a uniform location across systems, (distribution) package maintainers are encouraged to use <b>/usr/lib/bats/</b> as the install path for libraries where possible. However, if the package manager has another preferred location, like <b>npm</b> or <b>brew</b>, you should use this instead.</p> <h2>THE SKIP COMMAND</h2>
<p>Tests can be skipped by using the <b>skip</b> command at the point in a test you wish to skip.</p>
<dl> 
 
<dd> <pre>@test &quot;A test I don´t want to execute for now&quot; {
  skip
  run -0 foo
}</pre> </dd> 
 

</dl>
<p>Optionally, you may include a reason for skipping:</p>
<dl> 
 
<dd> <pre>@test &quot;A test I don´t want to execute for now&quot; {
  skip &quot;This command will return zero soon, but not now&quot;
  run -0 foo
}</pre> </dd> 
 

</dl>
<p>Or you can skip conditionally:</p>
<dl> 
 
<dd> <pre>@test &quot;A test which should run&quot; {
  if [ foo != bar ]; then
    skip &quot;foo isn´t bar&quot;
  fi
  run -0 foo
}</pre> </dd> 
 

</dl> <h2>THE BATS_REQUIRE_MINIMUM_VERSION COMMAND</h2>
<p>Code for newer versions of Bats can be incompatible with older versions. In the best case this will lead to an error message and a failed test suite. In the worst case, the tests will pass erroneously, potentially masking a failure.</p>
<p>Use <b>bats_require_minimum_version &lt;Bats version number&gt;</b> to avoid this. It communicates in a concise manner, that you intend the following code to be run under the given Bats version or higher.</p>
<p>Additionally, this function will communicate the current Bats version floor to subsequent code, allowing e.g. Bats´ internal warning to give more informed warnings.</p>
<p><b>Note</b>: By default, calling <b>bats_require_minimum_version</b> with versions before Bats 1.7.0 will fail regardless of the required version as the function is not available. However, you can use the bats-backports plugin (https://github.com/bats-core/bats-backports) to make your code usable with older versions, e.g. during migration while your CI system is not yet upgraded.</p> <h2>SETUP AND TEARDOWN FUNCTIONS</h2>
<p>You can define special <b>setup</b> and <b>teardown</b> functions which run before and after each test case, respectively. Use these to load fixtures, set up your environment, and clean up when you´re done.</p> <h2>CODE OUTSIDE OF TEST CASES</h2>
<p>You can include code in your test file outside of <b>@test</b> functions. For example, this may be useful if you want to check for dependencies and fail immediately if they´re not present. However, any output that you print in code outside of <b>@test</b>, <b>setup</b> or <b>teardown</b> functions must be redirected to <b>stderr</b> (<b>&gt;&amp;2</b>). Otherwise, the output may cause Bats to fail by polluting the TAP stream on <b>stdout</b>.</p> <h2>SPECIAL VARIABLES</h2>
<p>There are several global variables you can use to introspect on Bats tests:</p>
<dl> 
<dt>○</dt> 
<dd><b>$BATS_TEST_FILENAME</b> is the fully expanded path to the Bats test file.</dd> 
<dt>○</dt> 
<dd><b>$BATS_TEST_DIRNAME</b> is the directory in which the Bats test file is located.</dd> 
<dt>○</dt> 
<dd><b>$BATS_TEST_NAMES</b> is an array of function names for each test case.</dd> 
<dt>○</dt> 
<dd><b>$BATS_TEST_NAME</b> is the name of the function containing the current test case.</dd> 
<dt>○</dt> 
<dd><b>BATS_TEST_NAME_PREFIX</b> will be prepended to the description of each test on stdout and in reports.</dd> 
<dt>○</dt> 
<dd><b>$BATS_TEST_DESCRIPTION</b> is the description of the current test case.</dd> 
<dt>○</dt> 
<dd><b>BATS_TEST_RETRIES</b> is the maximum number of additional attempts that will be made on a failed test before it is finally considered failed. The default of 0 means the test must pass on the first attempt.</dd> 
<dt>○</dt> 
<dd><b>BATS_TEST_TIMEOUT</b> is the number of seconds after which a test (including setup) will be aborted and marked as failed. Updates to this value in <b>setup()</b> or <b>@test</b> cannot change the running timeout countdown, so the latest useful update location is <b>setup_file()</b>.</dd> 
<dt>○</dt> 
<dd><b>$BATS_TEST_NUMBER</b> is the (1-based) index of the current test case in the test file.</dd> 
<dt>○</dt> 
<dd><b>$BATS_SUITE_TEST_NUMBER</b> is the (1-based) index of the current test case in the test suite (over all files).</dd> 
<dt>○</dt> 
<dd><b>$BATS_TMPDIR</b> is the base temporary directory used by bats to create its temporary files / directories. (default: <b>$TMPDIR</b>. If <b>$TMPDIR</b> is not set, <b>/tmp</b> is used.)</dd> 
<dt>○</dt> 
<dd><b>$BATS_RUN_TMPDIR</b> is the location to the temporary directory used by bats to store all its internal temporary files during the tests. (default: <b>$BATS_TMPDIR/bats-run-$BATS_ROOT_PID-XXXXXX</b>)</dd> 
<dt>○</dt> 
<dd><b>$BATS_FILE_EXTENSION</b> (default: <b>bats</b>) specifies the extension of test files that should be found when running a suite (via <b>bats [-r] suite_folder/</b>)</dd> 
<dt>○</dt> 
<dd><b>$BATS_SUITE_TMPDIR</b> is a temporary directory common to all tests of a suite. Could be used to create files required by multiple tests.</dd> 
<dt>○</dt> 
<dd><b>$BATS_FILE_TMPDIR</b> is a temporary directory common to all tests of a test file. Could be used to create files required by multiple tests in the same test file.</dd> 
<dt>○</dt> 
<dd><b>$BATS_TEST_TMPDIR</b> is a temporary directory unique for each test. Could be used to create files required only for specific tests.</dd> 
<dt>○</dt> 
<dd><b>$BATS_VERSION</b> is the version of Bats running the test.</dd> 
 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bash/">bash</a></b>(1), <b><a href="/docs/linux/man/1-bats/">bats</a></b>(1)</p>
