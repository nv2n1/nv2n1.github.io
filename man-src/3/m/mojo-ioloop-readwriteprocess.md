---
title: "Mojo::IOLoop::ReadWriteProcess(3)"
name: "mojo-ioloop-readwriteprocess"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop-readwriteprocess/"
description: "Mojo::IOLoop::ReadWriteProcess – Execute external programs or internal code blocks as separate process."
---

<p>Mojo::IOLoop::ReadWriteProcess – Execute external programs or internal code blocks as separate process.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mojo::IOLoop::ReadWriteProcess;
    # Code fork
    my $process = Mojo::IOLoop::ReadWriteProcess-&gt;new(sub { print "Hello\n" });
    $process-&gt;start();
    print "Running\n" if $process-&gt;is_running();
    $process-&gt;getline(); # Will return "Hello\n"
    $process-&gt;pid(); # Process id
    $process-&gt;stop();
    $process-&gt;wait_stop(); # if you intend to wait its lifespan
    # Methods can be chained, thus this is valid:
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $output = process( sub { print "Hello\n" } )-&gt;start()-&gt;wait_stop-&gt;getline;
    # Handles seamelessy also external processes:
    my $process = process(execute=&gt; '/path/to/bin' )-&gt;args([qw(foo bar baz)]);
    $process-&gt;start();
    my $line_output = $process-&gt;getline();
    my $pid = $process-&gt;pid();
    $process-&gt;stop();
    my @errors = $process-&gt;error;
    # To help when debugging Mojo::Collections
    use Mojo::Util qw(dumper);
    my $errors = dumper $process-&gt;error-&gt;to_array;
    # Get process return value
    $process = process( sub { return "256"; } )-&gt;start()-&gt;wait_stop;
    # We need to stop it to retrieve the exit status
    my $return = $process-&gt;return_status;
    # We can access directly to handlers from the object:
    my $stdout = $process-&gt;read_stream;
    my $stdin = $process-&gt;write_stream;
    my $stderr = $process-&gt;error_stream;
    # So this works:
    print $stdin "foo bar\n";
    my @lines = &lt;$stdout&gt;;
    # There is also an alternative channel of communication (just for forked processes):
    my $channel_in = $process-&gt;channel_in; # write to the child process
    my $channel_out = $process-&gt;channel_out; # read from the child process
    $process-&gt;channel_write("PING"); # convenience function</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::IOLoop::ReadWriteProcess is yet another process manager.</p> <h2>EVENTS</h2>
<p>Mojo::IOLoop::ReadWriteProcess inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>start</h3>
<pre> $process-&gt;on(start =&gt; sub {
   my ($process) = @_;
   $process-&gt;is_running();
 });
</pre>
<p>Emitted when the process starts.</p> <h3>stop</h3>
<pre> $process-&gt;on(stop =&gt; sub {
   my ($process) = @_;
   $process-&gt;restart();
 });
</pre>
<p>Emitted when the process stops.</p> <h3>process_error</h3>
<pre> $process-&gt;on(process_error =&gt; sub {
   my ($e) = @_;
   my @errors = @{$e};
 });
</pre>
<p>Emitted when the process produce errors.</p> <h3>process_stuck</h3>
<pre> $process-&gt;on(process_stuck =&gt; sub {
   my ($self) = @_;
   ...
 });
</pre>
<p>Emitted when &quot;blocking_stop&quot; is set and all attempts for killing the process in &quot;max_kill_attempts&quot; have been exhausted. The event is emitted before attempting to kill it with SIGKILL and becoming blocking.</p> <h3>SIG_CHLD</h3>
<pre> $process-&gt;on(SIG_CHLD =&gt; sub {
   my ($self) = @_;
   ...
 });
</pre>
<p>Emitted when we receive SIG_CHLD.</p> <h3>SIG_TERM</h3>
<pre> $process-&gt;on(SIG_TERM =&gt; sub {
   my ($self) = @_;
   ...
 });
</pre>
<p>Emitted when the child forked process receives SIG_TERM, before exiting.</p> <h3>collected</h3>
<pre> $process-&gt;on(collected =&gt; sub {
   my ($self) = @_;
   ...
 });
</pre>
<p>Emitted right after status collection.</p> <h3>collect_status</h3>
<pre> $process-&gt;on(collect_status =&gt; sub {
   my ($self) = @_;
   ...
 });
