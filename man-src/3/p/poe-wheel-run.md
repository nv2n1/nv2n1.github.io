---
title: "POE::Wheel::Run(3)"
name: "poe-wheel-run"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-wheel-run/"
description: "POE::Wheel::Run – portably run blocking code and programs in subprocesses"
---

<p>POE::Wheel::Run – portably run blocking code and programs in subprocesses</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/perl
  use warnings;
  use strict;
  use POE qw( Wheel::Run );
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start           =&gt; \&amp;on_start,
      got_child_stdout =&gt; \&amp;on_child_stdout,
      got_child_stderr =&gt; \&amp;on_child_stderr,
      got_child_close  =&gt; \&amp;on_child_close,
      got_child_signal =&gt; \&amp;on_child_signal,
    }
  );
  POE::Kernel-&gt;run();
  exit 0;
  sub on_start {
    my $child = POE::Wheel::Run-&gt;new(
      Program =&gt; [ "/bin/ls", "-1", "/" ],
      StdoutEvent  =&gt; "got_child_stdout",
      StderrEvent  =&gt; "got_child_stderr",
      CloseEvent   =&gt; "got_child_close",
    );
    $_[KERNEL]-&gt;sig_child($child-&gt;PID, "got_child_signal");
    # Wheel events include the wheel's ID.
    $_[HEAP]{children_by_wid}{$child-&gt;ID} = $child;
    # Signal events include the process ID.
    $_[HEAP]{children_by_pid}{$child-&gt;PID} = $child;
    print(
      "Child pid ", $child-&gt;PID,
      " started as wheel ", $child-&gt;ID, ".\n"
    );
  }
  # Wheel event, including the wheel's ID.
  sub on_child_stdout {
    my ($stdout_line, $wheel_id) = @_[ARG0, ARG1];
    my $child = $_[HEAP]{children_by_wid}{$wheel_id};
    print "pid ", $child-&gt;PID, " STDOUT: $stdout_line\n";
  }
  # Wheel event, including the wheel's ID.
  sub on_child_stderr {
    my ($stderr_line, $wheel_id) = @_[ARG0, ARG1];
    my $child = $_[HEAP]{children_by_wid}{$wheel_id};
    print "pid ", $child-&gt;PID, " STDERR: $stderr_line\n";
  }
  # Wheel event, including the wheel's ID.
  sub on_child_close {
    my $wheel_id = $_[ARG0];
    my $child = delete $_[HEAP]{children_by_wid}{$wheel_id};
    # May have been reaped by on_child_signal().
    unless (defined $child) {
      print "wid $wheel_id closed all pipes.\n";
      return;
    }
    print "pid ", $child-&gt;PID, " closed all pipes.\n";
    delete $_[HEAP]{children_by_pid}{$child-&gt;PID};
  }
  sub on_child_signal {
    print "pid $_[ARG1] exited with status $_[ARG2].\n";
    my $child = delete $_[HEAP]{children_by_pid}{$_[ARG1]};
    # May have been reaped by on_child_close().
    return unless defined $child;
    delete $_[HEAP]{children_by_wid}{$child-&gt;ID};
  }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Wheel::Run executes a program or block of code in a subprocess, created the usual way: using <b>fork()</b>. The parent process may exchange information with the child over the child's STDIN, STDOUT and STDERR filehandles.</p>
