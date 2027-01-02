---
title: "Wx::Perl::ProcessStream(3)"
name: "wx-perl-processstream"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wx-perl-processstream/"
description: "Wx::Perl::ProcessStream – access IO of external processes via events"
---

<p>Wx::Perl::ProcessStream – access IO of external processes via events</p> <h2>VERSION</h2>
<p>Version 0.32</p> <h2>SYNOPSYS</h2>
<pre>    use Wx::Perl::ProcessStream qw( :everything );
    
    EVT_WXP_PROCESS_STREAM_STDOUT    ( $self, \&amp;evt_process_stdout );
    EVT_WXP_PROCESS_STREAM_STDERR    ( $self, \&amp;evt_process_stderr );
    EVT_WXP_PROCESS_STREAM_EXIT      ( $self, \&amp;evt_process_exit   );
    EVT_WXP_PROCESS_STREAM_MAXLINES  ( $self, \&amp;evt_process_maxlines  );
    
    my $proc1 = Wx::Perl::ProcessStream::Process-&gt;new('perl -e&quot;print qq($_\n) for(@INC);&quot;', 'MyName1', $self);
    $proc1-&gt;Run;
    
    my $command = 'executable.exe parm1 parm2 parm3'
    my $proc2 = Wx::Perl::ProcessStream::Process-&gt;new($command, 'MyName2', $self)
                                                -&gt;Run;
                                                
    my @args = qw( executable.exe parm1 parm2 parm3 );
    my $proc3 = Wx::Perl::ProcessStream::Process-&gt;new(\@args, 'MyName2', $self);
    $proc3-&gt;Run;
    
    my $proc4 = Wx::Perl::ProcessStream::Process-&gt;new(\@args, 'MyName2', $self, 'readline')-&gt;Run;
    
    my $proc5 = Wx::Perl::ProcessStream::Process-&gt;new(\@args, 'MyName2', $self);
        
    sub evt_process_stdout {
        my ($self, $event) = @_;
        $event-&gt;Skip(1);
        my $process = $event-&gt;GetProcess;
        my $line = $event-&gt;GetLine;
        
        if($line eq 'something we are waiting for') {
            $process-&gt;WriteProcess('a message to stdin');
            
            $process-&gt;CloseInput() if($finishedwriting);
        }
        ............
        # To Clear Buffer
        my @buffers = @{ $process-&gt;GetStdOutBuffer };
        
    }
    
    sub evt_process_stderr {
        my ($self, $event) = @_;
        $event-&gt;Skip(1);
        my $process = $event-&gt;GetProcess;
        my $line = $event-&gt;GetLine;
        print STDERR qq($line\n);
        # To Clear Buffer
        my @errors = @{ $process-&gt;GetStdErrBuffer };
    }
    
    sub evt_process_exit {
        my ($self, $event) = @_;
        $event-&gt;Skip(1);
        my $process = $event-&gt;GetProcess;
        my $line = $event-&gt;GetLine;
        my @buffers = @{ $process-&gt;GetStdOutBuffer };
        my @errors = @{ $process-&gt;GetStdErrBuffer };
        my $exitcode = $process-&gt;GetExitCode;
        ............
        $process-&gt;Destroy;
    }
    
    sub evt_process_maxlines {
        my ($self, $event) = @_;
        my $process = $event-&gt;GetProcess;
        
        ..... bad process
        
        $process-&gt;Kill;
    }
</pre> <h2>DESCRIPTION</h2>
<p>This module provides the STDOUT, STDERR and exit codes of asynchronously running processes via events. It may be used for long running or blocking processes that provide periodic updates on state via STDOUT. Simple IPC is possible via STDIN.</p>
<p>Do not use this module simply to collect the output of another process. For that, it is much simpler to do:</p>

<pre>    my ($status, $output) = Wx::ExecuteStdout( 'perl -e&quot;print qq($_\n) for(@INC);&quot;' );
</pre> <h3>Wx::Perl::ProcessStream::Process</h3>
<p><i>Methods</i></p>
<dl> 
<dt>new</dt> 
<dd>Create a new Wx::Perl::ProcessStream::Process object. You must then use the Run method to execute your command.  <pre>    my $process = Wx::Perl::ProcessStream::Process-&gt;new($command, $name, $eventhandler, $readmethod);
    $command      = command text (and parameters) you wish to run. You may also pass a
                    reference to an array containing the command and parameters.
    $name         = an arbitray name for the process.
    $eventhandler = the Wx EventHandler (Wx:Window) that will handle events for this process.
    $readmethod   = 'read' or 'readline' (default = 'readline') an optional param. From Wx version
                    0.75 you can specify the method you wish to use to read the output of an
                    external process.
                    The default depends on your Wx version ( 'getc' &lt; 0.75,'readline' &gt;= 0.75) 
                    read       -- uses the Wx::InputStream-&gt;READ method to read bytes. 
                    readline   -- uses the Wx::InputStream-&gt;READLINE method to read bytes
                    getc       -- alias for read (getc not actually used)
    </pre> </dd> 