</pre>
<p>Emitted when on child process waitpid. It is used internally to get the child process status. Note: events attached to it are wiped when process has been stopped.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::IOLoop::ReadWriteProcess inherits all attributes from Mojo::EventEmitter and implements the following new ones.</p> <h3>execute</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess;
    my $process = Mojo::IOLoop::ReadWriteProcess-&gt;new(execute =&gt; &quot;/usr/bin/perl&quot;);
    $process-&gt;start();
    $process-&gt;on( stop =&gt; sub { print &quot;Process: &quot;.(+shift()-&gt;pid).&quot; finished&quot;; } );
    $process-&gt;stop();
</pre>
<p>&quot;execute&quot; should contain the external program that you wish to run.</p> <h3>code</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess;
    my $process = Mojo::IOLoop::ReadWriteProcess-&gt;new(code =&gt; sub { print &quot;Hello&quot; } );
    $process-&gt;start();
    $process-&gt;on( stop =&gt; sub { print &quot;Process: &quot;.(+shift()-&gt;pid).&quot; finished&quot;; } );
    $process-&gt;stop();
</pre>
<p>It represent the code you want to run in background.</p>
<p>You do not need to specify &quot;code&quot;, it is implied if no arguments is given.</p>

<pre>    my $process = Mojo::IOLoop::ReadWriteProcess-&gt;new(sub { print &quot;Hello&quot; });
    $process-&gt;start();
    $process-&gt;on( stop =&gt; sub { print &quot;Process: &quot;.(+shift()-&gt;pid).&quot; finished&quot;; } );
    $process-&gt;stop();
</pre> <h3>args</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess;
    my $process = Mojo::IOLoop::ReadWriteProcess-&gt;new(code =&gt; sub { print &quot;Hello &quot;.$_[1] }, args =&gt; &quot;User&quot; );
    $process-&gt;start();
    $process-&gt;on( stop =&gt; sub { print &quot;Process: &quot;.(+shift()-&gt;pid).&quot; finished&quot;; } );
    $process-&gt;stop();
    # The process will print &quot;Hello User&quot;
</pre>
<p>Arguments pass to the external binary or the code block. Use arrayref to pass many.</p> <h3>blocking_stop</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess;
    my $process = Mojo::IOLoop::ReadWriteProcess-&gt;new(code =&gt; sub { print &quot;Hello&quot; }, blocking_stop =&gt; 1 );
    $process-&gt;start();
    $process-&gt;on( stop =&gt; sub { print &quot;Process: &quot;.(+shift()-&gt;pid).&quot; finished&quot;; } );
    $process-&gt;stop(); # Will wait indefinitely until the process is stopped
</pre>
<p>Set it to 1 if you want to do blocking stop of the process.</p> <h3>channels</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess;
    my $process = Mojo::IOLoop::ReadWriteProcess-&gt;new(code =&gt; sub { print &quot;Hello&quot; }, channels =&gt; 0 );
    $process-&gt;start();
    $process-&gt;on( stop =&gt; sub { print &quot;Process: &quot;.(+shift()-&gt;pid).&quot; finished&quot;; } );
    $process-&gt;stop(); # Will wait indefinitely until the process is stopped
</pre>
<p>Set it to 0 if you want to disable internal channels.</p> <h3>session</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess;
    my $process = Mojo::IOLoop::ReadWriteProcess-&gt;new(sub { print &quot;Hello&quot; });
    my $session = $process-&gt;session;
    $session-&gt;enable_subreaper;
</pre>
<p>Returns the current Mojo::IOLoop::ReadWriteProcess::Session singleton.</p> <h3>subreaper</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess;
    my $process = Mojo::IOLoop::ReadWriteProcess-&gt;new(code =&gt; sub { print &quot;Hello &quot;.$_[1] }, args =&gt; &quot;User&quot; );
    $process-&gt;subreaper(1)-&gt;start();
    $process-&gt;on( stop =&gt; sub { shift()-&gt;disable_subreaper } );
    $process-&gt;stop();
    # The process will print &quot;Hello User&quot;
</pre>
<p>Mark the current process (not the child) as subreaper on start. It's on invoker behalf to disable subreaper when process stops, as it marks the current process and not the child.</p> <h3>ioloop</h3>
<pre>  my $loop    = $process-&gt;ioloop;
  $subprocess = $process-&gt;ioloop(Mojo::IOLoop-&gt;new);
</pre>
<p>Event loop object to control, defaults to the global Mojo::IOLoop singleton.</p> <h3>max_kill_attempts</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess;
    my $process = Mojo::IOLoop::ReadWriteProcess-&gt;new(code =&gt; sub { print &quot;Hello&quot; }, max_kill_attempts =&gt; 50 );
    $process-&gt;start();
    $process-&gt;on( stop =&gt; sub { print &quot;Process: &quot;.(+shift()-&gt;pid).&quot; finished&quot;; } );
    $process-&gt;stop(); # It will attempt to send SIGTERM 50 times.