<p>In the parent process, the POE::Wheel::Run object represents the child process. It has methods such as <b>PID()</b> and <b>kill()</b> to query and manage the child process.</p>
<p>POE::Wheel::Run's <b>put()</b> method sends data to the child's STDIN. Child output on STDOUT and STDERR may be dispatched as events within the parent, if requested.</p>
<p>POE::Wheel::Run can also notify the parent when the child has closed its output filehandles. Some programs remain active, but they close their output filehandles to indicate they are done writing.</p>
<p>A more reliable way to detect child exit is to use POE::Kernel's <b>sig_child()</b> method to wait for the wheel's process to be reaped. It is in fact vital to use <b>sig_child()</b> in all circumstances since without it, POE will not try to reap child processes.</p>
<p>Failing to use <b>sig_child()</b> has in the past led to wedged machines. Long-running programs have leaked processes, eventually consuming all available slots in the process table and requiring reboots.</p>
<p>Because process leaks are so severe, POE::Kernel will check for this condition on exit and display a notice if it finds that processes are leaking. Developers should heed these warnings.</p>
<p>POE::Wheel::Run communicates with the child process in a line-based fashion by default. Programs may override this by specifying some other POE::Filter object in &quot;StdinFilter&quot;, &quot;StdoutFilter&quot;, &quot;StdioFilter&quot; and/or &quot;StderrFilter&quot;.</p> <h2>PUBLIC METHODS</h2> <h3>Constructor</h3>
<p>POE::Wheel subclasses tend to perform a lot of setup so that they run lighter and faster. POE::Wheel::Run's constructor is no exception.</p>
<p><i>new</i></p>
<p><b>new()</b> creates and returns a new POE::Wheel::Run object. If it's successful, the object will represent a child process with certain specified qualities. It also provides an OO- and event-based interface for asynchronously interacting with the process.</p>
<p>Conduit</p>
<p>Conduit specifies the inter-process communications mechanism that will be used to pass data between the parent and child process. Conduit may be one of &quot;pipe&quot;, &quot;socketpair&quot;, &quot;inet&quot;, &quot;pty&quot;, or &quot;pty-pipe&quot;. POE::Wheel::Run will use the most appropriate Conduit for the run-time (not the compile-time) operating system, but this varies from one OS to the next.</p>
<p>Internally, POE::Wheel::Run passes the Conduit type to POE::Pipe::OneWay and POE::Pipe::TwoWay. These helper classes were created to make IPC portable and reusable. They do not require the rest of POE.</p>
<p>Three Conduit types use pipes or pipelike inter-process communication: &quot;pipe&quot;, &quot;socketpair&quot; and &quot;inet&quot;. They determine whether the internal IPC uses <b>pipe()</b>, <b>socketpair()</b> or Internet sockets. These Conduit values are passed through to POE::Pipe::OneWay or POE::Pipe::TwoWay internally.</p>
<p>The &quot;pty&quot; conduit type runs the child process under a pseudo-tty, which is created by IO::Pty. Pseudo-ttys (ptys) convince child processes that they are interacting with terminals rather than pipes. This may be used to trick programs like ssh into believing it's secure to prompt for a password, although passphraseless identities might be better for that.</p>
<p>The &quot;pty&quot; conduit cannot separate STDERR from STDOUT, but the &quot;pty-pipe&quot; mode can.</p>
<p>The &quot;pty-pipe&quot; conduit uses a pty for STDIN and STDOUT and a one-way pipe for STDERR. The additional pipe keeps STDERR output separate from STDOUT.</p>
<p>The IO::Pty module is only loaded if &quot;pty&quot; or &quot;pty-pipe&quot; is used. It's not a dependency until it's actually needed.</p>
<p>Winsize</p>
<p>Winsize sets the child process' terminal size. Its value should be an arrayref with four elements. The first two elements must be the number of lines and columns for the child's terminal window, respectively. The second pair of elements describe the terminal's X and Y dimensions in pixels. If the last pair is missing, they will be calculated from the lines and columns using a 9x16 cell size.</p>

<pre>  $_[HEAP]{child} = POE::Wheel::Run-&gt;new(
    # ... among other things ...
    Winsize =&gt; [ 25, 80, 720, 400 ],
  );
</pre>
<p>Winsize is only valid for conduits that use pseudo-ttys: &quot;pty&quot; and &quot;pty-pipe&quot;. Other conduits don't simulate terminals, so they don't have window sizes.</p>
<p>Winsize defaults to the parent process' window size, assuming the parent process has a terminal to query.</p>
<p>CloseOnCall</p>
<p>CloseOnCall, when true, turns on close-on-exec emulation for subprocesses that don't actually call <b>exec()</b>. These would be instances when the child is running a block of code rather than executing an external program. For example:</p>

