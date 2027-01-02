---
title: "Test::Cmd::Common(3)"
name: "test-cmd-common"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-cmd-common/"
description: "Test::Cmd::Common – module for common Test::Cmd error handling"
---

<p>Test::Cmd::Common – module for common Test::Cmd error handling</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::Cmd::Common;
  $test = Test::Cmd::Common-&gt;new(string =&gt; 'functionality being tested',
                        prog =&gt; 'program_under_test',
                        );
  $test-&gt;run(chdir =&gt; 'subdir', fail =&gt; '$? != 0',
                flags =&gt; '-x', targets =&gt; '.',
                stdout =&gt; &lt;&lt;_EOF_, stderr =&gt; &lt;&lt;_EOF_);
  expected standard output
  _EOF_
  expected error output
  _EOF_
  $test-&gt;subdir('subdir', ...);
  $test-&gt;read(\$contents, 'file');
  $test-&gt;read(\@lines, 'file');
  $test-&gt;write('file', &lt;&lt;_EOF_);
  contents of the file
  _EOF_
  $test-&gt;file_matches();
  $test-&gt;must_exist('file', ['subdir', 'file'], ...);
  $test-&gt;must_not_exist('file', ['subdir', 'file'], ...);
  $test-&gt;copy('src_file', 'dst_file');
  $test-&gt;chmod($mode, 'file', ...);
  $test-&gt;sleep;
  $test-&gt;sleep($seconds);
  $test-&gt;touch('file', ...);
  $test-&gt;unlink('file', ...);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Test::Cmd::Common&quot; module provides a simple, high-level interface for writing tests of executable commands and scripts, especially commands and scripts that interact with the file system. All methods throw exceptions and exit on failure. This makes it unnecessary to add explicit checks for return values, making the test scripts themselves simpler to write and easier to read.</p>
<p>The &quot;Test::Cmd::Common&quot; class is a subclass of Test::Cmd. In essence, &quot;Test::Cmd::Common&quot; is a wrapper that treats common Test::Cmd error conditions as exceptions that terminate the test. You can use &quot;Test::Cmd::Common&quot; directly, or subclass it for your program and add additional (or override) methods to tailor it to your program's specific needs. Alternatively, &quot;Test::Cmd::Common&quot; serves as a useful example of how to define your own Test::Cmd subclass.</p>
<p>The &quot;Test::Cmd::Common&quot; module provides the following importable variables:</p>
<dl> 
<dt>$_exe</dt> 
<dd>The executable file suffix. This value is normally available as $Config{_exe} in Perl version 5.005 and later. The &quot;Test::Cmd::Common&quot; module figures it out via other means in earlier versions.</dd> 
<dt>$_o</dt> 
<dd>The object file suffix. This value is normally available from $Config{_o} in Perl version 5.005 and later. The &quot;Test::Cmd::Common&quot; module figures it out via other means in earlier versions.</dd> 
<dt>$_a</dt> 
<dd>The library file suffix. This value is normally available from as $Config{_a} in Perl version 5.005 and later. The &quot;Test::Cmd::Common&quot; module figures it out via other means in earlier versions.</dd> 
<dt>$_so</dt> 
<dd>The shared library file suffix. This value is normally available as $Config{_so} in Perl version 5.005 and later. The &quot;Test::Cmd::Common&quot; module figures it out via other means in earlier versions.</dd> 
<dt>$_is_win32</dt> 
<dd>A Boolean value that reflects whether the current platform is a Win32 system.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Creates a new test environment object. Any arguments are keyword-value pairs that are passed through to the construct method for the base class from which we inherit our methods (that is, the Test::Cmd class). In the normal case, this should be the program to be tested and a description of the functionality being tested:  <pre>    $test = Test::Cmd::Common-&gt;new(prog =&gt; 'my_program',
                                   string =&gt; 'cool new feature');
    </pre> <p>By default, methods that match actual versus expected output (the &quot;run&quot;, and &quot;file_matches&quot; methods) use an exact match. Tests that require regular expression matches can specify this on initialization of the test environment:</p>  <pre>    $test = Test::Cmd::Common-&gt;new(prog =&gt; 'my_program',
                                   string =&gt; 'cool new feature',
                                   match_sub =&gt; \&amp;Test::Cmd::diff_regex);
    </pre> <p>or by executing the following after initialization of the test environment:</p>  <pre>    $test-&gt;match_sub(\&amp;Test::Cmd::diff_regex);
    </pre> <p>Creates a temporary working directory for the test environment and changes directory to it.</p> <p>Exits NO RESULT if the object can not be created, the temporary working directory can not be created, or the current directory cannot be changed to the temporary working directory.</p> </dd> 
