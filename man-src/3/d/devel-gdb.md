---
title: "Devel::GDB(3)"
name: "devel-gdb"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-gdb/"
description: "Devel::GDB – Open and communicate a gdb session"
---

<p>Devel::GDB – Open and communicate a gdb session</p> <h2>SYNOPSIS</h2>
<pre><code>    use Devel::GDB;
    $gdb = new Devel::GDB();
    print $gdb-&gt;send_cmd('-environment-path');
    print $gdb-&gt;get('info functions');</code></pre><p>The old "get" syntax (of "Devel::GDB-1.23") has been deprecated and will not be supported in future versions. See the documentation of the "get" function for an explanation of why.</p><p>If you really want to use the old syntax, set $Devel::GDB::DEPRECATED to true:</p><pre><code>    use Devel::GDB ;
    $Devel::GDB::DEPRECATED = 1;
    $gdb = new Devel::GDB();
    print $gdb-&gt;get('info functions', $timeout, $prompt, $notyet, $alldone);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Devel::GDB&quot; package provides an interface for communicating with GDB. Internally, it uses the <i>GDB/MI</i> interpreter (see &lt;http://sourceware.org/gdb/current/onlinedocs/gdb_25.html&gt;), which accurately informs the caller of the program state and, through the use of tokens, guarantees that the results returned actually correspond to the request sent. By contrast, GDB's <i>console</i> interpreter returns all responses on &quot;STDOUT&quot;, and thus there is no way to ensure that a particular response corresponds to a particular request.</p>
<p>Therefore, it is obviously preferable to use GDB/MI when programmatically interacting with GDB. This can be done via the &quot;send_cmd&quot; family of functions (&quot;send_cmd&quot;, &quot;send_cmd_excl&quot;, and &quot;send_cmd_async&quot;). There are, however, some cases when there is no GDB/MI command corresponding to a particular console command, or it has not yet been implemented (for example, &quot;-symbol-type&quot;, corresponding to the console command &quot;ptype&quot;, is not yet implemented as of GDB 6.6). In this case, the &quot;get&quot; function provides a workaround by capturing all output sent to the console stream.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>    $gdb = new Devel::GDB( '-use-threads' =&gt; 1 );
                           '-params'      =&gt; $extra_gdb_params );
</pre>
<p>Spawns a new GDB process. In <i>threaded</i> mode, this also spawns a listening thread that asynchronously processes responses from GDB; in <i>non-threaded</i> mode, the caller is responsible for handling asynchronous output (that is, output from GDB that is not directly solicited by a request). See &quot;demux&quot;, &quot;get_reader&quot;, and the &quot;Non-threaded Usage&quot; example for further discussion.</p>
<p>The parameters to the constructor are passed in hash form. The following parameters control how GDB is invoked:</p>
<dl> 
<dt>&quot;-execfile&quot;</dt> 
<dd>The GDB binary to execute; defaults to &quot;gdb&quot;.</dd> 
<dt>&quot;-params&quot;</dt> 
<dd>Pass additional parameters to GDB. The value can be an array reference (preferred) or a string.</dd>
</dl>
<p>The following parameters control how to handle interaction with the <i>inferior</i> <i>process</i>, the program being debugged. The default behavior is to give the inferior process control of the terminal while it is running, returning control to perl when the program is suspended or stopped (emulating the behavior of gdb). However, this only works when &quot;STDIN&quot; is associated with a tty. Two other (mutually exclusive) options are available:</p>
<dl> 
<dt>&quot;-use-tty&quot;</dt> 
<dd>Specify the name of the tty that the inferior process should use for its I/O. Note that this is the path to a tty (e.g. &quot;/dev/pts/123&quot;) and not an &quot;IO::Pty&quot; object. See the example &quot;Debugging Inside an XTerm&quot;.</dd> 
<dt>&quot;-create-expect&quot;</dt> 
<dd>If this value is non-zero, create an &quot;Expect&quot; object (which can be subsequently retrieved by calling &quot;get_expect_obj&quot;); this is useful if you want to programmatically interact with the inferior process. See the example &quot;Programmatically Interacting with the Inferior Process&quot;.</dd>
</dl>
<p>Miscellaneous parameters:</p>
<dl> 
<dt>&quot;-use-threads&quot;</dt> 
<dd>Operate in threaded (1) or non-threaded (0) mode. The default behavior is to enable threaded mode if the &quot;threads&quot; module has been loaded and disable it otherwise. Note that if &quot;-use-threads&quot; is enabled, the caller <b>must</b> call &quot;use threads&quot;, but &quot;-use-threads&quot; can be disabled whether or not &quot;threads&quot; has been loaded. <p>Threaded mode is the easiest to deal with, as it does not require the caller to interact with the GDB filehandles directly; for a simple non-threaded example, see the &quot;Non-threaded Usage&quot; example.</p> </dd> 
<dt>&quot;-readline-fn&quot;</dt> 
<dd>Probably only useful in non-threaded mode, this lets the user specify a callback function $fn to be called when waiting for a response from GDB. It is invoked with one parameter, the &quot;Devel::GDB&quot; instance, and is expected to return one full line of output (or &quot;undef&quot; if EOF was reached). The default implementation uses buffered I/O:  <pre>    $fn = sub { return readline($_[0]-&gt;get_reader); }
    </pre> <p>Typically, in non-threaded mode, the caller will be using &quot;select&quot; to multiplex multiple file streams (e.g. &quot;STDIN&quot; and &quot;get_reader&quot;); in this case, you will likely want to specify a value for &quot;-readline-fn&quot; which, at a minimum, uses &quot;sysread&quot; rather than &quot;readline&quot;.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>send_cmd</dt> 
