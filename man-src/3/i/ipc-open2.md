---
title: "IPC::Open2(3)"
name: "ipc-open2"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-open2/"
description: "IPC::Open2 – open a process for both reading and writing using open2()"
---

<p>IPC::Open2 – open a process for both reading and writing using open2()</p> <h2>SYNOPSIS</h2>
<pre><code>    use IPC::Open2;
    my $pid = open2(my $chld_out, my $chld_in,
      'some', 'cmd', 'and', 'args');
    # or passing the command through the shell
    my $pid = open2(my $chld_out, my $chld_in, 'some cmd and args');
    # read from parent STDIN and write to already open handle
    open my $outfile, '&gt;', 'outfile.txt' or die "open failed: $!";
    my $pid = open2(['&amp;', $outfile], ['&amp;', *STDIN],
      'some', 'cmd', 'and', 'args');
    # read from already open handle and write to parent STDOUT
    open my $infile, '&lt;', 'infile.txt' or die "open failed: $!";
    my $pid = open2(['&amp;', *STDOUT], ['&amp;', $infile],
      'some', 'cmd', 'and', 'args');
    # reap zombie and retrieve exit status
    waitpid( $pid, 0 );
    my $child_exit_status = $? &gt;&gt; 8;</code></pre><h2>DESCRIPTION</h2>
<p>The open2() function runs the given command and connects $chld_out for reading and $chld_in for writing. It's what you think should work when you try</p>

<pre>    my $pid = open(my $fh, &quot;|cmd args|&quot;);  # ERROR
</pre>
<p>but you have to write it as:</p>

<pre>    my $pid = open2($chld_out, $chld_in, @command_and_args);
</pre>
<p>The $chld_in filehandle will have autoflush turned on.</p>
<p>By default, the filehandles you pass in are used as output parameters. &quot;open2&quot; internally creates two pipes. The write end of the first pipe and the read end of the second pipe are connected to the command's standard output and input, respectively. The corresponding read and write ends are placed in the first and second argument to &quot;open2&quot;.</p>
<p>The filehandle arguments can take the following forms:</p>
<ul> <li>An uninitialized variable (technically, either &quot;undef&quot; or the empty string will work): &quot;open2&quot; generates a fresh filehandle and assigns it to the argument, which must be a modifiable variable for this work (otherwise an exception will be raised).</li> <li>An existing handle in the form of a typeglob like *STDIN or *FOO or a reference to such: &quot;open2&quot; places the filehandle in the &quot;IO&quot; slot of the typeglob, which means the corresponding bareword filehandle (like &quot;STDIN&quot; or &quot;FOO&quot;) can be used for I/O from/to the child process. (If the handle is already open, it is automatically closed first.)</li> <li>A string containing the name of a bareword handle (like 'STDIN' or 'FOO'): Such strings are resolved to typeglobs at runtime and then act like the case described above.</li>
</ul>
<p>However, it is possible to make &quot;open2&quot; use an existing handle directly (as an input argument) and skip the creation of a pipe. To do this, the filehandle argument must have one of the following two forms:</p>
<ul> <li>An array reference like &quot;['&amp;', $fh]&quot;, i.e. the first element is the string '&amp;' and the second element is the existing handle to use in the child process.</li> <li>A string of the form '&lt;&amp;FOO' or '&gt;&amp;FOO', i.e. a string starting with the two characters &quot;&lt;&amp;&quot; (for input) or &quot;&gt;&amp;&quot; (for output), followed by the name of a bareword filehandle. (The string form cannot be used with handles stored in variables.)</li>
</ul>
<p>If you use this form for $chld_in, the filehandle will be closed in the parent process.</p>
<p>&quot;open2&quot; returns the process ID of the child process. It doesn't return on failure: it just raises an exception matching &quot;/^open2:/&quot;. However, &quot;exec&quot; failures in the child are not detected. You'll have to trap SIGPIPE yourself.</p>
<p>&quot;open2&quot; does not wait for and reap the child process after it exits. Except for short programs where it's acceptable to let the operating system take care of this, you need to do this yourself. This is normally as simple as calling &quot;waitpid $pid, 0&quot; when you're done with the process. Failing to do this can result in an accumulation of defunct or &quot;zombie&quot; processes. See &quot;waitpid&quot; in perlfunc for more information.</p>
<p>This whole affair is quite dangerous, as you may block forever. It assumes it's going to talk to something like <b><a href="/docs/linux/man/1-bc/">bc</a></b>(1), both writing to it and reading from it. This is presumably safe because you &quot;know&quot; that commands like <b><a href="/docs/linux/man/1-bc/">bc</a></b>(1) will read a line at a time and output a line at a time. Programs like <b><a href="/docs/linux/man/1-sort/">sort</a></b>(1) that read their entire input stream first, however, are quite apt to cause deadlock.</p>
<p>The big problem with this approach is that if you don't have control over source code being run in the child process, you can't control what it does with pipe buffering. Thus you can't just open a pipe to &quot;cat -v&quot; and continually read and write a line from it.</p>
<p>The IO::Pty and Expect modules from CPAN can help with this, as they provide a real tty (well, a pseudo-tty, actually), which gets you back to line buffering in the invoked command again.</p> <h2>WARNING</h2>
<p>The order of arguments differs from that of &quot;open3&quot; from IPC::Open3.</p> <h2>SEE ALSO</h2>
<p>See IPC::Open3 for an alternative that handles &quot;STDERR&quot; as well. This function is really just a wrapper around &quot;open3&quot;.</p>