<dt>SetMaxLines</dt> 
<dd>Set the maximum number of lines that will be read from a continuous stream before raising a EVT_WXP_PROCESS_STREAM_MAXLINES event. The default is 1000. A continuous stream will cause your application to hang.  <pre>    $process-&gt;SetMaxLines(10);
    </pre> </dd> 
<dt>Run</dt> 
<dd>Run the process with the parameters passed to new. On success, returns the process object itself. This allows you to do: my $process = Wx::Perl::ProcessStream-&gt;new($command, $name, $self)-&gt;Run; Returns undef if the process could not be started.  <pre>    my $process = Wx::Perl::ProcessStream::Process-&gt;new($command, $name, $eventhandler, $readmethod);
    $process-&gt;Run;
    </pre> </dd> 
<dt>CloseInput</dt> 
<dd>Close the STDIN stream of the external process. (Some processes may not close until STDIN is closed.)  <pre>    $process-&gt;CloseInput();
    </pre> </dd> 
<dt>GetAppCloseAction</dt> 
<dd>Returns the current process signal that will used on application exit. Either wxpSIGTERM or wxpSIGKILL. See SetAppCloseAction.  <pre>    my $action = $process-&gt;GetAppCloseAction();
    </pre> </dd> 
<dt>GetExitCode</dt> 
<dd>Returns the process exit code. It is undefined until a wxpEVT_PROCESS_STREAM_EXIT event has been received.  <pre>    my $exitcode = $process-&gt;GetExitCode();
    </pre> </dd> 
<dt>GetProcessName</dt> 
<dd>Returns the process name as passed to the OpenProcess constructor.  <pre>    my $processname = $process-&gt;GetProcessName();
    </pre> </dd> 
<dt>GetStdErrBuffer</dt> 
<dd>This returns a reference to an array containing all the lines sent by the process to stderr. Calling this clears the process object internal stderr buffer. (This has no effect on the actual process I/O buffers.)  <pre>    my $arryref = $process-&gt;GetStdErrBuffer();
    </pre> </dd> 
<dt>GetStdOutBuffer</dt> 
<dd>This returns a reference to an array containing all the lines sent by the process to stdout. Calling this clears the process object internal stdout buffer. (This has no effect on the actual process I/O buffers.)  <pre>    my $arryref = $process-&gt;GetStdOutBuffer();
    </pre> </dd> 
<dt>GetStdErrBufferLineCount</dt> 
<dd>This returns the number of lines currently in the stderr buffer.  <pre>    my $count = $process-&gt;GetStdErrBufferLineCount();
    </pre> </dd> 
<dt>GetStdOutBufferLineCount</dt> 
<dd>This returns the number of lines currently in the stdout buffer.  <pre>    my $count = $process-&gt;GetStdOutBufferLineCount();
    </pre> </dd> 
<dt>PeekStdErrBuffer</dt> 
<dd>This returns a reference to an array containing all the lines sent by the process to stderr. To retrieve the buffer and clear it, call GetStdErrBuffer instead.  <pre>    my $arryref = $process-&gt;PeekStdErrBuffer();
    </pre> </dd> 
<dt>PeekStdOutBuffer</dt> 
<dd>This returns a reference to an array containing all the lines sent by the process to stdout. To retrieve the buffer and clear it, call GetStdOutBuffer instead.  <pre>    my $arryref = $process-&gt;PeekStdOutBuffer();
    </pre> </dd> 
<dt>GetProcessId</dt> 
<dd>Returns the process id assigned by the system.  <pre>    my $processid = $process-&gt;GetProcessId();
    </pre> </dd> 
<dt>GetPid</dt> 
<dd>Returns the process id assigned by the system.  <pre>    my $processid = $process-&gt;GetPid();
    </pre> </dd> 