<pre>  $_[HEAP]{child} = POE::Wheel::Run-&gt;new(
    # ... among other things ...
    CloseOnCall =&gt; 1,
    Program =&gt; \&amp;some_function,
  );
</pre>
<p>CloseOnCall is off (0) by default.</p>
<p>CloseOnCall works by closing all file descriptors greater than $^F in the child process before calling the application's code. For more details, please the discussion of $^F in perlvar.</p>
<p>StdioDriver</p>
<p>StdioDriver specifies a single POE::Driver object to be used for both STDIN and STDOUT. It's equivalent to setting &quot;StdinDriver&quot; and &quot;StdoutDriver&quot; to the same POE::Driver object.</p>
<p>POE::Wheel::Run will create and use a POE::Driver::SysRW driver of one isn't specified. This is by far the most common use case, so it's the default.</p>
<p>StdinDriver</p>
<p>&quot;StdinDriver&quot; sets the POE::Driver used to write to the child process' STDIN IPC conduit. It is almost never needed. Omitting it will allow POE::Wheel::Run to use an internally created POE::Driver::SysRW object.</p>
<p>StdoutDriver</p>
<p>&quot;StdoutDriver&quot; sets the POE::Driver object that will be used to read from the child process' STDOUT conduit. It's almost never needed. If omitted, POE::Wheel::Run will internally create and use a POE::Driver::SysRW object.</p>
<p>StderrDriver</p>
<p>&quot;StderrDriver&quot; sets the driver that will be used to read from the child process' STDERR conduit. As with &quot;StdoutDriver&quot;, it's almost always preferable to let POE::Wheel::Run instantiate its own driver.</p>
<p>CloseEvent</p>
<p>CloseEvent contains the name of an event that the wheel will emit when the child process closes its last open output handle. This is a consistent notification that the child is done sending output. Please note that it does not signal when the child process has exited. Programs should use <b>sig_child()</b> to detect that.</p>
<p>While it is impossible for ErrorEvent or StdoutEvent to happen after CloseEvent, there is no such guarantee for CHLD, which may happen before or after CloseEvent.</p>
<p>In addition to the usual POE parameters, each CloseEvent comes with one of its own:</p>
<p>&quot;ARG0&quot; contains the wheel's unique ID. This can be used to keep several child processes separate when they're managed by the same session.</p>
<p>A sample close event handler:</p>

<pre>  sub close_state {
    my ($heap, $wheel_id) = @_[HEAP, ARG0];
    my $child = delete $heap-&gt;{child}-&gt;{$wheel_id};
    print &quot;Child &quot;, $child-&gt;PID, &quot; has finished.\n&quot;;
  }
</pre>
<p>ErrorEvent</p>
<p>ErrorEvent contains the name of an event to emit if something fails. It is optional; if omitted, the wheel will not notify its session if any errors occur. However, POE::Wheel::Run-&gt;<b>new()</b> will still throw an exception if it fails.</p>
<p>&quot;ARG0&quot; contains the name of the operation that failed. It may be 'read', 'write', 'fork', 'exec' or the name of some other function or task. The actual values aren't yet defined. They will probably not correspond so neatly to Perl builtin function names.</p>
<p>&quot;ARG1&quot; and &quot;ARG2&quot; hold numeric and string values for $!, respectively. &quot;$!&quot; will eq &quot;&quot; for read error 0 (child process closed the file handle).</p>
<p>&quot;ARG3&quot; contains the wheel's unique ID.</p>
<p>&quot;ARG4&quot; contains the name of the child filehandle that has the error. It may be &quot;STDIN&quot;, &quot;STDOUT&quot;, or &quot;STDERR&quot;. The sense of &quot;ARG0&quot; will be the opposite of what you might normally expect for these handles. For example, POE::Wheel::Run will report a &quot;read&quot; error on &quot;STDOUT&quot; because it tried to read data from the child's STDOUT handle.</p>
<p>A sample error event handler:</p>