</pre>
<p>Defaults to 5, is the number of attempts before bailing out.</p>
<p>It can be used with blocking_stop, so if the number of attempts are exhausted, a SIGKILL and waitpid will be tried at the end.</p> <h3>kill_whole_group</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess;
    my $process = Mojo::IOLoop::ReadWriteProcess-&gt;new(code =&gt; sub { setpgrp(0, 0); exec(...); }, kill_whole_group =&gt; 1 );
    $process-&gt;start();
    $process-&gt;send_signal(...); # Will skip the usual check whether $process-&gt;pid is running
    $process-&gt;stop();           # Kills the entire process group and waits for all processes in the group to finish
</pre>
<p>Defaults to 0, whether to send signals (e.g. to stop) to the entire process group.</p>
<p>This is useful when the sub process creates further sub processes and creates a new process group as shown in the example. In this case it might be useful to take care of the entire process group when stopping and wait for every process in the group to finish.</p> <h3>collect_status</h3>
<p>Defaults to 1, If enabled it will automatically collect the status of the children process. Disable it in case you want to manage your process child directly, and do not want to rely on automatic collect status. If you won't overwrite your &quot;SIGCHLD&quot; handler, the &quot;SIG_CHLD&quot; event will be still emitted.</p> <h3>serialize</h3>
<p>Defaults to 0, If enabled data returned from forked process will be serialized with Storable.</p> <h3>kill_sleeptime</h3>
<p>Defaults to 1, it's the seconds to wait before attempting SIGKILL when blocking_stop is set to 1.</p> <h3>separate_err</h3>
<p>Defaults to 1, it will create a separate channel to intercept process STDERR, otherwise it will be redirected to STDOUT.</p> <h3>verbose</h3>
<p>Defaults to 1, it indicates message verbosity.</p> <h3>set_pipes</h3>
<p>Defaults to 1, If enabled, additional pipes for process communication are automatically set up.</p> <h3>internal_pipes</h3>
<p>Defaults to 1, If enabled, additional pipes for retreiving process return and errors are set up. Note: If you disable that, the only information provided by the process will be the exit_status.</p> <h3>autoflush</h3>
<p>Defaults to 1, If enabled autoflush of handlers is enabled automatically.</p> <h3>error</h3>
<p>Returns a Mojo::Collection of errors. Note: errors that can be captured only at the end of the process</p> <h2>METHODS</h2>
<p>Mojo::IOLoop::ReadWriteProcess inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3><b>start()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub {
                          print STDERR &quot;Boo\n&quot;
                      } )-&gt;start;
</pre>
<p>Starts the process</p> <h3><b>stop()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process( execute =&gt; &quot;/path/to/bin&quot; )-&gt;start-&gt;stop;
</pre>
<p>Stop the process. Unless you use wait_stop(), it will attempt to kill the process without waiting the process to finish. By defaults it send &quot;SIGTERM&quot; to the child. You can change that by defining the internal attribute &quot;_default_kill_signal&quot;. Note, if you want to be *sure* that the process gets killed, you can enable the &quot;blocking_stop&quot; attribute, that will attempt to send &quot;SIGKILL&quot; after &quot;max_kill_attempts&quot; is reached.</p> <h3><b>restart()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process( execute =&gt; &quot;/path/to/bin&quot; )-&gt;restart;
</pre>
<p>It restarts the process if stopped, or if already running, it stops it first.</p> <h3><b>is_running()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process( execute =&gt; &quot;/path/to/bin&quot; )-&gt;start;
    $p-&gt;is_running;
</pre>
<p>Boolean, it inspect if the process is currently running or not.</p> <h3><b>exit_status()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process( execute =&gt; &quot;/path/to/bin&quot; )-&gt;start;
    $p-&gt;wait_stop-&gt;exit_status;
</pre>
<p>Inspect the process exit status, it does the shifting magic, to access to the real value call _status().</p> <h3><b>return_status()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process( sub { return 42 } )-&gt;start;
    my $s = $p-&gt;wait_stop-&gt;return_status; # 42
</pre>
<p>Inspect the codeblock return.</p> <h3><b>enable_subreaper()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process()-&gt;enable_subreaper;
</pre>
<p>Mark the current process (not the child) as subreaper. This is used typically if you want to mark further children as subreapers inside other forks.</p>