<dd> <pre>    $response = $gdb-&gt;send_cmd($command)
    </pre> <p>Send $command to GDB, and block until a response is received. In threaded mode, this does not prevent other threads from simultaneously sending requests.</p> <p>The $command can be a GDB/MI command, prefixed with a hyphen (e.g. &quot;-exec-run&quot;) or a console command (&quot;run&quot;). However, the response returned will always be a GDB/MI response, so &quot;$gdb-&gt;send_cmd(&quot;info variables&quot;)&quot; will only return &quot;done&quot;; the actual output you probably wanted will be dumped into the console stream. To execute console commands and capture the output sent back to the console, use &quot;get&quot;.</p> </dd> 
<dt>send_cmd_excl</dt> 
<dd> <pre>    $gdb-&gt;send_cmd_excl($cmd, $before_fn, $after_fn)
    </pre> <p>Send $cmd to GDB in <i>exclusive mode</i>. In threaded mode, this means that other &quot;send_cmd&quot; and &quot;send_cmd_excl&quot; calls will not coincide with this call. In non-threaded mode, this ensures that any pending &quot;send_cmd_async&quot; calls are processed before proceeding.</p> <p>If provided, the $before_fn and $after_fn functions will, respectively, be called before the command is sent (after the exclusive lock is acquired) and after the result has been received (before the exclusive lock is released).</p> </dd> 
<dt>send_cmd_async</dt> 
<dd> <pre>    $gdb-&gt;send_cmd_excl($cmd, $callback_fn)
    </pre> <p><b>Not yet implemented.</b></p> <p>Send $cmd to GDB in <i>async mode</i>. This returns immediately, rather than blocking until a response is received; instead, the $callback_fn callback function is called, with the response as the first argument.</p> <p>This will likely only be supported in non-threaded mode.</p> </dd> 
<dt>get</dt> 
<dd> <pre>    $gdb-&gt;get($command)
    </pre> <p>Issues the $command to GDB, and returns all output sent to the console output stream. Note that there is no way to ensure that the output &quot;belongs&quot; to a particular command, so it is possible that spurious output will be included! In particular, if you call &quot;$gdb-&gt;get($command)&quot; immediately after creating the &quot;Devel::GDB&quot; object, and don't suppress GDB's initialization messages (by passing &quot;-q&quot; to &quot;-params&quot;), some of these messages may end up in the response to &quot;get&quot;.</p> <p>In list context, returns &quot;($buffer, $error)&quot;, with exactly one of the two defined; $buffer is the text captured from the console stream and $error is the GDB/MI error message. In scalar context, only $buffer is returned (&quot;undef&quot; if there was an error).</p> </dd> 