<pre>  sub error_state {
    my ($operation, $errnum, $errstr, $wheel_id) = @_[ARG0..ARG3];
    $errstr = &quot;remote end closed&quot; if $operation eq &quot;read&quot; and !$errnum;
    warn &quot;Wheel $wheel_id generated $operation error $errnum: $errstr\n&quot;;
  }
</pre>
<p>Note that unless you deactivate the signal pipe, you might also see &quot;EIO&quot; (5) error during read operations.</p>
<p>StdinEvent</p>
<p>StdinEvent contains the name of an event that Wheel::Run emits whenever everything queued by its <b>put()</b> method has been flushed to the child's STDIN handle. It is the equivalent to POE::Wheel::ReadWrite's FlushedEvent.</p>
<p>StdinEvent comes with only one additional parameter: &quot;ARG0&quot; contains the unique ID for the wheel that sent the event.</p>
<p>StdoutEvent</p>
<p>StdoutEvent contains the name of an event that Wheel::Run emits whenever the child process writes something to its STDOUT filehandle. In other words, whatever the child prints to STDOUT, the parent receives a StdoutEvent---provided that the child prints something compatible with the parent's StdoutFilter.</p>
<p>StdoutEvent comes with two parameters. &quot;ARG0&quot; contains the information that the child wrote to STDOUT. &quot;ARG1&quot; holds the unique ID of the wheel that read the output.</p>

<pre>  sub stdout_state {
    my ($heap, $input, $wheel_id) = @_[HEAP, ARG0, ARG1];
    print &quot;Child process in wheel $wheel_id wrote to STDOUT: $input\n&quot;;
  }
</pre>
<p>StderrEvent</p>
<p>StderrEvent behaves exactly as StdoutEvent, except for data the child process writes to its STDERR filehandle.</p>
<p>StderrEvent comes with two parameters. &quot;ARG0&quot; contains the information that the child wrote to STDERR. &quot;ARG1&quot; holds the unique ID of the wheel that read the output.</p>

<pre>  sub stderr_state {
    my ($heap, $input, $wheel_id) = @_[HEAP, ARG0, ARG1];
    print &quot;Child process in wheel $wheel_id wrote to STDERR: $input\n&quot;;
  }
</pre>
<p>RedirectStdout</p>
<p>This is a filehandle or filename to which standard output will be redirected. It is an error to use this option together with StdoutEvent. This is useful in case your program needs to have standard I/O, but do not actually care for its contents to be visible to the parent.</p>
<p>RedirectStderr</p>
<p>Just like RedirectStdout, but with standard error. It is an error to use this together with StderrEvent</p>
<p>RedirectStdin</p>
<p>This is a filehandle or filename which the child process will use as its standard input. It is an error to use this option with StdinEvent</p>
<p>RedirectOutput</p>
<p>This will redirect stderr and stdout to the same filehandle. This is equivalent to do doing something like</p>

