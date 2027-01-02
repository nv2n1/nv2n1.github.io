---
title: "Test::Cmd(3)"
name: "test-cmd"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-cmd/"
description: "Test::Cmd – Perl module for portable testing of commands and scripts"
---

<p>Test::Cmd – Perl module for portable testing of commands and scripts</p> <h2>SYNOPSIS</h2>
<p>An example using Test::More with this module to run a command and then test the exit code, standard out, and standard error:</p><pre><code>  use Test::Cmd;
  use Test::More tests =&gt; 3;
  my $test = Test::Cmd-&gt;new( prog =&gt; 'outerr', workdir =&gt; '' );
  $test-&gt;run();
  is( $test-&gt;stdout, "out\n", 'standard out' );
  is( $test-&gt;stderr, "err\n", 'standard error' );
  is( $? &gt;&gt; 8,       1,       'exit status' );</code></pre><p>Where "outerr" is the shell script:</p><pre><code>  $ cat outerr 
  #!/bin/sh
  echo out
  echo &gt;&amp;2 err
  exit 1
  $ chmod +x outerr</code></pre><p>See below for other examples. Otherwise, the full list of available methods is:</p><pre><code>  use Test::Cmd;
  $test = Test::Cmd-&gt;new(prog =&gt; 'program_or_script_to_test',
                        interpreter =&gt; 'script_interpreter',
                        string =&gt; 'identifier_string',
                        workdir =&gt; '',
                        subdir =&gt; 'dir',
                        match_sub =&gt; $code_ref,
                        verbose =&gt; 1);
  $test-&gt;verbose(1);
  $test-&gt;prog('program_or_script_to_test');
  $test-&gt;basename(@suffixlist);
  $test-&gt;interpreter('script_interpreter');
  $test-&gt;string('identifier string');
  $test-&gt;workdir('prefix');
  $test-&gt;workpath('subdir', 'file');
  $test-&gt;subdir('subdir', ...);
  $test-&gt;subdir(['sub', 'dir'], ...);
  $test-&gt;write('file', &lt;&lt;'EOF');
  contents of file
  EOF
  $test-&gt;write(['subdir', 'file'], &lt;&lt;'EOF');
  contents of file
  EOF
  $test-&gt;read(\$contents, 'file');
  $test-&gt;read(\@lines, 'file');
  $test-&gt;read(\$contents, ['subdir', 'file']);
  $test-&gt;read(\@lines, ['subdir', 'file']);
  $test-&gt;writable('dir');
  $test-&gt;writable('dir', $rwflag);
  $test-&gt;writable('dir', $rwflag, \%errors);
  $test-&gt;preserve(condition, ...);
  $test-&gt;cleanup(condition);
  $test-&gt;run(prog =&gt; 'program_or_script_to_test',
                interpreter =&gt; 'script_interpreter',
                chdir =&gt; 'dir', args =&gt; 'arguments', stdin =&gt; &lt;&lt;'EOF');
  input to program
  EOF
  $test-&gt;pass(condition);
  $test-&gt;pass(condition, \&amp;func);
  $test-&gt;fail(condition);
  $test-&gt;fail(condition, \&amp;func);
  $test-&gt;fail(condition, \&amp;func, $caller);
  $test-&gt;no_result(condition);
  $test-&gt;no_result(condition, \&amp;func);
  $test-&gt;no_result(condition, \&amp;func, $caller);
  $test-&gt;stdout;
  $test-&gt;stdout($run_number);
  $test-&gt;stderr;
  $test-&gt;stderr($run_number);
  $test-&gt;match(\@lines, \@matches);
  $test-&gt;match($lines, $matches);
  $test-&gt;match_exact(\@lines, \@matches);
  $test-&gt;match_exact($lines, $matches);
  $test-&gt;match_regex(\@lines, \@regexes);
  $test-&gt;match_regex($lines, $regexes);
  $test-&gt;diff_exact(\@lines, \@matches, \@output);
  $test-&gt;diff_exact($lines, $matches, \@output);
  $test-&gt;diff_regex(\@lines, \@regexes, \@output);
  $test-&gt;diff_regex($lines, $regexes, \@output);
  sub func {
        my ($self, $lines, $matches) = @_;
        # code to match $lines and $matches
  }
  $test-&gt;match_sub(\&amp;func);
  $test-&gt;match_sub(sub { code to match $_[1] and $_[2] });
  $test-&gt;here;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Test::Cmd&quot; module provides a low-level framework for portable automated testing of executable commands and scripts (in any language, not just Perl), especially commands and scripts that interact with the file system.</p>