<dt>get (DEPRECATED)</dt> 
<dd> <pre>    $gdb-&gt;get($command, $timeout, $prompt, $notyet, $alldone)
    </pre> <p>This version of &quot;get&quot; is used when $Devel::GDB::DEPRECATED is true, and provides backwards compatibility with older versions of &quot;Devel::GDB&quot;. It is not compatible with any of the new features (e.g. &quot;send_cmd&quot;, threaded mode) and will be removed in future versions.</p> <p>This method is flawed in a number of ways: the semantics of when $notyet is called are unclear, the handling of $timeout is broken, and most importantly, the fact that it allows execution to be interrupted can put the module into an inconsistent state.</p> <p>No new code should use this function.</p> </dd> 
<dt>get_expect_obj</dt> 
<dd>Returns the &quot;Expect&quot; object created by &quot;-create-expect&quot;.</dd> 
<dt>get_reader</dt> 
<dd>Returns the filehandle from which to read GDB responses. <p>In non-threaded mode, the caller will need this filehandle in its &quot;-readline-fn&quot;; in addition, to support asynchronous GDB responses, the caller should pass lines read from this filehandle to &quot;demux&quot;.</p> </dd> 
<dt>demux</dt> 
<dd> <pre>    $gdb-&gt;demux($line)
    </pre> <p>Process a line read from the GDB stream (see &quot;get_reader&quot;). This should only be called in non-threaded mode. (See example: &quot;Non-threaded Usage&quot;)</p> </dd> 
<dt>interrupt</dt> 
<dd>Send SIGINT to the GDB session, interrupting the inferior process (if any).</dd> 
<dt>end</dt> 
<dd>Kills the GDB connection. You <b>must</b> call this to ensure that the GDB process is killed gracefully.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Non-threaded Usage</h3>
<pre>    use Devel::GDB;
    use IO::BufferedSelect;
    my $gdb = new Devel::GDB( '-use-threads' =&gt; 0, 
                              '-readline-fn' =&gt; \&amp;message_loop );
    my $gdb_fh = $gdb-&gt;get_reader;
    my $bs = new IO::BufferedSelect(\*STDIN, $gdb_fh);
    sub message_loop
    {
        my @result = $bs-&gt;read_line($gdb_fh);
        return @result ? $result[0][1] : undef;
    }
    OUTER:
    while(1)
    {
        my @ready = $bs-&gt;read_line();
        foreach( @ready )
        {
            my ($fh, $line) = @$_;
            defined($line) or last OUTER;
            chomp $line;
            if($fh == \*STDIN)
            {
                print STDERR &quot;RECEIVED: $line\n&quot;;
                my $result = $gdb-&gt;get($line);
                last unless defined($result);
                print STDERR $result;
            }
            else
            {
                $gdb-&gt;demux($line);
            }
        }
    }
</pre> <h3>Programmatically Interacting with the Inferior Process</h3>
<p>Here's a simple example that communicates with an inferior process (in this case, &quot;tr&quot;) using the &quot;Expect&quot; module.</p>

<pre>    use strict;
    use warnings;
    use threads;
    use Devel::GDB;
    my $gdb = new Devel::GDB( '-create-expect' =&gt; 1 );
    my $e = $gdb-&gt;get_expect_obj;
    $gdb-&gt;send_cmd(&quot;file tr&quot;);
    $gdb-&gt;send_cmd(&quot;set args a-zA-Z A-Za-z&quot;);
    $gdb-&gt;send_cmd(&quot;-exec-run&quot;);
    $e-&gt;send(&quot;one TWO\n&quot;);
    $e-&gt;send(&quot;ONE two\n&quot;);
    $e-&gt;expect(undef, '-re', '^.+$')
        and $e-&gt;match =~ /^ONE two/
        and print &quot;ok 1\n&quot;
        or die;
    $e-&gt;expect(undef, '-re', '^.+$')
        and $e-&gt;match =~ /^one TWO/
        and print &quot;ok 2\n&quot;
        or die;
    $gdb-&gt;end;
    $e-&gt;slave-&gt;close;
    $e-&gt;expect(undef);
    printf &quot;EXPECT(EOF): %s\n&quot;, $e-&gt;before;
