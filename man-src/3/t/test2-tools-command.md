---
title: "Test2::Tools::Command(3)"
name: "test2-tools-command"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-command/"
description: "Test2::Tools::Command – test simple unix commands"
---

<p>Test2::Tools::Command – test simple unix commands</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test2::Tools::Command;
  # test some typical unix tools; implicit checks are that status
  # is 0, and that stdout and stderr are the empty string, unless
  # otherwise specified
  command { args =&gt; [ 'true'        ] };
  command { args =&gt; [ 'false'       ], status =&gt; 1 };
  command { args =&gt; [ 'echo', 'foo' ], stdout =&gt; "foo\n" };
  # subsequent args are prefixed with this
  local @Test2::Tools::Command::command = ( 'perl', '-E' );
  # return values and a variety of the options available
  my ($result, $exit_status, $stdout_ref, $stderr_ref) =
   command { args    =&gt; [ q{say "out";warn "err";kill TERM =&gt; $$} ],
             chdir   =&gt; '/some/dir',
             env     =&gt; { API_KEY =&gt; 42 },
             stdin   =&gt; "printed to program\n",
             stdout  =&gt; qr/out/,
             stderr  =&gt; qr/err/,
             status  =&gt; { code =&gt; 0, signal =&gt; 15, iscore =&gt; 0 },
             timeout =&gt; 7 };
  # check on a $? exit status word from somewhere
  is_exit $?, 42;
  is_exit $?, { code =&gt; 0, signal =&gt; 9, iscore =&gt; 0 };</code></pre><h2>DESCRIPTION</h2>
<p>This module tests that commands given particular arguments result in particular outputs by way of the exit status word, standard output, and standard error. Various parameters to the <b>command</b> function alter exactly how this is done, in addition to variables that can be set.</p>
<p>The commands are expected to be simple, for example filters that maybe accept standard input and respond with some but not too much output. Interactive or otherwise complicated commands will need some other module such as Expect to test them, as will programs that generate too much output.</p>
<p>Also, <b>is_exit</b> is provided to check on the 16-bit exit status word from other code.</p> <h2>VARIABLES</h2>
<p>These are not exported.</p>
<dl> 
<dt><b></b><b>@command</b><b></b></dt> 
<dd>Custom command to prefix any commands run by <b>command</b> with, for example to specify a test program that will be used in many subsequent tests  <pre>  local @Test2::Tools::Command::command = ($^X, '--', 'bin/foo');
  command { args =&gt; [ 'bar', '-c', 'baz' ] };
    </pre> <p>will result in &quot;perl -- bin/foo bar -c baz&quot; being run.</p> <p>If <i>chdir</i> is used, a command that uses a relative path may need to be fully qualified, e.g. with &quot;rel2abs&quot; of File::Spec::Functions.</p> </dd> 