<pre>  $ something &gt; /path/to/output 2&gt;&amp;1
</pre>
<p>in bourne shell.</p>
<p>NoStdin</p>
<p>While output filehandles will be closed if there are no events to be received on them, stdin is open by default - because lack of an event handler does not necessarily mean there is no desired input stream. This option explicitly disables the creation of an IPC stdin conduit.</p>
<p>StdioFilter</p>
<p>StdioFilter, if used, must contain an instance of a POE::Filter subclass. This filter describes how the parent will format <b>put()</b> data for the child's STDIN, and how the parent will parse the child's STDOUT.</p>
<p>If STDERR will also be parsed, then a separate StderrFilter will also be needed.</p>
<p>StdioFilter defaults to a POE::Filter::Line instance, but only if both StdinFilter and StdoutFilter are not specified. If either StdinFilter or StdoutFilter is used, then StdioFilter is illegal.</p>
<p>StdinFilter</p>
<p>StdinFilter may be used to specify a particular STDIN serializer that is different from the STDOUT parser. If specified, it conflicts with StdioFilter. StdinFilter's value, if specified, must be an instance of a POE::Filter subclass.</p>
<p>Without a StdinEvent, StdinFilter is illegal.</p>
<p>StdoutFilter</p>
<p>StdoutFilter may be used to specify a particular STDOUT parser that is different from the STDIN serializer. If specified, it conflicts with StdioFilter. StdoutFilter's value, if specified, must be an instance of a POE::Filter subclass.</p>
<p>Without a StdoutEvent, StdoutFilter is illegal.</p>
<p>StderrFilter</p>
<p>StderrFilter may be used to specify a filter for a child process' STDERR output. If omitted, POE::Wheel::Run will create and use its own POE::Filter::Line instance, but only if a StderrEvent is specified.</p>
<p>Without a StderrEvent, StderrFilter is illegal.</p>
<p>Group</p>
<p>Group contains a numeric group ID that the child process should run within. By default, the child process will run in the same group as the parent.</p>
<p>Group is not fully portable. It may not work on systems that have no concept of user groups. Also, the parent process may need to run with elevated privileges for the child to be able to change groups.</p>
<p>User</p>
<p>User contains a numeric user ID that should own the child process. By default, the child process will run as the same user as the parent.</p>
<p>User is not fully portable. It may not work on systems that have no concept of users. Also, the parent process may need to run with elevated privileges for the child to be able to change users.</p>
<p>NoSetSid</p>
<p>When true, NoSetSid disables <b>setsid()</b> in the child process. By default, the child process calls <b>setsid()</b> is called so that it may execute in a separate UNIX session.</p>
<p>This option is deprecated. As IO::Pty uses setsid() this module has no control on whether it is invoked or not.</p>
<p>NoSetPgrp</p>
<p>When true, NoSetPgrp disables <b>setprgp()</b> in the child process. By default, the child process calls <b>setpgrp()</b> to change its process group, if the OS supports that.</p>
<p><b>setsid()</b> is used instead of <b>setpgrp()</b> if Conduit is pty or pty-pipe. See &quot;NoSetSid&quot;.</p>
<p>Priority</p>
<p>Priority adjusts the child process' niceness or priority level, depending on which (if any) the underlying OS supports. Priority contains a numeric offset which will be added to the parent's priority to determine the child's.</p>
<p>The priority offset may be negative, which in UNIX represents a higher priority. However UNIX requires elevated privileges to increase a process' priority.</p>
<p>Program</p>
<p>Program specifies the program to <b>exec()</b> or the block of code to run in the child process. Program's type is significant.</p>
<p>If Program holds a scalar, its value will be executed as exec($program). Shell metacharacters are significant, per exec(SCALAR) semantics.</p>
<p>If Program holds an array reference, it will executed as exec(@$program). As per exec(ARRAY), shell metacharacters will not be significant.</p>
<p>If Program holds a code reference, that code will be called in the child process. This mode allows POE::Wheel::Run to execute long-running internal code asynchronously, while the usual modes execute external programs. The child process will exit after that code is finished, in such a way as to avoid DESTROY and END block execution. See &quot;Coderef Execution Side Effects&quot; for more details.</p>
<p>perlfunc has more information about <b>exec()</b> and the different ways to call it.</p>
<p>Please avoid calling <b>exit()</b> explicitly when executing a subroutine. The child process inherits all objects from the parent, including ones that may perform side effects. POE::Wheel::Run takes special care to avoid object destructors and END blocks in the child process, but calling <b>exit()</b> will trigger them.</p>
<p>ProgramArgs</p>
<p>If specified, ProgramArgs should refer to a list of parameters for the program being run.</p>

<pre>  my @parameters = qw(foo bar baz);  # will be passed to Program
  ProgramArgs =&gt; \@parameters;