<pre>    my $master_p = process(
      sub {
        my $p = shift;
        $p-&gt;enable_subreaper;
        process(sub { sleep 4; exit 1 })-&gt;start();
        process(
          sub {
            sleep 4;
            process(sub { sleep 1; })-&gt;start();
          })-&gt;start();
        process(sub { sleep 4; exit 0 })-&gt;start();
        process(sub { sleep 4; die })-&gt;start();
        my $manager
          = process(sub { sleep 2 })-&gt;subreaper(1)-&gt;start();
        sleep 1 for (0 .. 10);
        $manager-&gt;stop;
        return $manager-&gt;session-&gt;all-&gt;size;
      });
    $master_p-&gt;subreaper(1);
    $master_p-&gt;on(collected =&gt; sub { $status++ });
    # On start we setup the current process as subreaper
    # So it's up on us to disable it after process is done.
    $master_p-&gt;on(stop =&gt; sub { shift()-&gt;disable_subreaper });
    $master_p-&gt;start();
</pre> <h3><b>disable_subreaper()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process()-&gt;disable_subreaper;
</pre>
<p>Unset the current process (not the child) as subreaper.</p> <h3><b>prctl()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process();
    $p-&gt;prctl($option, $arg2, $arg3, $arg4, $arg5);
</pre>
<p>Internal function to execute and wrap the prctl syscall, accepts the same arguments as prctl.</p> <h3><b>diag()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub { print &quot;Hello\n&quot; });
    $p-&gt;on( stop =&gt; sub { shift-&gt;diag(&quot;Done!&quot;) } );
    $p-&gt;start-&gt;wait_stop;
</pre>
<p>Internal function to print information to STDERR if verbose attribute is set or either DEBUG mode enabled. You can use it if you wish to display information on the process status.</p> <h3><b>to_ioloop()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub {  print &quot;Hello from first process\n&quot;; sleep 1 });
    $p-&gt;start(); # Start and sets the handlers
    my $stream = $p-&gt;to_ioloop; # Get the stream and demand to IOLoop
    my $output;
    # Hook on Mojo::IOLoop::Stream events
    $stream-&gt;on(read =&gt; sub { $output .= pop;  $p-&gt;is_running ...  });
    Mojo::IOLoop-&gt;singleton-&gt;start() unless Mojo::IOLoop-&gt;singleton-&gt;is_running;
</pre>
<p>Returns a Mojo::IOLoop::Stream object and demand the wait operation to Mojo::IOLoop. It needs &quot;set_pipes&quot; enabled. Default IOLoop can be overridden in ioloop().</p> <h3><b>wait()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub { print &quot;Hello\n&quot; })-&gt;wait;
    # ... here now you can mangle $p handlers and such
</pre>
<p>Waits until the process finishes, but does not performs cleanup operations (until stop is called).</p> <h3><b>wait_stop()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub { print &quot;Hello\n&quot; })-&gt;start-&gt;wait_stop;
    # $p is not running anymore, and all possible events have been granted to be emitted.
</pre>
<p>Waits until the process finishes, and perform cleanup operations.</p> <h3><b>errored()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub { die &quot;Nooo&quot; })-&gt;start-&gt;wait_stop;
    $p-&gt;errored; # will return &quot;1&quot;
</pre>
<p>Returns a boolean indicating if the process had errors or not.</p> <h3><b>write_pidfile()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub { die &quot;Nooo&quot; } );
    $p-&gt;pidfile(&quot;foobar&quot;);
    $p-&gt;start();
    $p-&gt;write_pidfile();
</pre>
<p>Forces writing PID of process to specified pidfile in the attributes of the object. Useful only if the process have been already started, otherwise if a pidfile it's supplied as attribute, it will be done automatically.</p> <h3><b>write_stdin()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub { my $a = &lt;STDIN&gt;; print STDERR &quot;Hello my name is $a\n&quot;; } )-&gt;start;
    $p-&gt;write_stdin(&quot;Larry&quot;);
    $p-&gt;read_stderr; # process STDERR will contain: &quot;Hello my name is Larry\n&quot;
</pre>
<p>Write data to process STDIN.</p> <h3><b>write_channel()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub {
                          my $self = shift;
                          my $parent_output = $self-&gt;channel_out;
                          my $parent_input  = $self-&gt;channel_in;
                          while(defined(my $line = &lt;$parent_input&gt;)) {
                            print $parent_output &quot;PONG\n&quot; if $line =~ /PING/i;
                          }
                      } )-&gt;start;
    $p-&gt;write_channel(&quot;PING&quot;);
    my $out = $p-&gt;read_channel;
    # $out is PONG
    my $child_output = $p-&gt;channel_out;
    while(defined(my $line = &lt;$child_output&gt;)) {
        print &quot;Process is replying back with $line!\n&quot;;
        $p-&gt;write_channel(&quot;PING&quot;);
    }