<p>The &quot;Test::Cmd&quot; module makes no assumptions about what constitutes a successful or failed test. Attempting to read a file that doesn't exist, for example, may or may not be an error, depending on the software being tested.</p>
<p>Consequently, no &quot;Test::Cmd&quot; methods (including the &quot;new()&quot; method) exit, die or throw any other sorts of exceptions (but they all do return useful error indications). Exceptions or other error status should be handled by a higher layer: a subclass of Test::Cmd, or another testing framework such as the Test or Test::Simple Perl modules, or by the test itself.</p>
<p>(That said, see the Test::Cmd::Common module if you want a similar module that provides exception handling, either to use directly in your own tests, or as an example of how to use &quot;Test::Cmd&quot;.)</p>
<p>In addition to running tests and evaluating conditions, the &quot;Test::Cmd&quot; module manages and cleans up one or more temporary workspace directories, and provides methods for creating files and directories in those workspace directories from in-line data (that is, here-documents), allowing tests to be completely self-contained. When used in conjunction with another testing framework, the &quot;Test::Cmd&quot; module can function as a <i>fixture</i> (common startup code for multiple tests) for simple management of command execution and temporary workspaces.</p>
<p>The &quot;Test::Cmd&quot; module inherits File::Spec methods (&quot;file_name_is_absolute()&quot;, &quot;catfile()&quot;, etc.) to support writing tests portably across a variety of operating and file systems.</p>
<p>A &quot;Test::Cmd&quot; environment object is created via the usual invocation:</p>

<pre>    $test = Test::Cmd-&gt;new();
</pre>
<p>Arguments to the &quot;Test::Cmd::new&quot; method are keyword-value pairs that may be used to initialize the object, typically by invoking the same-named method as the keyword.</p> <h2>TESTING FRAMEWORKS</h2>
<p>As mentioned, because the &quot;Test::Cmd&quot; module makes no assumptions about what constitutes success or failure of a test, it can be used to provide temporary workspaces, other file system interaction, or command execution for a variety of testing frameworks. This section describes how to use the &quot;Test::Cmd&quot; with several different higher-layer testing frameworks.</p>
<p>Note that you should <i>not</i> intermix multiple testing frameworks in a single testing script.</p> <h3>&quot;Test::Harness&quot;</h3>
<p>The &quot;Test::Cmd&quot; module may be used in tests that print results in a format suitable for the standard Perl Test::Harness module:</p>

<pre>    use Test::Cmd;
    print &quot;1..5\n&quot;;
    $test = Test::Cmd-&gt;new(prog =&gt; 'test_program', workdir =&gt; '');
    if ($test) { print &quot;ok 1\n&quot;; } else { print &quot;not ok 1\n&quot;; }
    $input = &lt;&lt;_EOF;
    test_program should process this input
    and exit successfully (status 0).
    _EOF_
    $wrote_file = $test-&gt;write('input_file', $input);
    if ($wrote_file) { print &quot;ok 2\n&quot;; } else { print &quot;not ok 2\n&quot;; }
    $test-&gt;run(args =&gt; '-x input_file');
    if ($? == 0) { print &quot;ok 3\n&quot;; } else { print &quot;not ok 3\n&quot;; }
    $wrote_file = $test-&gt;write('input_file', $input);
    if ($wrote_file) { print &quot;ok 4\n&quot;; } else { print &quot;not ok 4\n&quot;; }
    $test-&gt;run(args =&gt; '-y input_file');
    if ($? == 0) { print &quot;ok 5\n&quot;; } else { print &quot;not ok 5\n&quot;; }
</pre>
<p>Several other Perl modules simplify the use of Test::Harness by eliminating the need to hand-code the &quot;print&quot; statements and test numbers. The Test module, the Test::Simple module, and the Test::More module all export an &quot;ok()&quot; subroutine to test conditions. Here is how the above example would look rewritten to use Test::Simple:</p>

