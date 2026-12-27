---
title: "IPC::Open3(3)"
name: "ipc-open3"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-open3/"
description: "IPC::Open3 – open a process for reading, writing, and error handling using open3()"
---

<p>IPC::Open3 – open a process for reading, writing, and error handling using open3()</p> <h2>SYNOPSIS</h2>
<pre><code>    use Symbol 'gensym'; # vivify a separate handle for STDERR
    my $pid = open3(my $chld_in, my $chld_out, my $chld_err = gensym,
                    'some', 'cmd', 'and', 'args');
    # or pass the command through the shell
    my $pid = open3(my $chld_in, my $chld_out, my $chld_err = gensym,
                    'some cmd and args');
    # read from parent STDIN
    # send STDOUT and STDERR to already open handle
    open my $outfile, '&gt;&gt;', 'output.txt' or die "open failed: $!";
    my $pid = open3(['&amp;', *STDIN], ['&amp;', $outfile], undef,
                    'some', 'cmd', 'and', 'args');
    # write to parent STDOUT and STDERR
    my $pid = open3(my $chld_in, ['&amp;', *STDOUT], ['&amp;', *STDERR],
                    'some', 'cmd', 'and', 'args');
    # reap zombie and retrieve exit status
    waitpid( $pid, 0 );
    my $child_exit_status = $? &gt;&gt; 8;</code></pre><h2>DESCRIPTION</h2>
<p>Extremely similar to &quot;open2&quot; from IPC::Open2, &quot;open3&quot; spawns the given command and provides filehandles for interacting with the command's standard I/O streams.</p>

<pre>    my $pid = open3($chld_in, $chld_out, $chld_err, @command_and_args);
</pre>
<p>It connects $chld_in for writing to the child's standard input, $chld_out for reading from the child's standard output, and $chld_err for reading from the child's standard error stream. If $chld_err is false, or the same file descriptor as $chld_out, then &quot;STDOUT&quot; and &quot;STDERR&quot; of the child are on the same filehandle. This means that you cannot pass an uninitialized variable for $chld_err and have &quot;open3&quot; auto-generate a filehandle for you, but gensym from Symbol can be used to vivify a new glob reference; see &quot;SYNOPSIS&quot;. The $chld_in handle will have autoflush turned on.</p>
<p>By default, the filehandles you pass in are used as output parameters. &quot;open3&quot; internally creates three pipes. The write end of the first pipe and the read ends of the other pipes are connected to the command's standard input/output/error, respectively. The corresponding read and write ends are placed in the first three argument to &quot;open3&quot;.</p>
<p>The filehandle arguments can take the following forms:</p>
<ul> <li>An uninitialized variable (technically, either &quot;undef&quot; or the empty string will work): &quot;open3&quot; generates a fresh filehandle and assigns it to the argument, which must be a modifiable variable for this work (otherwise an exception will be raised). <p>This does not work for $chld_err, however: If the $chld_err argument is a false value, the child's error stream is automatically redirected to its standard output.</p> </li> <li>An existing handle in the form of a typeglob like *STDIN or *FOO or a reference to such: &quot;open3&quot; places the filehandle in the &quot;IO&quot; slot of the typeglob, which means the corresponding bareword filehandle (like &quot;STDIN&quot; or &quot;FOO&quot;) can be used for I/O from/to the child process. (If the handle is already open, it is automatically closed first.)</li> <li>A string containing the name of a bareword handle (like 'STDIN' or 'FOO'): Such strings are resolved to typeglobs at runtime and then act like the case described above.</li>
</ul>
<p>However, it is possible to make &quot;open3&quot; use an existing handle directly (as an input argument) and skip the creation of a pipe. To do this, the filehandle argument must have one of the following two forms:</p>
<ul> <li>An array reference like &quot;['&amp;', $fh]&quot;, i.e. the first element is the string '&amp;' and the second element is the existing handle to use in the child process.</li> <li>A string of the form '&lt;&amp;FOO' or '&gt;&amp;FOO', i.e. a string starting with the two characters &quot;&lt;&amp;&quot; (for input) or &quot;&gt;&amp;&quot; (for output), followed by the name of a bareword filehandle. (The string form cannot be used with handles stored in variables.)</li>
</ul>
<p>If you use this form for $chld_in, the filehandle will be closed in the parent process.</p>
<p>The filehandles may also be integers, in which case they are understood as file descriptors.</p>
<p>&quot;open3&quot; returns the process ID of the child process. It doesn't return on failure: it just raises an exception matching &quot;/^open3:/&quot;. However, &quot;exec&quot; failures in the child (such as no such file or permission denied), are just reported to $chld_err under Windows and OS/2, as it is not possible to trap them.</p>
<p>If the child process dies for any reason, the next write to $chld_in is likely to generate a SIGPIPE in the parent, which is fatal by default, So you may wish to handle this signal.</p>
<p>Note: if you specify &quot;-&quot; as the command, in an analogous fashion to &quot;open(my $fh, &quot;-|&quot;)&quot; the child process will just be the forked Perl process rather than an external command. This feature isn't yet supported on Win32 platforms.</p>
<p>&quot;open3&quot; does not wait for and reap the child process after it exits. Except for short programs where it's acceptable to let the operating system take care of this, you need to do this yourself. This is normally as simple as calling &quot;waitpid $pid, 0&quot; when you're done with the process. Failing to do this can result in an accumulation of defunct or &quot;zombie&quot; processes. See &quot;waitpid&quot; in perlfunc for more information.</p>
<p>If you try to read from the child's stdout writer and their stderr writer, you'll have problems with blocking, which means you'll want to use &quot;select&quot; or IO::Select, which means you'd best use &quot;sysread&quot; instead of &quot;readline&quot; for normal stuff.</p>
<p>This is very dangerous, as you may block forever. &quot;open3&quot; assumes it's going to talk to something like <b><a href="/docs/linux/man/1-bc/">bc</a></b>(1), both writing to it and reading from it. This is presumably safe because you &quot;know&quot; that commands like <b><a href="/docs/linux/man/1-bc/">bc</a></b>(1) will read a line at a time and output a line at a time. Programs like <b><a href="/docs/linux/man/1-sort/">sort</a></b>(1) that read their entire input stream first, however, are quite apt to cause deadlock.</p>
<p>The big problem with this approach is that if you don't have control over source code being run in the child process, you can't control what it does with pipe buffering. Thus you can't just open a pipe to &quot;cat -v&quot; and continually read and write a line from it.</p> <h2>See Also</h2>
<dl> 
<dt>IPC::Open2</dt> 
<dd>Like IPC::Open3 but without &quot;STDERR&quot; capture.</dd> 
<dt>IPC::Run</dt> 
<dd>This is a CPAN module that has better error handling and more facilities than IPC::Open3.</dd>
</dl> <h2>WARNING</h2>
<p>The order of arguments differs from that of &quot;open2&quot;.</p>
