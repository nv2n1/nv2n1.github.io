---
title: "Apache::TestUtil(3)"
name: "apache-testutil"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-testutil/"
description: "Apache::TestUtil – Utility functions for writing tests"
---

<p>Apache::TestUtil – Utility functions for writing tests</p> <h2>SYNOPSIS</h2>
<pre><code>  use Apache::Test;
  use Apache::TestUtil;
  ok t_cmp("foo", "foo", "sanity check");
  t_write_file("filename", @content);
  my $fh = t_open_file($filename);
  t_mkdir("/foo/bar");
  t_rmtree("/foo/bar");
  t_is_equal($a, $b);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Apache::TestUtil&quot; automatically exports a number of functions useful in writing tests.</p>
<p>All the files and directories created using the functions from this package will be automatically destroyed at the end of the program execution (via END block). You should not use these functions other than from within tests which should cleanup all the created directories and files at the end of the test.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>t_cmp()</b></dt> 
<dd> <pre>  t_cmp($received, $expected, $comment);
    </pre> <p><b>t_cmp()</b> prints the values of <i>$comment</i><i></i>, <i></i><i>$expected</i><i></i> and <i></i><i>$received</i><i></i>. e.g.:</p>  <pre>  t_cmp(1, 1, &quot;1 == 1?&quot;);
    </pre> <p>prints:</p>  <pre>  # testing : 1 == 1?
  # expected: 1
  # received: 1
    </pre> <p>then it returns the result of comparison of the <i>$expected</i><i></i> and the <i></i><i>$received</i><i></i> variables. Usually, the return value of this function is fed directly to the <b>ok()</b> function, like this:</p>  <pre>  ok t_cmp(1, 1, &quot;1 == 1?&quot;);
    </pre> <p>the third argument (<i>$comment</i><i></i>) is optional, mostly useful for telling what the comparison is trying to do.</p> <p>It is valid to use &quot;undef&quot; as an expected value. Therefore:</p>  <pre>  my $foo;
  t_cmp(undef, $foo, &quot;undef == undef?&quot;);
    </pre> <p>will return a <i>true</i> value.</p> <p>You can compare any two data-structures with <b>t_cmp()</b>. Just make sure that if you pass non-scalars, you have to pass their references. The datastructures can be deeply nested. For example you can compare:</p>  <pre>  t_cmp({1 =&gt; [2..3,{5..8}], 4 =&gt; [5..6]},
        {1 =&gt; [2..3,{5..8}], 4 =&gt; [5..6]},
        &quot;hash of array of hashes&quot;);
    </pre> <p>You can also compare the second argument against the first as a regex. Use the &quot;qr//&quot; function in the second argument. For example:</p>  <pre>  t_cmp(&quot;abcd&quot;, qr/^abc/, &quot;regex compare&quot;);
    </pre> <p>will do:</p>  <pre>  &quot;abcd&quot; =~ /^abc/;
    </pre> <p>This function is exported by default.</p> </dd> 
<dt><b>t_filepath_cmp()</b></dt> 
<dd>This function is used to compare two filepaths via <b>t_cmp()</b>. For non-Win32, it simply uses <b>t_cmp()</b> for the comparison, but for Win32, <b>Win32::GetLongPathName()</b> is invoked to convert the first two arguments to their DOS long pathname. This is useful when there is a possibility the two paths being compared are not both represented by their long or short pathname. <p>This function is exported by default.</p> </dd> 
<dt><b>t_debug()</b></dt> 
<dd> <pre>  t_debug(&quot;testing feature foo&quot;);
  t_debug(&quot;test&quot;, [1..3], 5, {a=&gt;[1..5]});
    </pre> <p><b>t_debug()</b> prints out any datastructure while prepending &quot;#&quot; at the beginning of each line, to make the debug printouts comply with &quot;Test::Harness&quot;'s requirements. This function should be always used for debug prints, since if in the future the debug printing will change (e.g. redirected into a file) your tests won't need to be changed.</p> <p>the special global variable $Apache::TestUtil::DEBUG_OUTPUT can be used to redirect the output from <b>t_debug()</b> and related calls such as <b>t_write_file()</b>. for example, from a server-side test you would probably need to redirect it to STDERR:</p>  <pre>  sub handler {
    plan $r, tests =&gt; 1;
    local $Apache::TestUtil::DEBUG_OUTPUT = \*STDERR;
    t_write_file('/tmp/foo', 'bar');
    ...
  }
    </pre> <p>left to its own devices, <b>t_debug()</b> will collide with the standard HTTP protocol during server-side tests, resulting in a situation both confusing difficult to debug. but STDOUT is left as the default, since you probably don't want debug output under normal circumstances unless running under verbose mode.</p> <p>This function is exported by default.</p> </dd> 