<pre>    use Test::Simple tests =&gt; 5;
    use Test::Cmd;
    $test = Test::Cmd-&gt;new(prog =&gt; 'test_program', workdir =&gt; '');
    ok($test, &quot;creating Test::Cmd object&quot;);
    $input = &lt;&lt;_EOF;
    test_program should process this input
    and exit successfully (status 0).
    _EOF_
    $wrote_file = $test-&gt;write('input_file', $input);
    ok($wrote_file, &quot;writing input_file&quot;);
    $test-&gt;run(args =&gt; '-x input_file');
    ok($? == 0, &quot;executing test_program -x input_file&quot;);
    $wrote_file = $test-&gt;write('input_file', $input);
    ok($wrote_file, &quot;writing input_file&quot;);
    $test-&gt;run(args =&gt; '-y input_file');
    ok($? == 0, &quot;executing test_program -y input_file&quot;);
</pre> <h3>&quot;Test::Unit&quot;</h3>
<p>The Perl Test::Unit package provides a procedural testing interface modeled after a testing framework widely used in the eXtreme Programming development methodology. The &quot;Test::Cmd&quot; module can function as part of a Test::Unit fixture that can set up workspaces as needed for a set of tests. This avoids having to repeat code to re-initialize an input file multiple times:</p>

<pre>    use Test::Unit;
    use Test::Cmd;
    
    my $test;
    
    $input = &lt;&lt;'EOF';
    test_program should process this input
    and exit successfully (status 0).
    EOF
    
    sub set_up {
        $test = Test::Cmd-&gt;new(prog =&gt; 'test_program', workdir =&gt; '');
        $test-&gt;write('input_file', $input);
    }
    
    sub test_x {
        my $result = $test-&gt;run(args =&gt; '-x input_file');
        assert($result == 0, &quot;failed test_x\n&quot;);
    }
    
    sub test_y {
        my $result = $test-&gt;run(args =&gt; '-y input_file');
        assert($result == 0, &quot;failed test_y\n&quot;);
    }
    
    create_suite();
    run_suite;
</pre>
<p>Note that, because the &quot;Test::Cmd&quot; module takes care of cleaning up temporary workspaces on exit, there is no need to remove explicitly the workspace in a &quot;tear_down&quot; subroutine. (There may, of course, be other things in the test that need a &quot;tear_down&quot; subroutine.)</p> <h3>Aegis</h3>
<p>Alternatively, the &quot;Test::Cmd&quot; module provides &quot;pass()&quot;, &quot;fail()&quot;, and &quot;no_result()&quot; methods that can be used to provide an appropriate exit status and simple printed indication for a test. These methods terminate the test immediately, reporting &quot;PASSED&quot;, &quot;FAILED&quot;, or &quot;NO RESULT&quot; respectively, and exiting with status 0 (success), 1 or 2 respectively.</p>
<p>The separate &quot;fail()&quot; and &quot;no_result()&quot; methods allow for a distinction between an actual failed test and a test that could not be properly evaluated because of an external condition (such as a full file system or incorrect permissions).</p>
<p>The exit status values happen to match the requirements of the Aegis change management system, and the printed strings are based on existing Aegis conventions. They are not really Aegis-specific, however, and provide a simple, useful starting point if you don't already have another testing framework:</p>

<pre>    use Test::Cmd;
    $test = Test::Cmd-&gt;new(prog =&gt; 'test_program', workdir =&gt; '');
    Test::Cmd-&gt;no_result(! $test);
    $input = &lt;&lt;EOF;
    test_program should process this input
    and exit successfully (status 0).
    EOF
    $wrote_file = $test-&gt;write('input_file', $input);
    $test-&gt;no_result(! $wrote_file);
    $test-&gt;run(args =&gt; '-x input_file');
    $test-&gt;fail($? != 0);
    $wrote_file = $test-&gt;write('input_file', $input);
    $test-&gt;no_result(! $wrote_file);
    $test-&gt;run(args =&gt; '-y input_file');
    $test-&gt;fail($? != 0);
    $test-&gt;pass;
</pre>
<p>Note that the separate Test::Cmd::Common wrapper module can simplify the above example even further by taking care of common exception handling cases within the testing object itself.</p>

<pre>    use Test::Cmd::Common;
    $test = Test::Cmd::Common-&gt;new(prog =&gt; 'test_program', workdir =&gt; '');
    $input = &lt;&lt;EOF;
    test_program should process this input
    and exit successfully (status 0).
    EOF
    $wrote_file = $test-&gt;write('input_file', $input);
    $test-&gt;run(args =&gt; '-x input_file');
    $wrote_file = $test-&gt;write('input_file', $input);
    $test-&gt;run(args =&gt; '-y input_file');
    $test-&gt;pass;