</pre> <h3>event EVENT_TYPE =&gt; EVENT_NAME, ...</h3>
<p><b>event()</b> allows programs to change the events that Wheel::Run emits when certain activities occurs. EVENT_TYPE may be one of the event parameters described in POE::Wheel::Run's constructor.</p>
<p>This example changes the events that $wheel emits for STDIN flushing and STDOUT activity:</p>

<pre>  $wheel-&gt;event(
    StdinEvent  =&gt; 'new-stdin-event',
    StdoutEvent =&gt; 'new-stdout-event',
  );
</pre>
<p>Undefined EVENT_NAMEs disable events.</p> <h3>put RECORDS</h3>
<p><b>put()</b> queues up a list of RECORDS that will be sent to the child process' STDIN filehandle. These records will first be serialized according to the wheel's StdinFilter. The serialized RECORDS will be flushed asynchronously once the current event handler returns.</p> <h3>get_stdin_filter</h3>
<p><b>get_stind_filter()</b> returns the POE::Filter object currently being used to serialize <b>put()</b> records for the child's STDIN filehandle. The return object may be used according to its own interface.</p> <h3>get_stdout_filter</h3>
<p><b>get_stdout_filter()</b> returns the POE::Filter object currently being used to parse what the child process writes to STDOUT.</p> <h3>get_stderr_filter</h3>
<p><b>get_stderr_filter()</b> returns the POE::Filter object currently being used to parse what the child process writes to STDERR.</p> <h3>set_stdio_filter FILTER_OBJECT</h3>
<p>Set StdinFilter and StdoutFilter to the same new FILTER_OBJECT. Unparsed STDOUT data will be parsed later by the new FILTER_OBJECT. However, data already <b>put()</b> will remain serialized by the old filter.</p> <h3>set_stdin_filter FILTER_OBJECT</h3>
<p>Set StdinFilter to a new FILTER_OBJECT. Data already <b>put()</b> will remain serialized by the old filter.</p> <h3>set_stdout_filter FILTER_OBJECT</h3>
<p>Set StdoutFilter to a new FILTER_OBJECT. Unparsed STDOUT data will be parsed later by the new FILTER_OBJECT.</p> <h3>set_stderr_filter FILTER_OBJECT</h3>
<p>Set StderrFilter to a new FILTER_OBJECT. Unparsed STDERR data will be parsed later by the new FILTER_OBJECT.</p> <h3>pause_stdout</h3>
<p>Pause reading of STDOUT from the child. The child process may block if the STDOUT IPC conduit fills up. Reading may be resumed with <b>resume_stdout()</b>.</p> <h3>pause_stderr</h3>
<p>Pause reading of STDERR from the child. The child process may block if the STDERR IPC conduit fills up. Reading may be resumed with <b>resume_stderr()</b>.</p> <h3>resume_stdout</h3>
<p>Resume reading from the child's STDOUT filehandle. This is only meaningful if <b>pause_stdout()</b> has been called and remains in effect.</p> <h3>resume_stderr</h3>
<p>Resume reading from the child's STDERR filehandle. This is only meaningful if <b>pause_stderr()</b> has been called and remains in effect.</p> <h3>shutdown_stdin</h3>
<p><b>shutdown_stdin()</b> closes the child process' STDIN and stops the wheel from reporting StdinEvent. It is extremely useful for running utilities that expect to receive EOF on STDIN before they respond.</p> <h3>ID</h3>
<p><b>ID()</b> returns the wheel's unique ID. Every event generated by a POE::Wheel::Run object includes a wheel ID so that it can be matched to the wheel that emitted it. This lets a single session manage several wheels without becoming confused about which one generated what event.</p>
<p><b>ID()</b> is not the same as <b>PID()</b>.</p> <h3>PID</h3>
<p><b>PID()</b> returns the process ID for the child represented by the POE::Wheel::Run object. It's often used as a parameter to <b>sig_child()</b>.</p>
<p><b>PID()</b> is not the same as <b>ID()</b>.</p> <h3>kill SIGNAL</h3>
<p>POE::Wheel::Run's <b>kill()</b> method sends a SIGNAL to the child process the object represents. <b>kill()</b> is often used to force a reluctant program to terminate. SIGNAL is one of the operating signal names present in %SIG.</p>
<p><b>kill()</b> returns the number of processes successfully signaled: 1 on success, or 0 on failure, since the POE::Wheel::Run object only affects at most a single process.</p>
<p><b>kill()</b> sends SIGTERM if SIGNAL is undef or omitted.</p> <h3>get_driver_out_messages</h3>
<p><b>get_driver_out_messages()</b> returns the number of <b>put()</b> records remaining in whole or in part in POE::Wheel::Run's POE::Driver output queue. It is often used to tell whether the wheel has more input for the child process.</p>
<p>In most cases, StdinEvent may be used to trigger activity when all data has been sent to the child process.</p> <h3>get_driver_out_octets</h3>
<p><b>get_driver_out_octets()</b> returns the number of serialized octets remaining in POE::Wheel::Run's POE::Driver output queue. It is often used to tell whether the wheel has more input for the child process.</p> <h2>TIPS AND TRICKS</h2> <h3>MSWin32 Support</h3>
<p>In the past POE::Wheel::Run did not support MSWin32 and users had to use custom work-arounds. Then Chris Williams ( BINGOS ) arrived and saved the day with his POE::Wheel::Run::Win32 module. After some testing, it was decided to merge the win32 code into POE::Wheel::Run. Everyone was happy!</p>
<p>However, after some investigation Apocalypse ( APOCAL ) found out that in some situations it still didn't behave properly. The root cause was that the win32 code path in POE::Wheel::Run didn't exit cleanly. This means DESTROY and END blocks got executed! After talking with more people, the solution was not pretty.</p>
<p>The problem is that there is no equivalent of <b>POSIX::_exit()</b> for MSWin32. Hopefully, in a future version of Perl this can be fixed! In the meantime, POE::Wheel::Run will use <b>CORE::kill()</b> to terminate the child. However, this comes with a caveat: you will leak around 1KB per exec. The code has been improved so the chance of this happening has been reduced.</p>
<p>As of now the most reliable way to trigger this is to exec an invalid binary. The definition of &quot;invalid binary&quot; depends on different things, but what it means is that Win32::Job-&gt;<b>spawn()</b> failed to run. This will force POE::Wheel::Run to use the workaround to exit the child. If this happens, a very big warning will be printed to the STDERR of the child and the parent process will receive it.</p>
<p>If you are a Perl MSWin32 hacker, PLEASE help us with this situation! Go read rt.cpan.org bug #56417 and talk with us/p5p to see where you can contribute.</p>
<p>Thanks again for your patience as we continue to improve POE::Wheel::Run on MSWin32!</p>
<p><b><i>kill()</i></b><i> and ClosedEvent on Windows</i></p>
<p>Windows will often fail to report EOF on pipes when subprocesses are killed. The work-around is to catch the signal in the subprocess, and exit normally:</p>