<dt>IsAlive</dt> 
<dd>Check if the process still exists in the system. Returns 1 if process exists, 0 if process does not exist. If the process has already signalled its exit, the IsAlive method will always return 0. Therefore IsAlive should always return 0 (false) once a EVT_WXP_PROCESS_STREAM_EXIT event has been sent.  <pre>    my $isalive = $process-&gt;IsAlive();
    </pre> </dd> 
<dt>KillProcess</dt> 
<dd>Send a SIGKILL signal to the external process.  <pre>    $process-&gt;KillProcess();
    </pre> </dd> 
<dt>SetAppCloseAction</dt> 
<dd>When your application exits, any remaining Wx::Perl::ProcessStream::Process objects will be signaled to close. The default signal is wxpSIGTERM but you can change this to wxpSIGKILL if you are sure this is what you want.  <pre>    $process-&gt;SetAppCloseAction( $newaction );
    $newaction = one of wxpSIGTERM, wxpSIGKILL
    </pre> </dd> 
<dt>TerminateProcess</dt> 
<dd>Send a SIGTERM signal to the external process.  <pre>    $process-&gt;TerminateProcess();
    </pre> </dd> 
<dt>WriteProcess</dt> 
<dd>Write to the STDIN of process.  <pre>    $process-&gt;WriteProcess( $writedata . &quot;\n&quot; );
    $writedata = The data you wish to write. Remember to add any appropriate line endings your external process may expect.
    </pre> </dd>
</dl> <h3>Wx::Perl::ProcessStream</h3>
<p><i>Methods</i></p>
<dl> 
<dt>OpenProcess</dt> 
<dd>Run an external process. DEPRECATED - use Wx::Perl::ProcessStream::Process-&gt;<b>new()</b>-&gt;Run; If the process is launched successfully, returns a Wx::Perl::ProcessStream::Process object. If the process could not be launched, returns undef;  <pre>    my $process = Wx::Perl::ProcessStream-&gt;OpenProcess($command, $name, $eventhandler, $readmethod);
    $command      = command text (and parameters) you wish to run. You may also pass a
                    reference to an array containing the command and parameters.
    $name         = an arbitray name for the process.
    $eventhandler = the Wx object that will handle events for this process.
    $process      = Wx::Perl::ProcessStream::Process object
    $readmethod   = 'getc' or 'readline' (default = 'readline') an optional param. From Wx version
                    0.75 you can specifiy the method you wish to use to read the output of an
                    external process. The default depends on your Wx version ( 'getc' &lt; 0.75, 
                    'readline' &gt;= 0.75) 
                    'getc' uses the Wx::InputStream-&gt;GetC method to read bytes. 
                    'readline', uses the wxPerl implementation of Wx::InputStream-&gt;READLINE.
    </pre> <p>If the process could not be started then zero is returned. You should destroy each process after it has completed. You can do this after receiving the exit event.</p> </dd> 
<dt>GetDefaultAppCloseAction</dt> 
<dd>Returns the default on application close action that will be given to new processes. When your application exits, any remaining Wx::Perl::ProcessStream::Process objects will be signalled to close. The default signal is wxpSIGTERM but you can change this to wxpSIGKILL if you are sure this is what you want. Whenever a mew process is opened, it is given the application close action returned by GetDefaultAppCloseAction. You can also set the application close action at an individual process level.  <pre>    my $def-action = Wx::Perl::ProcessStream-&gt;SetDefaultAppCloseAction();
    $def-action will be one of wxpSIGTERM or wxpSIGKILL; (default wxpSIGTERM)
    </pre> </dd> 
<dt>SetDefaultAppCloseAction</dt> 
<dd>Sets the default on application close action that will be given to new processes. See GetDefaultAppCloseAction.  <pre>    Wx::Perl::ProcessStream-&gt;SetDefaultAppCloseAction( $newdefaction );
    $newdefaction = one of wxpSIGTERM or wxpSIGKILL
    </pre> </dd> 
<dt>SetDefaultMaxLines</dt> 
<dd>Sets the default maximum number of lines that will be processed continuously from an individual process. If a process produces a continuous stream of output, this would hang your application. This setting provides a maximum number of lines that will be read from the process streams before control is yielded and the events can be processed. Additionally, a EVT_WXP_PROCESS_STREAM_MAXLINES event will be sent to the eventhandler. The setting can also be set on an individual process basis using $process-&gt;SetMaxLines  <pre>    Wx::Perl::ProcessStream-&gt;SetDefaultMaxLines( $maxlines );
    
    the default maxlines number is 1000
    </pre> </dd> 