</pre>
<p>See the Test::Cmd::Common module for details.</p> <h2>METHODS</h2>
<p>Methods supported by the &quot;Test::Cmd&quot; module include:</p>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Create a new &quot;Test::Cmd&quot; environment. Arguments with which to initialize the environment are passed in as keyword-value pairs. Fails if a specified temporary working directory or subdirectory cannot be created. Does NOT die or exit on failure, but returns &quot;undef&quot; if the test environment object cannot be created.</dd> 
<dt>&quot;verbose&quot;</dt> 
<dd>Sets the verbose level for the environment object to the specified value.</dd> 
<dt>&quot;prog&quot;</dt> 
<dd>Specifies the executable program or script to be tested. Returns the absolute path name of the current program or script.</dd> 
<dt>&quot;basename&quot;</dt> 
<dd>Returns the basename of the current program or script. Any specified arguments are a list of file suffixes that may be stripped from the basename.</dd> 
<dt>&quot;interpreter&quot;</dt> 
<dd>Specifies the program to be used to interpret &quot;prog&quot; as a script. Returns the current value of &quot;interpreter&quot;.</dd> 
<dt>&quot;string&quot;</dt> 
<dd>Specifies an identifier string for the functionality being tested to be printed on failure or no result.</dd> 
<dt>&quot;workdir&quot;</dt> 
<dd>When an argument is specified, creates a temporary working directory with the specified name. If the argument is a NULL string (''), the directory is named &quot;testcmd&quot; by default, followed by the unique ID of the executing process. <p>Returns the absolute pathname to the temporary working directory, or FALSE if the directory could not be created.</p> </dd> 
<dt>&quot;workpath&quot;</dt> 
<dd>Returns the absolute path name to a subdirectory or file under the current temporary working directory by concatenating the temporary working directory name with the specified arguments.</dd> 
<dt>&quot;subdir&quot;</dt> 
<dd>Creates new subdirectories under the temporary working dir, one for each argument. An argument may be an array reference, in which case the array elements are concatenated together using the &quot;File::Spec-&amp;&quot;catfile&gt; method. Subdirectories multiple levels deep must be created via a separate argument for each level:  <pre>    $test-&gt;subdir('sub', ['sub', 'dir'], [qw(sub dir ectory)]);
    </pre> <p>Returns the number of subdirectories actually created.</p> </dd> 
<dt>&quot;write&quot;</dt> 
<dd>Writes the specified text (second argument) to the specified file name (first argument). The file name may be an array reference, in which case all the array elements except the last are subdirectory names to be concatenated together. The file is created under the temporary working directory. Any subdirectories in the path must already exist.</dd> 
<dt>&quot;read&quot;</dt> 
<dd>Reads the contents of the specified file name (second argument) into the scalar or array referred to by the first argument. The file name may be an array reference, in which case all the array elements except the last are subdirectory names to be concatenated together. The file is assumed to be under the temporary working directory unless it is an absolute path name. <p>Returns TRUE on successfully opening and reading the file, FALSE otherwise.</p> </dd> 
<dt>&quot;writable&quot;</dt> 
<dd>Makes every file and directory within the specified directory tree writable (&quot;rwflag&quot; == TRUE) or not writable (&quot;rwflag&quot; == FALSE). The default is to make the directory tree writable. Optionally fills in the supplied hash reference with a hash of path names that could not have their permissions set appropriately, with the reason why each could not be set.</dd> 
<dt>&quot;preserve&quot;</dt> 
<dd>Arranges for the temporary working directories for the specified &quot;Test::Cmd&quot; environment to be preserved for one or more conditions. If no conditions are specified, arranges for the temporary working directories to be preserved for all conditions.</dd> 
<dt>&quot;cleanup&quot;</dt> 
<dd>Removes any temporary working directories for the specified &quot;Test::Cmd&quot; environment. If the environment variable &quot;PRESERVE&quot; was set when the &quot;Test::Cmd&quot; module was loaded, temporary working directories are not removed. If any of the environment variables &quot;PRESERVE_PASS&quot;, &quot;PRESERVE_FAIL&quot;, or &quot;PRESERVE_NO_RESULT&quot; were set when the &quot;Test::Cmd&quot; module was loaded, then temporary working directories are not removed if the test passed, failed, or had no result, respectively. Temporary working directories are also preserved for conditions specified via the &quot;preserve&quot; method. <p>Typically, this method is not called directly, but is used when the script exits to clean up temporary working directories as appropriate for the exit status.</p> </dd> 
<dt>&quot;run&quot;</dt> 
<dd>Runs a test of the program or script for the test environment. Standard output and error output are saved for future retrieval via the &quot;stdout&quot; and &quot;stderr&quot; methods. <p>Arguments are supplied as keyword-value pairs:</p> </dd>
</dl> <dl> 
<dt>&quot;args&quot;</dt> 
<dd>Specifies the command-line arguments to be supplied to the program or script under test for this run:  <pre>        $test-&gt;run(args =&gt; 'arg1 arg2');
    </pre> </dd> 