</pre> <h3>Debugging Inside an XTerm</h3>
<p>Here's an example that spawns an xterm and runs the inferior process inside it. Commands are read from STDIN, and responses written to STDERR.</p>

<pre>    use strict;
    use warnings;
    use threads;
    use Devel::GDB;
    use IO::Pty;
    use POSIX;
    sub set_termios_lflag($$$)
    {
        my($fd, $flag, $value) = @_;
        my $termios = new POSIX::Termios;
        $termios-&gt;getattr($fd);
        $termios-&gt;setlflag($value ? ($termios-&gt;getlflag | $flag) : ($termios-&gt;getlflag &amp; ~$flag));
        $termios-&gt;setattr($fd);
        undef $termios;
    }
    my $pty = new IO::Pty;
    # Disable echo temporarily
    set_termios_lflag(fileno($pty), &amp;POSIX::ECHO, 0);
    # Fork an xterm
    unless(my $xterm_pid = fork)
    {
        die &quot;Fork failed&quot; unless defined($xterm_pid);
        # Reopen $fd with close-on-exec disabled
        my $fd  = fileno($pty);
        $^F = $fd &gt; $^F ? $fd : $^F;
        local *MASTER;
        open(MASTER, &quot;&lt;&amp;=$fd&quot;) and $fd == fileno(\*MASTER)
            or die &quot;Failed reopening pty handle&quot;;
        my $cmd = &quot;xterm -Sxx$fd&quot;;
        print &quot;calling exec($cmd)\n&quot;;
        exec($cmd);
        die &quot;exec() failed: $!&quot;;
    }
    # xterm likes to write its window id to the pty; eat it up
    # (echo is disabled so the inferior process doesn't see this output)
    my $window_id = readline($pty-&gt;slave);
    # Now turn echo back on
    set_termios_lflag(fileno($pty), &amp;POSIX::ECHO, 1);
    # No longer need the master (but don't close the slave!)
    close $pty;
    # Create the GDB object, telling the inferior process to use the new xterm's pty
    my $gdb = new Devel::GDB( '-use-tty' =&gt; $pty-&gt;ttyname );
    while(&lt;STDIN&gt;)
    {
        chomp;
        if(/^Z/)
        {
            $gdb-&gt;interrupt;
            next;
        }
        my $result = $gdb-&gt;send_cmd($_);
        last unless defined($result);
        print STDERR &quot;[GDB] $result\n&quot;;
    }
    $gdb-&gt;end;
</pre> <h2>TODO</h2>
<p>There are a number of features that will be made available in future versions of &quot;Devel::GDB&quot;. Among them:</p>
<ul> <li>Finish implementing &quot;send_cmd_async&quot;.</li> <li>Add an interface for redirecting GDB/MI output. Currently, all &quot;out-of-band-records&quot; (see &lt;http://sourceware.org/gdb/current/onlinedocs/gdb_25.html#SEC246&gt;) are redirected to &quot;STDERR&quot;; there should be a facility for callers to specify what to do with each stream.</li> <li>In order to allow full-fledged GDB front-ends to be implemented with this module, we need a more &quot;intelligent&quot; layer above &quot;Devel::GDB&quot;: rather than simply sending commands and receiving their results, the hypothetical &quot;Devel::GDB::HighLevel&quot; module would be aware of the program state; it would know whether or not the inferior process is running, what breakpoints are set, and so forth.</li>
</ul> <h2>SEE ALSO</h2>
<p>Devel::GDB::LowLevel</p> <h2>AUTHORS</h2>
<p>Antal Novak &lt;afn@cpan.org&gt;, Josef Ezra &lt;jezra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007 by Antal Novak &amp; Josef Ezra</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
