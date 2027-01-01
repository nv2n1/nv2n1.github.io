---
title: "IPC::Run3(3)"
name: "ipc-run3"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-run3/"
description: "IPC::Run3 – run a subprocess with input/output redirection"
---

<p>IPC::Run3 – run a subprocess with input/output redirection</p> <h2>VERSION</h2>
<p>version 0.049</p> <h2>SYNOPSIS</h2>
<pre><code>    use IPC::Run3;    # Exports run3() by default
    run3 \@cmd, \$in, \$out, \$err;</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to run a subprocess and redirect stdin, stdout, and/or stderr to files and perl data structures. It aims to satisfy 99% of the need for using &quot;system&quot;, &quot;qx&quot;, and &quot;open3&quot; with a simple, extremely Perlish API.</p>
<p>Speed, simplicity, and portability are paramount. (That's speed of Perl code; which is often much slower than the kind of buffered I/O that this module uses to spool input to and output from the child command.)</p> <h3>&quot;run3($cmd, $stdin, $stdout, $stderr, \%options)&quot;</h3>
<p>All parameters after $cmd are optional.</p>
<p>The parameters $stdin, $stdout and $stderr indicate how the child's corresponding filehandle (&quot;STDIN&quot;, &quot;STDOUT&quot; and &quot;STDERR&quot;, resp.) will be redirected. Because the redirects come last, this allows &quot;STDOUT&quot; and &quot;STDERR&quot; to default to the parent's by just not specifying them -- a common use case.</p>
<p>&quot;run3&quot; throws an exception if the wrapped &quot;system&quot; call returned -1 or anything went wrong with &quot;run3&quot;'s processing of filehandles. Otherwise it returns true. It leaves $? intact for inspection of exit and wait status.</p>
<p>Note that a true return value from &quot;run3&quot; doesn't mean that the command had a successful exit code. Hence you should always check $?.</p>
<p>See &quot;%options&quot; for an option to handle the case of &quot;system&quot; returning -1 yourself.</p>
<p><i>$cmd</i><i></i></p>
<p>Usually $cmd will be an ARRAY reference and the child is invoked via</p>

<pre>  system @$cmd;
</pre>
<p>But $cmd may also be a string in which case the child is invoked via</p>

<pre>  system $cmd;
</pre>
<p>(cf. &quot;system&quot; in perlfunc for the difference and the pitfalls of using the latter form).</p>
<p><i>$stdin</i><i>, </i><i>$stdout</i><i>, </i><i>$stderr</i><i></i></p>
<p>The parameters $stdin, $stdout and $stderr can take one of the following forms:</p>
<dl> 
<dt>&quot;undef&quot; (or not specified at all)</dt> 
<dd>The child inherits the corresponding filehandle from the parent.  <pre>  run3 \@cmd, $stdin;                   # child writes to same STDOUT and STDERR as parent
  run3 \@cmd, undef, $stdout, $stderr;  # child reads from same STDIN as parent
    </pre> </dd> 
<dt>&quot;\undef&quot;</dt> 
<dd>The child's filehandle is redirected from or to the local equivalent of &quot;/dev/null&quot; (as returned by &quot;File::Spec-&gt;devnull()&quot;).  <pre>  run3 \@cmd, \undef, $stdout, $stderr; # child reads from /dev/null
    </pre> </dd> 
<dt>a simple scalar</dt> 
<dd>The parameter is taken to be the name of a file to read from or write to. In the latter case, the file will be opened via  <pre>  open FH, &quot;&gt;&quot;, ...
    </pre> <p>i.e. it is created if it doesn't exist and truncated otherwise. Note that the file is opened by the parent which will croak in case of failure.</p>  <pre>  run3 \@cmd, \undef, &quot;out.txt&quot;;        # child writes to file &quot;out.txt&quot;
    </pre> </dd> 
<dt>a filehandle (either a reference to a GLOB or an &quot;IO::Handle&quot;)</dt> 
<dd>The filehandle is inherited by the child.  <pre>  open my $fh, &quot;&gt;&quot;, &quot;out.txt&quot;;
  print $fh &quot;prologue\n&quot;;
  ...
  run3 \@cmd, \undef, $fh;              # child writes to $fh
  ...
  print $fh &quot;epilogue\n&quot;;
  close $fh;
    </pre> </dd> 
<dt>a SCALAR reference</dt> 
<dd>The referenced scalar is treated as a string to be read from or written to. In the latter case, the previous content of the string is overwritten.  <pre>  my $out;
  run3 \@cmd, \undef, \$out;           # child writes into string
  run3 \@cmd, \&lt;&lt;EOF;                  # child reads from string (can use &quot;here&quot; notation)
  Input
  to
  child
  EOF
    </pre> </dd> 
<dt>an ARRAY reference</dt> 
<dd>For $stdin, the elements of @$stdin are simply spooled to the child. <p>For $stdout or $stderr, the child's corresponding file descriptor is read line by line (as determined by the current setting of $/) into @$stdout or @$stderr, resp. The previous content of the array is overwritten.</p>  <pre>  my @lines;
  run3 \@cmd, \undef, \@lines;         # child writes into array
    </pre> </dd> 
<dt>a CODE reference</dt> 
<dd>For $stdin, &amp;$stdin will be called repeatedly (with no arguments) and the return values are spooled to the child. &amp;$stdin must signal the end of input by returning &quot;undef&quot;. <p>For $stdout or $stderr, the child's corresponding file descriptor is read line by line (as determined by the current setting of $/) and &amp;$stdout or &amp;$stderr, resp., is called with the contents of the line. Note that there's no end-of-file indication.</p>  <pre>  my $i = 0;
  sub producer {
    return $i &lt; 10 ? &quot;line&quot;.$i++.&quot;\n&quot; : undef;
  }
  run3 \@cmd, \&amp;producer;              # child reads 10 lines
    </pre> <p>Note that this form of redirecting the child's I/O doesn't imply any form of concurrency between parent and child - <b>run3()</b>'s method of operation is the same no matter which form of redirection you specify.</p> </dd>
</dl>
<p>If the same value is passed for $stdout and $stderr, then the child will write both &quot;STDOUT&quot; and &quot;STDERR&quot; to the same filehandle. In general, this means that</p>

<pre>    run3 \@cmd, \undef, &quot;foo.txt&quot;, &quot;foo.txt&quot;;
    run3 \@cmd, \undef, \$both, \$both;
</pre>
<p>will DWIM and pass a single file handle to the child for both &quot;STDOUT&quot; and &quot;STDERR&quot;, collecting all into file &quot;foo.txt&quot; or $both.</p>
<p><i>&quot;\%options&quot;</i><i></i></p>
<p>The last parameter, &quot;\%options&quot;, must be a hash reference if present.</p>
<p>Currently the following keys are supported:</p>
<dl> 
<dt>&quot;binmode_stdin&quot;, &quot;binmode_stdout&quot;, &quot;binmode_stderr&quot;</dt> 
<dd>The value must a &quot;layer&quot; as described in &quot;binmode&quot; in perlfunc. If specified the corresponding parameter $stdin, $stdout or $stderr, resp., operates with the given layer. <p>For backward compatibility, a true value that doesn't start with &quot;:&quot; (e.g. a number) is interpreted as &quot;:raw&quot;. If the value is false or not specified, the default is &quot;:crlf&quot; on Windows and &quot;:raw&quot; otherwise.</p> <p>Don't expect that values other than the built-in layers &quot;:raw&quot;, &quot;:crlf&quot;, and (on newer Perls) &quot;:bytes&quot;, &quot;:utf8&quot;, &quot;:encoding(...)&quot; will work.</p> </dd> 
<dt>&quot;append_stdout&quot;, &quot;append_stderr&quot;</dt> 
<dd>If their value is true then the corresponding parameter $stdout or $stderr, resp., will append the child's output to the existing &quot;contents&quot; of the redirector. This only makes sense if the redirector is a simple scalar (the corresponding file is opened in append mode), a SCALAR reference (the output is appended to the previous contents of the string) or an ARRAY reference (the output is &quot;push&quot;ed onto the previous contents of the array).</dd> 
<dt>&quot;return_if_system_error&quot;</dt> 
<dd>If this is true &quot;run3&quot; does <b>not</b> throw an exception if &quot;system&quot; returns -1 (cf. &quot;system&quot; in perlfunc for possible failure scenarios.), but returns true instead. In this case $? has the value -1 and $! contains the errno of the failing &quot;system&quot; call.</dd>
</dl> <h2>HOW IT WORKS</h2>
<dl> 
<dt>(1)</dt> 
<dd>For each redirector $stdin, $stdout, and $stderr, run3() furnishes a filehandle:</dd>
</dl> <ul> <li>if the redirector already specifies a filehandle it just uses that</li> <li>if the redirector specifies a filename, run3() opens the file in the appropriate mode</li> <li>in all other cases, run3() opens a temporary file (using tempfile)</li>
</ul> 
<dl> 
<dt>(2)</dt> 
<dd>If run3() opened a temporary file for $stdin in step (1), it writes the data using the specified method (either from a string, an array or returned by a function) to the temporary file and rewinds it.</dd> 
<dt>(3)</dt> 
<dd>run3() saves the parent's &quot;STDIN&quot;, &quot;STDOUT&quot; and &quot;STDERR&quot; by duplicating them to new filehandles. It duplicates the filehandles from step (1) to &quot;STDIN&quot;, &quot;STDOUT&quot; and &quot;STDERR&quot;, resp.</dd> 
<dt>(4)</dt> 
<dd>run3() runs the child by invoking system with $cmd as specified above.</dd> 
<dt>(5)</dt> 
<dd>run3() restores the parent's &quot;STDIN&quot;, &quot;STDOUT&quot; and &quot;STDERR&quot; saved in step (3).</dd> 
<dt>(6)</dt> 
<dd>If run3() opened a temporary file for $stdout or $stderr in step (1), it rewinds it and reads back its contents using the specified method (either to a string, an array or by calling a function).</dd> 
<dt>(7)</dt> 
<dd>run3() closes all filehandles that it opened explicitly in step (1).</dd>
</dl>
<p>Note that when using temporary files, run3() tries to amortize the overhead by reusing them (i.e. it keeps them open and rewinds and truncates them before the next operation).</p> <h2>LIMITATIONS</h2>
<p>Often uses intermediate files (determined by File::Temp, and thus by the File::Spec defaults and the TMPDIR env. variable) for speed, portability and simplicity.</p>
<p>Use extreme caution when using &quot;run3&quot; in a threaded environment if concurrent calls of &quot;run3&quot; are possible. Most likely, I/O from different invocations will get mixed up. The reason is that in most thread implementations all threads in a process share the same STDIN/STDOUT/STDERR. Known failures are Perl ithreads on Linux and Win32. Note that &quot;fork&quot; on Win32 is emulated via Win32 threads and hence I/O mix up is possible between forked children here (&quot;run3&quot; is &quot;fork safe&quot; on Unix, though).</p> <h2>DEBUGGING</h2>
<p>To enable debugging use the IPCRUN3DEBUG environment variable to a non-zero integer value:</p>

<pre>  $ IPCRUN3DEBUG=1 myapp
</pre> <h2>PROFILING</h2>
<p>To enable profiling, set IPCRUN3PROFILE to a number to enable emitting profile information to STDERR (1 to get timestamps, 2 to get a summary report at the END of the program, 3 to get mini reports after each run) or to a filename to emit raw data to a file for later analysis.</p> <h2>COMPARISON</h2>
<p>Here's how it stacks up to existing APIs:</p> <h3>compared to system(), &quot;qx''&quot;, &quot;open &quot;...|&quot;&quot;, &quot;open &quot;|...&quot;&quot;</h3>
<ul> <li>better: redirects more than one file descriptor</li> <li>better: returns TRUE on success, FALSE on failure</li> <li>better: throws an error if problems occur in the parent process (or the pre-exec child)</li> <li>better: allows a very perlish interface to Perl data structures and subroutines</li> <li>better: allows 1 word invocations to avoid the shell easily:  <pre> run3 [&quot;foo&quot;];  # does not invoke shell
    </pre> </li> <li>worse: does not return the exit code, leaves it in $?</li>
</ul> <h3>compared to open2(), open3()</h3>
<ul> <li>better: no lengthy, error prone polling/select loop needed</li> <li>better: hides OS dependencies</li> <li>better: allows SCALAR, ARRAY, and CODE references to source and sink I/O</li> <li>better: I/O parameter order is like open3() (not like open2()).</li> <li>worse: does not allow interaction with the subprocess</li>
</ul> <h3>compared to <b>IPC::Run::run()</b></h3>
<ul> <li>better: smaller, lower overhead, simpler, more portable</li> <li>better: no <b>select()</b> loop portability issues</li> <li>better: does not fall prey to Perl closure leaks</li> <li>worse: does not allow interaction with the subprocess (which <b>IPC::Run::run()</b> allows by redirecting subroutines)</li> <li>worse: lacks many features of IPC::Run::run() (filters, pipes, redirects, pty support)</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2003, R. Barrie Slaymaker, Jr., All Rights Reserved</p> <h2>LICENSE</h2>
<p>You may use this module under the terms of the BSD, Artistic, or GPL licenses, any version.</p> <h2>AUTHOR</h2>
<p>Barrie Slaymaker &lt;&quot;barries@slaysys.com&quot;&gt;</p>
<p>Ricardo SIGNES &lt;&quot;rjbs@cpan.org&quot;&gt; performed routine maintenance since 2010, thanks to help from the following ticket and/or patch submitters: Jody Belka, Roderich Schupp, David Morel, Jeff Lavallee, and anonymous others.</p>