<dt>&quot;chdir&quot;</dt> 
<dd>Changes directory to the path specified as the value argument:  <pre>        $test-&gt;run(chdir =&gt; 'xyzzy');
    </pre> <p>If the specified path is not an absolute path name (begins with '/' on Unix systems), then the subdirectory is relative to the temporary working directory for the environment (&quot;$test-&amp;&quot;workdir&gt;). Note that, by default, the &quot;Test::Cmd&quot; module does NOT chdir to the temporary working directory, so to execute the test under the temporary working directory, you must specify an explicit &quot;chdir&quot; to the current directory:</p>  <pre>        $test-&gt;run(chdir =&gt; '.');               # Unix-specific
        $test-&gt;run(chdir =&gt; $test-&gt;curdir);     # portable
    </pre> </dd> 
<dt>&quot;interpreter&quot;</dt> 
<dd>Specifies the program to be used to interpret &quot;prog&quot; as a script, for this run only. This does not change the &quot;$test-&amp;&quot;interpreter&gt; value of the test environment.</dd> 
<dt>&quot;prog&quot;</dt> 
<dd>Specifies the executable program or script to be run, for this run only. This does not change the &quot;$test-&amp;&quot;prog&gt; value of the test environment.</dd> 
<dt>&quot;stdin&quot;</dt> 
<dd>Pipes the specified value (string or array ref) to the program or script under test for this run:  <pre>        $test-&gt;run(stdin =&gt; &lt;&lt;_EOF_);
        input to the program under test
        _EOF_
    </pre> </dd>
</dl> <p>Returns the exit status of the program or script.</p> <dl> 
<dt>&quot;pass&quot;</dt> 
<dd>Exits the test successfully. Reports &quot;PASSED&quot; on the error output and exits with a status of 0. If a condition is supplied, only exits the test if the condition evaluates TRUE. If a function reference is supplied, executes the function before reporting and exiting.</dd> 
<dt>&quot;fail&quot;</dt> 
<dd>Exits the test unsuccessfully. Reports &quot;FAILED test of {string} at line {line} of {file}.&quot; on the error output and exits with a status of 1. If a condition is supplied, only exits the test if the condition evaluates TRUE. If a function reference is supplied, executes the function before reporting and exiting. If a caller level is supplied, prints a simple calling trace N levels deep as part of reporting the failure.</dd> 
<dt>&quot;no_result&quot;</dt> 
<dd>Exits the test with an indeterminate result (the test could not be performed due to external conditions such as, for example, a full file system). Reports &quot;NO RESULT for test of {string} at line {line} of {file}.&quot; on the error output and exits with a status of 2. If a condition is supplied, only exits the test if the condition evaluates TRUE. If a function reference is supplied, executes the function before reporting and exiting. If a caller level is supplied, prints a simple calling trace N levels deep as part of reporting the failure.</dd> 
<dt>&quot;stdout&quot;</dt> 
<dd>Returns the standard output from the specified run number. If there is no specified run number, then returns the standard output of the last run. Returns the standard output as either a scalar or an array of output lines, as appropriate for the calling context. Returns &quot;undef&quot; if there has been no test run.</dd> 
<dt>&quot;stderr&quot;</dt> 
<dd>Returns the error output from the specified run number. If there is no specified run number, then returns the error output of the last run. Returns the error output as either a scalar or an array of output lines, as apporpriate for the calling context. Returns &quot;undef&quot; if there has been no test run.</dd> 
<dt>&quot;match&quot;</dt> 
<dd>Matches one or more input lines against an equal number of expected lines using the currently-registered line-matching function. The default line-matching function is the &quot;match_regex&quot; method, which means that the default is to match lines against regular expressions.</dd> 
<dt>&quot;match_exact&quot;</dt> 
<dd>Compares two arrays of lines for exact matches. The arguments are passed in as either scalars, in which case each is split on newline boundaries, or as array references. An unequal number of lines in the two arrays fails immediately and returns FALSE before any comparisons are performed. <p>Returns TRUE if each line matched its corresponding line in the other array, FALSE otherwise.</p> </dd> 
<dt>&quot;match_regex&quot;</dt> 
<dd>Matches one or more input lines against an equal number of regular expressions. The arguments are passed in as either scalars, in which case each is split on newline boundaries, or as array references. Trailing newlines are stripped from each line and regular expression. An unequal number of lines and regular expressions fails immediately and returns FALSE before any comparisons are performed. Comparison is performed for each entire line, that is, with each regular expression anchored at both the start of line (^) and end of line ($). <p>Returns TRUE if each line matched each regular expression, FALSE otherwise.</p> </dd> 
<dt>&quot;diff_exact&quot;</dt> 
<dd>Diffs two arrays of lines in a manner similar to the UNIX <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) utility. <p>If the Algorithm::DiffOld package is installed on the local system, output describing the differences between the input lines and the matching lines, in <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) format, is saved to the $output array reference. In the diff output, the expected output lines are considered the &quot;old&quot; (left-hand) file, and the actual output is considered the &quot;new&quot; (right-hand) file.</p> <p>If the Algorithm::DiffOld package is <i>not</i> installed on the local system, the Expected and Actual contents are saved as-is to the $output array reference.</p> <p>The &quot;lines&quot; and &quot;matches&quot; arguments are passed in as either scalars, in which case each is split on newline boundaries, or as array references. Trailing newlines are stripped from each line and regular expression.</p> <p>Returns TRUE if each line matched its corresponding line in the expected matches, FALSE otherwise, in order to conform to the conventions of the &quot;match&quot; method.</p> <p>Typical invocation:</p>  <pre>        if (! $test-&gt;diff_exact($test-&gt;stdout,
                                \@expected_lines,
                                \@diff)) {
                print @diff;
        }
    </pre> </dd> 