<dt>GetPollInterval</dt> 
<dd>Get the current polling interval. See SetPollInterval.  <pre>    $milliseconds = Wx::Perl::ProcessStream-&gt;GetPollInterval();
    </pre> </dd> 
<dt>SetPollInterval</dt> 
<dd>When all buffers are empty but there are still running external process, the module will pause before polling the processes again for output. By default, the module waits for 500 milliseconds. You can set the value of this polling intrval with this method. Internally, a Wx::Timer object is used to handle polling and the value you set here is passed directly to that. The precision of the intervals is OS dependent.  <pre>    Wx::Perl::ProcessStream-&gt;SetPollInterval( $milliseconds );
    $milliseconds = number of milliseconds to wait when no buffer activity
    </pre> </dd>
</dl> <h3>Wx::Perl::ProcessStream::ProcessEvent</h3>
<p>A Wx::Perl::ProcessStream::ProcessEvent is sent whenever an external process started with OpenProcess writes to STDOUT, STDERR or when the process exits.</p>
<p><i>Event Connectors</i></p>
<dl> 
<dt>EVT_WXP_PROCESS_STREAM_STDOUT</dt> 
<dd>Install an event handler for an event of type wxpEVT_PROCESS_STREAM_STDOUT exported on request by this module. The event subroutine will receive a Wx::Perl::ProcessStream::ProcessEvent for every line written to STDOUT by the external process.  <pre>    EVT_WXP_PROCESS_STREAM_STDOUT( $eventhandler, $codref );
    </pre> </dd> 
<dt>EVT_WXP_PROCESS_STREAM_STDERR</dt> 
<dd>Install an event handler for an event of type wxpEVT_PROCESS_STREAM_STDERR exported on request by this module. The event subroutine will receive a Wx::Perl::ProcessStream::ProcessEvent for every line written to STDERR by the external process.  <pre>    EVT_WXP_PROCESS_STREAM_STDERR( $eventhandler, $codref );
    </pre> </dd> 
<dt>EVT_WXP_PROCESS_STREAM_EXIT</dt> 
<dd>Install an event handler for an event of type wxpEVT_PROCESS_STREAM_EXIT exported on request by this module. The event subroutine will receive a Wx::Perl::ProcessStream::ProcessEvent when the external process exits.  <pre>    EVT_WXP_PROCESS_STREAM_EXIT( $eventhandler, $codref );
    </pre> </dd> 
<dt>EVT_WXP_PROCESS_STREAM_MAXLINES</dt> 
<dd>Install an event handler for an event of type wxpEVT_PROCESS_STREAM_MAXLINES exported on request by this module. The event subroutine will receive a Wx::Perl::ProcessStream::ProcessEvent when the external process produces a continuous stream of lines on stderr and stdout that exceed the max lines set via $process-&gt;SetMaxLines or Wx::Perl::ProcessStream-&gt;SetDefaultMaxLines.  <pre>    EVT_WXP_PROCESS_STREAM_MAXLINES( $eventhandler, $codref );
    </pre> </dd>
</dl>
<p><i>Methods</i></p>
<dl> 
<dt>GetLine</dt> 
<dd>For events of type wxpEVT_PROCESS_STREAM_STDOUT and wxpEVT_PROCESS_STREAM_STDERR this will return the line written by the process.</dd> 
<dt>GetProcess</dt> 
<dd>This returns the process that raised the event. If this is a wxpEVT_PROCESS_STREAM_EXIT event you should destroy the process with $process-&gt;Destroy;</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2007-2010 Mark Dootson, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Johan Vromans for testing and suggesting a better interface.</p> <h2>AUTHOR</h2>
<p>Mark Dootson, &quot;&lt;mdootson at cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>The distribution includes examples in the 'example' folder. From the source root, run</p>

<pre>    perl -Ilib example/psexample.pl
</pre>
<p>You can enter commands, execute them and view results.</p>
<p>You may also wish to consult the wxWidgets manuals for:</p>
<p>Wx::Process</p>
<p>Wx::Execute</p>
<p>Wx::ExecuteArgs</p>
<p>Wx::ExecuteCommand</p>
<p>Wx::ExecuteStdout</p>
<p>Wx::ExecuteStdoutStderr</p>