<dt><b></b><b>$timeout</b><b></b></dt> 
<dd>Seconds after which commands will be timed out via &quot;alarm&quot; if a <i>timeout</i> is not given to <b>command</b>. 30 by default.</dd>
</dl> <h2>FUNCTIONS</h2>
<p><b>command</b> is exported by default; this can be disabled by using this module with an empty import list. The test keys are <i>status</i>, <i>stdout</i>, and <i>stderr</i>. The other keys influence how the command is run or change test metadata.</p>
<dl> 
<dt><b>command</b> <i>hashref</i></dt> 
<dd>Runs a command and executes one or more tests on the results, depending on the contents of <i>hashref</i>, which may contain:</dd>
</dl> <dl> 
<dt><i>args</i> =&gt; <i>arrayref</i></dt> 
<dd>List of arguments to run the command with. The argument list will be prefixed by the <b></b><b>@command</b><b></b> variable, if that is set.</dd> 
<dt><i>binmode</i> =&gt; <i>layer</i></dt> 
<dd>If set, <i>layer</i> will be set on the filehandles wired to the command via the &quot;binmode&quot; function. See also open.</dd> 
<dt><i>chdir</i> =&gt; <i>directory</i></dt> 
<dd>Attempt to &quot;chdir&quot; into <i>directory</i> or failing that will throw an exception, by way of File::chdir. <p>A command that uses a relative path may need to be fully qualified, e.g. with &quot;rel2abs&quot; of File::Spec::Functions.</p> </dd> 
<dt><i>env</i> =&gt; <i>hashref</i></dt> 
<dd>Set the environment for the command to include the keys and values present in <i>hashref</i>. This is additive only; environment variables that must not be set must be deleted from %ENV, or the command wrapped with a command that can reset the environment, such as <b><a href="/docs/linux/man/1-env/">env</a></b>(1).</dd> 
<dt><i>name</i> =&gt; <i>string</i></dt> 
<dd>Custom name for the tests. Otherwise, the full command executed is used in the test name, which may not be ideal.</dd> 
<dt><i>munge_signal</i> =&gt; <i>boolean</i></dt> 
<dd>If the signal number of the 16-bit exit status word is not zero, the signal will be munged to have the value 1.</dd> 
<dt><i>munge_status</i> =&gt; <i>boolean</i></dt> 
<dd>If the exit code of the 16-bit exit status word is not zero, the code will be munged to have the value 1. Use this where the program being tested is unpredictable as to what non-zero exit code it will use.</dd> 
<dt><i>status</i> =&gt; <i>code-or-hashref</i></dt> 
<dd>Expect the given value as the 16-bit exit status word. By default 0 for the exit code is assumed. This can be specified in two different forms; the following two are equivalent:  <pre>  status =&gt; 42
  status =&gt; { code =&gt; 42, iscore =&gt; 0, signal =&gt; 0 }
    </pre> <p>Obviously the 16-bit exit status word is decomposed into a hash reference. If the program is instead expected to exit by a SIGPIPE, one might use:</p>  <pre>  status =&gt; { code =&gt; 0, iscore =&gt; 0, signal =&gt; 13 }
    </pre> <p>See also <i>munge_signal</i> and <i>munge_status</i>.</p> </dd> 
<dt><i>stdin</i> =&gt; <i>data</i></dt> 
<dd>If present, <i>data</i> will be printed to the command and then standard input will be closed. Otherwise, nothing is done with standard input.</dd> 
<dt><i>stdout</i> =&gt; <i>qr-or-string</i></dt> 
<dd>Expect that the standard output of the command exactly matches the given string, or if the string is a &quot;qr//&quot; regular expression, that the output matches that expression.</dd> 
<dt><i>stderr</i> =&gt; <i>qr-or-string</i></dt> 
<dd>Expect that the standard err of the command exactly matches the given string, or if the string is a &quot;qr//&quot; regular expression, that the stderr matches that expression.</dd> 
<dt><i>timeout</i> =&gt; <i>seconds</i></dt> 
<dd>Set a custom timeout for the &quot;alarm&quot; call that wraps the command. The variable <b></b><b>$timeout</b><b></b> will be used if this is unset.</dd>
</dl> <p><b>command</b> returns a list consisting of the result of the tests, the original 16-bit exit status word, and scalar references to strings that contain the standard output and standard error of the test program, if any.</p>

<pre>  my ($result, $status, $out_ref, $err_ref) = command { ...
</pre> <dl> 
<dt><b>is_exit</b> <i>status</i> [ <i>code-or-hashref</i> [ <i>test-name</i> ] ]</dt> 
<dd>This routine checks that a 16-bit exit status word (usually by way of the $? variable) conforms to some code or hash reference. The hash reference may contain <i>mungle_signal</i> and <i>munge_status</i> that will turn non-zero signal or codes into 1.  <pre>  is_exit $?, 42;
  is_exit $?, { code =&gt; 0, signal =&gt; 9, iscore =&gt; 0 };
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>None known. There are probably portability problems if you stray from the unix path.</p> <h2>SEE ALSO</h2>
<p>Test2::Suite</p>
<p>Expect may be necessary to test complicated programs.</p>
<p>IPC::Open3 is used to run programs; this may run into portability problems on systems that stray from the way of unix?</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2022 Jeremy Mates</p>
<p>This program is distributed under the (Revised) BSD License: &lt;https://opensource.org/licenses/BSD-3-Clause&gt;</p>