<dt>&quot;diff_regex&quot;</dt> 
<dd>Diffs one or more input lines against one or more regular expressions in a manner similar to the UNIX <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) utility. <p>If the Algorithm::DiffOld package is installed on the local system, output describing the differences between the input lines and the matching lines, in <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) format, is saved to the $output array reference. In the diff output, the expected output lines are considered the &quot;old&quot; (left-hand) file, and the actual output is considered the &quot;new&quot; (right-hand) file.</p> <p>If the Algorithm::DiffOld package is <i>not</i> installed on the local system, the Expected and Actual contents are saved as-is to the $output array reference.</p> <p>The &quot;lines&quot; and &quot;regexes&quot; arguments are passed in as either scalars, in which case each is split on newline boundaries, or as array references. Trailing newlines are stripped from each line and regular expression. Comparison is performed for each entire line, that is, with each regular expression anchored at both the start of line (^) and end of line ($).</p> <p>Returns TRUE if each line matched each regular expression, FALSE otherwise, in order to conform to the conventions of the &quot;match&quot; method.</p> <p>Typical invocation:</p>  <pre>        if (! $test-&gt;diff_regex($test-&gt;stdout,
                                \@expected_lines,
                                \@diff)) {
                print @diff;
        }
    </pre> </dd> 
<dt>&quot;match_sub&quot;</dt> 
<dd>Registers the specified code reference as the line-matching function to be called by the &quot;match&quot; method. This can be a user-supplied subroutine, or the &quot;match_exact&quot;, &quot;match_regex&quot;, &quot;diff_exact&quot;, or &quot;diff_regex&quot; methods supplied by the &quot;Test::Cmd&quot; module:  <pre>        $test-&gt;match_sub(\&amp;Test::Cmd::match_exact);
        $test-&gt;match_sub(\&amp;Test::Cmd::match_regex);
        $test-&gt;match_sub(\&amp;Test::Cmd::diff_exact);
        $test-&gt;match_sub(\&amp;Test::Cmd::diff_regex);
    </pre> <p>The &quot;match_exact&quot;, &quot;match_regex&quot;, &quot;diff_exact&quot; and &quot;diff_regex&quot; subroutine names are exportable from the &quot;Test::Cmd&quot; module, and may be specified at object initialization:</p>  <pre>        use Test::Cmd qw(match_exact match_regex diff_exact diff_regex);
        $test_exact = Test::Cmd-&gt;new(match_sub =&gt; \&amp;match_exact);
        $test_regex = Test::Cmd-&gt;new(match_sub =&gt; \&amp;match_regex);
        $test_exact = Test::Cmd-&gt;new(match_sub =&gt; \&amp;diff_exact);
        $test_regex = Test::Cmd-&gt;new(match_sub =&gt; \&amp;diff_regex);
    </pre> </dd> 