<pre>  my $child = POE::Wheel::Run-&gt;new(
    Program =&gt; sub {
      $SIG{INT} = sub { exit };
      ...;
    },
    ...,
  );
</pre>
<p>Be sure to <b>kill()</b> the subprocess using the same signal that it catches and exits upon. Remember, not all signals can be caught by user code.</p>

<pre>  $child-&gt;kill(&quot;INT&quot;);
</pre> <h3>Execution Environment</h3>
<p>It's common to scrub a child process' environment, so that only required, secure values exist. This amounts to clearing the contents of %ENV and repopulating it.</p>
<p>Environment scrubbing is easy when the child process is running a subroutine, but it's not so easy---or at least not as intuitive---when executing external programs.</p>
<p>The way we do it is to run a small subroutine in the child process that performs the <b>exec()</b> call for us.</p>

<pre>  Program =&gt; \&amp;exec_with_scrubbed_env,
  sub exec_with_scrubbed_env {
    delete @ENV{keys @ENV};
    $ENV{PATH} = &quot;/bin&quot;;
    exec(@program_and_args);
  }
</pre>
<p>That deletes everything from the environment and sets a simple, secure PATH before executing a program.</p> <h3>Coderef Execution Side Effects</h3>
<p>The child process is created by <b>fork()</b>, which duplicates the parent process including a copy of POE::Kernel, all running Session instances, events in the queue, watchers, open filehandles, and so on.</p>
<p>When executing an external program, the UNIX <b>exec()</b> call immediately replaces the copy of the parent with a completely new program.</p>
<p>When executing internal coderefs, however, we must preserve the code and any memory it might reference. This leads to some potential side effects.</p>
<p><i>DESTROY and END Blocks Run Twice</i></p>
<p>Objects that were created in the parent process are copied into the child. When the child exits normally, any DESTROY and END blocks are executed there. Later, when the parent exits, they may run again.</p>
<p>POE::Wheel::Run takes steps to avoid running DESTROY and END blocks in the child process. It uses <b>POSIX::_exit()</b> to bypass them. If that fails, it may even <b>kill()</b> itself.</p>
<p>If an application needs to exit explicitly, for example to return an error code to the parent process, then please use <b>POSIX::_exit()</b> rather than Perl's core <b>exit()</b>.</p>
<p><i>POE::Kernel's </i><b><i>run()</i></b><i> method was never called</i></p>
<p>This warning is displayed from POE::Kernel's DESTROY method. It's a side effect of calling <b>exit()</b> in a child process that was started before &quot;POE::Kernel-&gt;run()&quot; could be called. The child process receives a copy of POE::Kernel where <b>run()</b> wasn't called, even if it was called later in the parent process.</p>
<p>The most direct solution is to call <b>POSIX::_exit()</b> rather than <b>exit()</b>. This will bypass POE::Kernel's DESTROY, and the message it emits.</p>
<p><i>Running POE::Kernel in the Child</i></p>
<p>Calling &quot;POE::Kernel-&gt;run()&quot; in the child process effectively resumes the copy of the parent process. This is rarely (if ever) desired.</p>
<p>More commonly, an application wants to run an entirely new POE::Kernel instance in the child process. This is supported by first <b>stop()</b>ping the copied instance, starting one or more new sessions, and calling <b>run()</b> again. For example:</p>