</pre>
<p>Write data to process channel. Note, it's not STDIN, neither STDOUT, it's a complete separate channel dedicated to parent-child communication. In the parent process, you can access to the same pipes (but from the opposite direction):</p>

<pre>    my $child_output = $self-&gt;channel_out;
    my $child_input  = $self-&gt;channel_in;
</pre> <h3><b>read_stdout()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub {
                          print &quot;Boo\n&quot;
                      } )-&gt;start;
    $p-&gt;read_stdout;
</pre>
<p>Gets a single line from process STDOUT.</p> <h3><b>read_channel()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub {
                          my $self = shift;
                          my $parent_output = $self-&gt;channel_out;
                          my $parent_input  = $self-&gt;channel_in;
                          print $parent_output &quot;PONG\n&quot;;
                      } )-&gt;start;
    $p-&gt;read_channel;
</pre>
<p>Gets a single line from process channel.</p> <h3><b>read_stderr()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub {
                          print STDERR &quot;Boo\n&quot;
                      } )-&gt;start;
    $p-&gt;read_stderr;
</pre>
<p>Gets a single line from process STDERR.</p> <h3><b>read_all_stdout()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub {
                          print &quot;Boo\n&quot;
                      } )-&gt;start;
    $p-&gt;read_all_stdout;
</pre>
<p>Gets all the STDOUT output of the process.</p> <h3><b>read_all_channel()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub {
                          shift-&gt;channel_out-&gt;write(&quot;Ping&quot;)
                      } )-&gt;start;
    $p-&gt;read_all_channel;
</pre>
<p>Gets all the channel output of the process.</p> <h3><b>read_all_stderr()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process(sub {
                          print STDERR &quot;Boo\n&quot;
                      } )-&gt;start;
    $p-&gt;read_all_stderr;
</pre>
<p>Gets all the STDERR output of the process.</p> <h3><b>send_signal()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    use POSIX;
    my $p = process( execute =&gt; &quot;/path/to/bin&quot; )-&gt;start;
    $p-&gt;send_signal(POSIX::SIGKILL);
</pre>
<p>Send a signal to the process</p> <h2>EXPORTS</h2> <h3><b>parallel()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(parallel);
    my $pool = parallel sub { print &quot;Hello\n&quot; } =&gt; 5;
    $pool-&gt;start();
    $pool-&gt;on( stop =&gt; sub { print &quot;Process: &quot;.(+shift()-&gt;pid).&quot; finished&quot;; } );
    $pool-&gt;stop();
</pre>
<p>Returns a Mojo::IOLoop::ReadWriteProcess::Pool object that represent a group of processes.</p>
<p>It accepts the same arguments as Mojo::IOLoop::ReadWriteProcess, and the last one represent the number of processes to generate.</p> <h3><b>batch()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(batch);
    my $pool = batch;
    $pool-&gt;add(sub { print &quot;Hello\n&quot; });
    $pool-&gt;on(stop =&gt; sub { shift-&gt;_diag(&quot;Done!&quot;) })-&gt;start-&gt;wait_stop;
</pre>
<p>Returns a Mojo::IOLoop::ReadWriteProcess::Pool object generated from supplied arguments. It accepts as input the same parameter of Mojo::IOLoop::ReadWriteProcess::Pool constructor ( see <b>parallel()</b> ).</p> <h3><b>process()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process sub { print &quot;Hello\n&quot; };
    $p-&gt;start()-&gt;wait_stop;
</pre>
<p>or even:</p>

<pre>    process(sub { print &quot;Hello\n&quot; })-&gt;start-&gt;wait_stop;
</pre>
<p>Returns a Mojo::IOLoop::ReadWriteProcess object that represent a process.</p>
<p>It accepts the same arguments as Mojo::IOLoop::ReadWriteProcess.</p> <h3><b>queue()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(queue);
    my $q = queue;
    $q-&gt;add(sub { return 42 } );
    $q-&gt;consume;
</pre>
<p>Returns a Mojo::IOLoop::ReadWriteProcess::Queue object that represent a queue.</p> <h2>DEBUGGING</h2>
<p>You can set the MOJO_EVENTEMITTER_DEBUG environment variable to get some advanced diagnostics information printed to STDERR.</p>

<pre>    MOJO_EVENTEMITTER_DEBUG=1
</pre>
<p>Also, you can set MOJO_PROCESS_DEBUG environment variable to get diagnostics about the process execution.</p>

<pre>    MOJO_PROCESS_DEBUG=1
</pre> <h2>LICENSE</h2>
<p>Copyright (C) Ettore Di Giacinto.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Ettore Di Giacinto &lt;edigiacinto@suse.com&gt;</p>