<dt>&quot;here&quot;</dt> 
<dd>Returns the absolute path name of the current working directory. (This is essentially the same as the &quot;Cwd::cwd&quot; method, except that the &quot;Test::Cmd::here&quot; method preserves the directory separators exactly as returned by the underlying operating-system-dependent method. The &quot;Cwd::cwd&quot; method canonicalizes all directory separators to '/', which makes for consistent path name representations within Perl, but may mess up another program or script to which you try to pass the path name.)</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Several environment variables affect the default values in a newly created &quot;Test::Cmd&quot; environment object. These environment variables must be set when the module is loaded, not when the object is created.</p>
<dl> 
<dt>&quot;PRESERVE&quot;</dt> 
<dd>If set to a true value, all temporary working directories will be preserved on exit, regardless of success or failure of the test. The full path names of all temporary working directories will be reported on error output.</dd> 
<dt>&quot;PRESERVE_FAIL&quot;</dt> 
<dd>If set to a true value, all temporary working directories will be preserved on exit from a failed test. The full path names of all temporary working directories will be reported on error output.</dd> 
<dt>&quot;PRESERVE_NO_RESULT&quot;</dt> 
<dd>If set to a true value, all temporary working directories will be preserved on exit from a test for which there is no result. The full path names of all temporary working directories will be reported on error output.</dd> 
<dt>&quot;PRESERVE_PASS&quot;</dt> 
<dd>If set to a true value, all temporary working directories will be preserved on exit from a successful test. The full path names of all temporary working directories will be reported on error output.</dd> 
<dt>&quot;VERBOSE&quot;</dt> 
<dd>When set to a true value, enables verbose reporting of various internal things (path names, exact command line being executed, etc.).</dd>
</dl> <h2>PORTABLE TESTS</h2>
<p>Although the &quot;Test::Cmd&quot; module is intended to make it easier to write portable tests for portable utilities that interact with file systems, it is still very easy to write non-portable tests if you're not careful.</p>
<p>The best and most comprehensive set of portability guidelines is the standard &quot;Writing portable Perl&quot; document at:</p>

<pre>        http://www.perl.com/pub/doc/manual/html/pod/perlport.html
</pre>
<p>To reiterate one important point from the &quot;WpP&quot; document: Not all Perl programs have to be portable. If the program or script you're testing is UNIX-specific, you can (and should) use the &quot;Test::Cmd&quot; module to write UNIX-specific tests.</p>
<p>That having been said, here are some hints that may help keep your tests portable, if that's a requirement.</p>
<dl> 
<dt>Use the &quot;Test::Cmd-&amp;&quot;here&gt; method for current directory path.</dt> 
<dd>The normal Perl way to fetch the current working directory is to use the &quot;Cwd::cwd&quot; method. Unfortunately, the &quot;Cwd::cwd&quot; method canonicalizes the path name it returns, changing the native directory separators into the forward slashes favored by Perl and UNIX. For most Perl scripts, this makes a great deal of sense and keeps code uncluttered. <p>Passing in a file name that has had its directory separators altered, however, may confuse the command or script under test, or make it difficult to compare output from the command or script with an expected result. The &quot;Test::Cmd::here&quot; method returns the absolute path name of the current working directory, like &quot;Cwd::cwd&quot;, but does not manipulate the returned path in any way.</p> </dd> 
<dt>Use &quot;File::Spec&quot; methods for manipulating path names.</dt> 
<dd>The File::Spec module provides a system-independent interface for manipulating path names. Because the &quot;Test::Cmd&quot; class is a sub-class of the File::Spec class, you can use these methods directly as follows:  <pre>        if (! Test::Cmd-&gt;file_name_is_absolute($prog)) {
                my $prog = Test::Cmd-&gt;catfile(Test::Cmd-&gt;here, $prog);
        }
    </pre> <p>For details about the available methods and their use, see the documentation for the File::Spec module and its sub-modules, especially the File::Spec::Unix modules.</p> </dd> 