<dt><b>t_write_test_lib()</b></dt> 
<dd> <pre>  t_write_test_lib($filename, @lines)
    </pre> <p><b>t_write_test_lib()</b> creates a new file at <i>$filename</i><i></i> or overwrites the existing file with the content passed in <i></i><i>@lines</i><i></i>. The file is created in a temporary directory which is added to @INC at test configuration time. It is intended to be used for creating temporary packages for testing which can be modified at run time, see the Apache::Reload unit tests for an example.</p> </dd> 
<dt><b>t_write_file()</b></dt> 
<dd> <pre>  t_write_file($filename, @lines);
    </pre> <p><b>t_write_file()</b> creates a new file at <i>$filename</i><i></i> or overwrites the existing file with the content passed in <i></i><i>@lines</i><i></i>. If only the <i></i><i>$filename</i><i></i> is passed, an empty file will be created.</p> <p>If parent directories of $filename don't exist they will be automagically created.</p> <p>The generated file will be automatically deleted at the end of the program's execution.</p> <p>This function is exported by default.</p> </dd> 
<dt><b>t_append_file()</b></dt> 
<dd> <pre>  t_append_file($filename, @lines);
    </pre> <p><b>t_append_file()</b> is similar to <b>t_write_file()</b>, but it doesn't clobber existing files and appends @lines to the end of the file. If the file doesn't exist it will create it.</p> <p>If parent directories of $filename don't exist they will be automagically created.</p> <p>The generated file will be registered to be automatically deleted at the end of the program's execution, only if the file was created by <b>t_append_file()</b>.</p> <p>This function is exported by default.</p> </dd> 
<dt><b>t_write_shell_script()</b></dt> 
<dd> <pre>  Apache::TestUtil::t_write_shell_script($filename, @lines);
    </pre> <p>Similar to <b>t_write_file()</b> but creates a portable shell/batch script. The created filename is constructed from $filename and an appropriate extension automatically selected according to the platform the code is running under.</p> <p>It returns the extension of the created file.</p> </dd> 
<dt><b>t_write_perl_script()</b></dt> 
<dd> <pre>  Apache::TestUtil::t_write_perl_script($filename, @lines);
    </pre> <p>Similar to <b>t_write_file()</b> but creates a executable Perl script with correctly set shebang line.</p> </dd> 
<dt><b>t_open_file()</b></dt> 
<dd> <pre>  my $fh = t_open_file($filename);
    </pre> <p><b>t_open_file()</b> opens a file <i>$filename</i><i></i> for writing and returns the file handle to the opened file.</p> <p>If parent directories of $filename don't exist they will be automagically created.</p> <p>The generated file will be automatically deleted at the end of the program's execution.</p> <p>This function is exported by default.</p> </dd> 
<dt><b>t_mkdir()</b></dt> 
<dd> <pre>  t_mkdir($dirname);
    </pre> <p><b>t_mkdir()</b> creates a directory <i>$dirname</i><i></i>. The operation will fail if the parent directory doesn't exist.</p> <p>If parent directories of $dirname don't exist they will be automagically created.</p> <p>The generated directory will be automatically deleted at the end of the program's execution.</p> <p>This function is exported by default.</p> </dd> 
<dt><b>t_rmtree()</b></dt> 
<dd> <pre>  t_rmtree(@dirs);
    </pre> <p><b>t_rmtree()</b> deletes the whole directories trees passed in <i>@dirs</i><i></i>.</p> <p>This function is exported by default.</p> </dd> 
<dt><b>t_chown()</b></dt> 
<dd> <pre>  Apache::TestUtil::t_chown($file);
    </pre> <p>Change ownership of $file to the test's <i>User</i>/<i>Group</i>. This function is noop on platforms where <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2) is unsupported (e.g. Win32).</p> </dd> 