<pre>  Program =&gt; sub {
    # Wipe the existing POE::Kernel clean.
    $poe_kernel-&gt;stop();
    # Start a new session, or more.
    POE::Session-&gt;create(
      ...
    );
    # Run the new sessions.
    POE::Kernel-&gt;run();
  }
</pre>
<p>Strange things are bound to happen if the program does not call &quot;stop&quot; in POE::Kernel before &quot;run&quot; in POE::Kernel. However this is vaguely supported in case it's the right thing to do at the time.</p> <h2>SEE ALSO</h2>
<p>POE::Wheel describes wheels in general.</p>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p> <h2>CAVEATS &amp; TODOS</h2>
<p>POE::Wheel::Run's constructor should emit proper events when it fails. Instead, it just dies, carps or croaks. This isn't necessarily bad; a program can trap the death in <b>new()</b> and move on.</p>
<p>Priority is a delta, not an absolute niceness value.</p>
<p>It might be nice to specify User by name rather than just UID.</p>
<p>It might be nice to specify Group by name rather than just GID.</p>
<p>POE::Pipe::OneWay and Two::Way don't require the rest of POE. They should be spun off into a separate distribution for everyone to enjoy.</p>
<p>If StdinFilter and StdoutFilter seem backwards, remember that it's the filters for the child process. StdinFilter is the one that dictates what the child receives on STDIN. StdoutFilter tells the parent how to parse the child's STDOUT.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