<dt>Use &quot;Config&quot; for file-name suffixes, where possible.</dt> 
<dd>The standard Config module provides values that reflect the file-name suffixes on the system for which the Perl executable was built. This provides convenient portability for situations where a file name may have different extensions on different systems:  <pre>        $foo_exe = &quot;foo$Config{_exe}&quot;;
        ok(-f $foo_exe);
    </pre> <p>(Unfortunately, there is no existing $Config value that specifies the suffix for a directly-executable Perl script.)</p> </dd> 
<dt>Avoid generating executable programs or scripts.</dt> 
<dd>How to make a file or script executable varies widely from system to system, some systems using file name extensions to indicate executability, others using a file permission bit. The differences are complicated to accommodate in a portable test script. The easiest way to deal with this complexity is to avoid it if you can. <p>If your test somehow requires executing a script that you generate from the test itself, the best way is to generate the script in Perl and then explicitly feed it to the Perl executable on the local system. To be maximally portable, use the $^X variable instead of hard-coding &quot;perl&quot; into the string you execute:</p>  <pre>        $line = &quot;This is output from the generated perl script.&quot;;
        $test-&gt;write('script', &lt;&lt;EOF);
        print STDOUT &quot;$line\\n&quot;;
        EOF
        $output = `$^X script`;
        ok($output eq &quot;$line\n&quot;);
    </pre> <p>This completely avoids having to make the &quot;script&quot; file itself executable. (Since you're writing your test in Perl, it's safe to assume that Perl itself is executable.)</p> <p>If you must generate a directly-executable script, then use the $Config{'startperl'} variable at the start of the script to generate the appropriate magic that will execute it as a Perl script:</p>  <pre>        use Config;
        $line = &quot;This is output from the generated perl script.&quot;;
        $test-&gt;write('script', &lt;&lt;EOF);
        $Config{'startperl'};
        print STDOUT &quot;$line\\n&quot;;
        EOF
        chdir($test-&gt;workdir);
        chmod(0755, 'script');  # POSIX-SPECIFIC
        $output = `script`;
        ok($output eq &quot;$line\n&quot;);
    </pre> </dd>
</dl>
<p>Addtional hints on writing portable tests are welcome.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Algorithm::DiffOld, File::Find, File::Spec, Test, Test::Cmd::Common, Test::Harness, Test::More, Test::Simple, Test::Unit.</p>
<p>Alternative command-testing modules include:</p>
<p>Test::Exit, Test::Output, or using Capture::Tiny with one of the above test modules, for example Test::More.</p>
<p>A rudimentary page for the &quot;Test::Cmd&quot; module is available at:</p>

<pre>        http://www.baldmt.com/Test-Cmd/
</pre>
<p>The most involved example of using the &quot;Test::Cmd&quot; package to test a real-world application is the &quot;cons-test&quot; testing suite for the Cons software construction utility. The suite uses a sub-class of Test::Cmd::Common (which in turn is a sub-class of &quot;Test::Cmd&quot;) to provide common, application-specific infrastructure across a large number of end-to-end application tests. The suite, and other information about Cons, is available at:</p>

<pre>        http://www.dsmit.com/cons
</pre> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Test-Cmd&gt;</p> <h2>AUTHORS</h2>
<p>Steven Knight, knight@baldmt.com</p>
<p>This module is now being maintained by Neil Bowers &lt;neilb@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1999-2001 Steven Knight. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Greg Spencer for the inspiration to create this package and the initial draft of its implementation as a specific testing package for the Cons software construction utility. Information about Cons is available at:</p>

<pre>        http://www.dsmit.com/cons/
</pre>
<p>The general idea of managing temporary working directories in this way, as well as the test reporting of the &quot;pass&quot;, &quot;fail&quot; and &quot;no_result&quot; methods, come from the testing framework invented by Peter Miller for his Aegis project change supervisor. Aegis is an excellent bit of work which integrates creation and execution of regression tests into the software development process. Information about Aegis is available at:</p>

<pre>        http://www.tip.net.au/~millerp/aegis.html
</pre>
<p>Thanks to Michael Schwern for all of the thoughtful work he's put into Perl's standard testing methodology, including the Test::Simple and Test::More modules, and enhancement and maintenance of the Test and Test::Harness modules. Thanks also to Christian Lemburg for the impressively complete Test::Unit framework of modules. Ideas from both have helped keep &quot;Test::Cmd&quot; flexible enough to be useful in multiple testing frameworks.</p>