<dt><b>t_is_equal()</b></dt> 
<dd> <pre>  t_is_equal($a, $b);
    </pre> <p><b>t_is_equal()</b> compares any two datastructures and returns 1 if they are exactly the same, otherwise 0. The datastructures can be nested hashes, arrays, scalars, undefs or a combination of any of these. See <b>t_cmp()</b> for an example.</p> <p>If $b is a regex reference, the regex comparison &quot;$a =~ $b&quot; is performed. For example:</p>  <pre>  t_is_equal($server_version, qr{^Apache});
    </pre> <p>If comparing non-scalars make sure to pass the references to the datastructures.</p> <p>This function is exported by default.</p> </dd> 
<dt><b>t_server_log_error_is_expected()</b></dt> 
<dd>If the handler's execution results in an error or a warning logged to the <i>error_log</i> file which is expected, it's a good idea to have a disclaimer printed before the error itself, so one can tell real problems with tests from expected errors. For example when testing how the package behaves under error conditions the <i>error_log</i> file might be loaded with errors, most of which are expected. <p>For example if a handler is about to generate a run-time error, this function can be used as:</p>  <pre>  use Apache::TestUtil;
  ...
  sub handler {
      my $r = shift;
      ...
      t_server_log_error_is_expected();
      die &quot;failed because ...&quot;;
  }
    </pre> <p>After running this handler the <i>error_log</i> file will include:</p>  <pre>  *** The following error entry is expected and harmless ***
  [Tue Apr 01 14:00:21 2003] [error] failed because ...
    </pre> <p>When more than one entry is expected, an optional numerical argument, indicating how many entries to expect, can be passed. For example:</p>  <pre>  t_server_log_error_is_expected(2);
    </pre> <p>will generate:</p>  <pre>  *** The following 2 error entries are expected and harmless ***
    </pre> <p>If the error is generated at compile time, the logging must be done in the BEGIN block at the very beginning of the file:</p>  <pre>  BEGIN {
      use Apache::TestUtil;
      t_server_log_error_is_expected();
  }
  use DOES_NOT_exist;
    </pre> <p>After attempting to run this handler the <i>error_log</i> file will include:</p>  <pre>  *** The following error entry is expected and harmless ***
  [Tue Apr 01 14:04:49 2003] [error] Can't locate &quot;DOES_NOT_exist.pm&quot;
  in @INC (@INC contains: ...
    </pre> <p>Also see t_server_log_warn_is_expected() which is similar but used for warnings.</p> <p>This function is exported by default.</p> </dd> 
<dt><b>t_server_log_warn_is_expected()</b></dt> 
<dd>t_server_log_warn_is_expected() generates a disclaimer for expected warnings. <p>See the explanation for t_server_log_error_is_expected() for more details.</p> <p>This function is exported by default.</p> </dd> 
<dt><b>t_client_log_error_is_expected()</b></dt> 
<dd>t_client_log_error_is_expected() generates a disclaimer for expected errors. But in contrast to t_server_log_error_is_expected() called by the client side of the script. <p>See the explanation for t_server_log_error_is_expected() for more details.</p> <p>For example the following client script fails to find the handler:</p>  <pre>  use Apache::Test;
  use Apache::TestUtil;
  use Apache::TestRequest qw(GET);
  plan tests =&gt; 1;
  t_client_log_error_is_expected();
  my $url = &quot;/error_document/cannot_be_found&quot;;
  my $res = GET($url);
  ok t_cmp(404, $res-&gt;code, &quot;test 404&quot;);
    </pre> <p>After running this test the <i>error_log</i> file will include an entry similar to the following snippet:</p>  <pre>  *** The following error entry is expected and harmless ***
  [Tue Apr 01 14:02:55 2003] [error] [client 127.0.0.1]
  File does not exist: /tmp/test/t/htdocs/error
    </pre> <p>When more than one entry is expected, an optional numerical argument, indicating how many entries to expect, can be passed. For example:</p>  <pre>  t_client_log_error_is_expected(2);
    </pre> <p>will generate:</p>  <pre>  *** The following 2 error entries are expected and harmless ***
    </pre> <p>This function is exported by default.</p> </dd> 
<dt><b>t_client_log_warn_is_expected()</b></dt> 
<dd>t_client_log_warn_is_expected() generates a disclaimer for expected warnings on the client side. <p>See the explanation for t_client_log_error_is_expected() for more details.</p> <p>This function is exported by default.</p> </dd> 
<dt>t_catfile('a', 'b', 'c')</dt> 
<dd>This function is essentially &quot;File::Spec-&gt;catfile&quot;, but on Win32 will use Win32::GetLongpathName() to convert the result to a long path name (if the result is an absolute file). The function is not exported by default.</dd> 
<dt>t_catfile_apache('a', 'b', 'c')</dt> 
<dd>This function is essentially &quot;File::Spec::Unix-&gt;catfile&quot;, but on Win32 will use Win32::GetLongpathName() to convert the result to a long path name (if the result is an absolute file). It is useful when comparing something to that returned by Apache, which uses a Unix-style specification with forward slashes for directory separators. The function is not exported by default.</dd> 
<dt><b>t_start_error_log_watch()</b>, <b>t_finish_error_log_watch()</b></dt> 
<dd>This pair of functions provides an easy interface for checking the presence or absence of any particular message or messages in the httpd error_log that were generated by the httpd daemon as part of a test suite. It is likely, that you should proceed this with a call to one of the t_*<b>_is_expected()</b> functions.  <pre>  t_start_error_log_watch();
  do_it;
  ok grep {...} t_finish_error_log_watch();
    </pre> <p>Another usage case could be a handler that emits some debugging messages to the error_log. Now, if this handler is called in a series of other test cases it can be hard to find the relevant messages manually. In such cases the following sequence in the test file may help:</p>  <pre>  t_start_error_log_watch();
  GET '/this/or/that';
  t_debug t_finish_error_log_watch();
    </pre> </dd> 
<dt><b>t_start_file_watch()</b></dt> 
<dd> <pre>  Apache::TestUtil::t_start_file_watch('access_log');
    </pre> <p>This function is similar to t_start_error_log_watch() but allows for other files than &quot;error_log&quot; to be watched. It opens the given file and positions the file pointer at its end. Subsequent calls to t_read_file_watch() or t_finish_file_watch() will read lines that have been appended after this call.</p> <p>A file name can be passed as parameter. If omitted or undefined the &quot;error_log&quot; is opened. Relative file name are evaluated relative to the directory containing &quot;error_log&quot;.</p> <p>If the specified file does not exist (yet) no error is returned. It is assumed that it will appear soon. In this case &quot;t_{read,finish}_file_watch()&quot; will open the file silently and read from the beginning.</p> </dd> 
<dt><b>t_read_file_watch()</b>, <b>t_finish_file_watch()</b></dt> 
<dd> <pre>  local $/ = &quot;\n&quot;;
  $line1=Apache::TestUtil::t_read_file_watch('access_log');
  $line2=Apache::TestUtil::t_read_file_watch('access_log');
  @lines=Apache::TestUtil::t_finish_file_watch('access_log');
    </pre> <p>This pair of functions reads the file opened by t_start_error_log_watch().</p> <p>As does the core &quot;readline&quot; function, they return one line if called in scalar context, otherwise all lines until end of file.</p> <p>Before calling &quot;readline&quot; these functions do not set $/ as does &quot;t_finish_error_log_watch&quot;. So, if the file has for example a fixed record length use this:</p>  <pre>  {
    local $/=\$record_length;
    @lines=t_finish_file_watch($name);
  }
    </pre> </dd> 
<dt><b>t_file_watch_for()</b></dt> 
<dd> <pre>  @lines=Apache::TestUtil::t_file_watch_for('access_log',
                                            qr/condition/,
                                            $timeout);
    </pre> <p>This function reads the file from the current position and looks for the first line that matches &quot;qr/condition/&quot;. If no such line could be found until end of file the function pauses and retries until either such a line is found or the timeout (in seconds) is reached.</p> <p>In scalar or void context only the matching line is returned. In list context all read lines are returned with the matching one in last position.</p> <p>The function uses &quot;\n&quot; and end-of-line marker and waits for complete lines.</p> <p>The timeout although it can be specified with sub-second precision is not very accurate. It is simply multiplied by 10. The result is used as a maximum loop count. For the intented purpose this should be good enough.</p> <p>Use this function to check for logfile entries when you cannot be sure that they are already written when the test program reaches the point, for example to check for messages that are written in a PerlCleanupHandler or a PerlLogHandler.</p>  <pre> ok t_file_watch_for 'access_log', qr/expected log entry/, 2;
    </pre> <p>This call reads the &quot;access_log&quot; and waits for maximum 2 seconds for the expected entry to appear.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Stas Bekman &lt;stas@stason.org&gt;, Torsten Förtsch &lt;torsten.foertsch@gmx.net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