<dt>&quot;run&quot;</dt> 
<dd>Runs the program under test, checking that the test succeeded. Arguments are keyword-value pairs that affect the manner in which the program is executed or the results are evaluated.  <pre>    chdir =&gt; 'subdir'
    fail =&gt; 'failure condition' # default is '$? != 0'
    flags =&gt; 'Cons flags'
    stderr =&gt; 'expected error output'
    stdout =&gt; 'expected standard output'
    targets =&gt; 'targets to build'
    </pre> <p>The test fails if:</p>  <pre>  --  The specified failure condition is met.  The default failure
      condition is '$? != 0', i.e. the program exits unsuccesfully.
      A not-uncommon alternative is:
          $test-&gt;run(fail =&gt; '$? == 0');        # expect failure
      when testing how the program handles errors.
  --  Actual standard output does not match expected standard output
      (if any).  The expected standard output is an array of lines
      or a scalar which will be split on newlines.
  --  Actual error output does not match expected error output (if
      any).  The expected error output is an array of lines or a
      scalar which will be split on newlines.
      This method will test for NO error output by default if no
      expected error output is specified (unlike standard output).
      The error output test may be explicitly suppressed by
      specifying undef as the &quot;expected&quot; error output:
          $test-&gt;run(stderr =&gt; undef);
    </pre> <p>By default, this method performs an exact match of actual vs. expected standard output or error output:</p>  <pre>    $test-&gt;run(stdout =&gt; &lt;&lt;_EOF_, stderr =&gt; _EOF_);
    An expected STDOUT line, which must be matched exactly.
    _EOF_
    One or more expected STDERR lines,
    which must be matched exactly.
    _EOF_
    </pre> <p>Tests that require regular expression matches should be executed using a test environment that calls the &quot;match_sub&quot; method as follows:</p>  <pre>    $test-&gt;match_sub(\&amp;Test::Cmd::diff_regex);
    $test-&gt;run(stdout =&gt; &lt;&lt;_EOF_, stderr =&gt; _EOF_);
    An expected (STDOUT|standard output) line\.
    _EOF_
    One or more expected (STDERR|error output) lines,
    which may contain (regexes|regular expressions)\.
    _EOF_
    </pre> </dd> 
<dt>&quot;subdir&quot;</dt> 
<dd>Creates one or more subdirectories in the temporary working directory. Exits NO RESULT if the number of subdirectories actually created does not match the number expected. For compatibility with its superclass method, returns the number of subdirectories actually created.</dd> 
<dt>&quot;read&quot;</dt> 
<dd>Reads the contents of a file, depositing the contents in the destination referred to by the first argument (a scalar or array reference). If the file name is not an absolute path name, it is relative to the temporary working directory. Exits NO RESULT if the file could not be read for any reason. For compatibility with its superclass method, returns TRUE on success.</dd> 
<dt>&quot;write&quot;</dt> 
<dd>Writes a file with the specified contents. If the file name is not an absolute path name, it is relative to the temporary working directory. Exits NO RESULT if there were any errors writing the file. For compatibility with its superclass method, returns TRUE on success.  <pre>    $test-&gt;write('file', &lt;&lt;_EOF_);
    contents of the file
    _EOF_
    </pre> </dd> 
<dt>&quot;file_matches&quot;</dt> 
<dd>Matches the contents of the specified file (first argument) against the expected contents. The expected contents are an array of lines or a scalar which will be split on newlines. By default, each expected line must match exactly its corresponding line in the file:  <pre>    $test-&gt;file_matches('file', &lt;&lt;_EOF_);
    Line #1.
    Line #2.
    _EOF_
    </pre> <p>Tests that require regular expression matches should be executed using a test environment that calls the &quot;match_sub&quot; method as follows:</p>  <pre>    $test-&gt;match_sub(\&amp;Test::Cmd::diff_regex);
    $test-&gt;file_matches('file', &lt;&lt;_EOF_);
    The (1st|first) line\.
    The (2nd|second) line\.
    _EOF_
    </pre> </dd> 
<dt>&quot;must_exist&quot;</dt> 
<dd>Ensures that the specified files must exist. Files may be specified as an array reference of directory components, in which case the pathname will be constructed by concatenating them. Exits FAILED if any of the files does not exist.</dd> 
<dt>&quot;must_not_exist&quot;</dt> 
<dd>Ensures that the specified files must not exist. Files may be specified as an array reference of directory components, in which case the pathname will be constructed by concatenating them. Exits FAILED if any of the files exists.</dd> 
<dt>&quot;copy&quot;</dt> 
<dd>Copies a file from the source (first argument) to the destination (second argument). Exits NO RESULT if the file could not be copied for any reason.</dd> 
<dt>&quot;chmod&quot;</dt> 
<dd>Changes the permissions of a list of files to the specified mode (first argument). Exits NO RESULT if any file could not be changed for any reason.</dd> 
<dt>&quot;sleep&quot;</dt> 
<dd>Sleeps at least the specified number of seconds. If no number is specified, sleeps at least a minimum number of seconds necessary to advance file time stamps on the current system. Sleeping more seconds is all right. Exits NO RESULT if the time slept was less than specified.</dd> 
<dt>&quot;touch&quot;</dt> 
<dd>Updates the access and modification times of the specified files. Exits NO RESULT if any file could not be modified for any reason.</dd> 
<dt>&quot;unlink&quot;</dt> 
<dd>Removes the specified files. Exits NO RESULT if any file could not be removed for any reason.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The &quot;Test::Cmd::Common&quot; module also uses the &quot;PRESERVE&quot;, &quot;PRESERVE_FAIL&quot;, &quot;PRESERVE_NO_RESULT&quot;, and &quot;PRESERVE_PASS&quot; environment variables from the Test::Cmd module. See the Test::Cmd documentation for details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Test::Cmd.</p>
<p>The most involved example of using the &quot;Test::Cmd::Common&quot; module to test a real-world application is the &quot;cons-test&quot; testing suite for the Cons software construction utility. The suite sub-classes &quot;Test::Cmd::Common&quot; to provide common, application-specific infrastructure across a large number of end-to-end application tests. The suite, and other information about Cons, is available at:</p>

<pre>        http://www.dsmit.com/cons
</pre> <h2>AUTHOR</h2>
<p>Steven Knight, knight@baldmt.com</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Johan Holmberg for asking the question that led to the creation of this package.</p>
<p>The general idea of testing commands in this way, as well as the test reporting of the &quot;pass&quot;, &quot;fail&quot; and &quot;no_result&quot; methods, come from the testing framework invented by Peter Miller for his Aegis project change supervisor. Aegis is an excellent bit of work which integrates creation and execution of regression tests into the software development process. Information about Aegis is available at:</p>

<pre>        http://www.tip.net.au/~millerp/aegis.html
</pre>
