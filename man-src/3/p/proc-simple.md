---
title: "Proc::Simple(3)"
name: "proc-simple"
section: "3"
letter: "p"
url: "/docs/linux/man/3-proc-simple/"
description: "Proc::Simple – launch and control background processes"
---

<p>Proc::Simple -- launch and control background processes</p> <h2>SYNOPSIS</h2>
<pre><code>   use Proc::Simple;
   $myproc = Proc::Simple-&gt;new();        # Create a new process object
   $myproc-&gt;start("shell-command-line"); # Launch an external program
   $myproc-&gt;start("command",             # Launch an external program
                  "param", ...);         # with parameters
                                        
   $myproc-&gt;start(sub { ... });          # Launch a perl subroutine
   $myproc-&gt;start(\&amp;subroutine);         # Launch a perl subroutine
   $myproc-&gt;start(\&amp;subroutine,          # Launch a perl subroutine
                  $param, ...);          # with parameters
   $running = $myproc-&gt;poll();           # Poll Running Process
   $exit_status = $myproc-&gt;wait();       # Wait until process is done
   $proc-&gt;kill_on_destroy(1);            # Set kill on destroy
   $proc-&gt;signal_on_destroy("KILL");     # Specify signal to be sent
                                         # on destroy
   $myproc-&gt;kill();                      # Kill Process (SIGTERM)
   $myproc-&gt;kill("SIGUSR1");             # Send specified signal
   $myproc-&gt;exit_status();               # Return exit status of process
   Proc::Simple::debug($level);          # Turn debug on</code></pre><h2>DESCRIPTION</h2>
<p>The Proc::Simple package provides objects mimicing real-life processes from a user's point of view. A new process object is created by</p>

<pre>   $myproc = Proc::Simple-&gt;new();
</pre>
<p>Either external programs or perl subroutines can be launched and controlled as processes in the background.</p>
<p>A 10-second sleep process, for example, can be launched as an external program as in</p>

<pre>   $myproc-&gt;start(&quot;/bin/sleep 10&quot;);    # or
   $myproc-&gt;start(&quot;/bin/sleep&quot;, &quot;10&quot;);
</pre>
<p>or as a perl subroutine, as in</p>

<pre>   sub mysleep { sleep(shift); }    # Define mysleep()
   $myproc-&gt;start(\&amp;mysleep, 10);   # Launch it.
</pre>
<p>or even as</p>

<pre>   $myproc-&gt;start(sub { sleep(10); });
</pre>
<p>The <i>start</i> Method returns immediately after starting the specified process in background, i.e. there's no blocking. It returns <i>1</i> if the process has been launched successfully and <i>0</i> if not.</p>
<p>The <i>poll</i> method checks if the process is still running</p>

<pre>   $running = $myproc-&gt;poll();
</pre>
<p>and returns <i>1</i> if it is, <i>0</i> if it's not. Finally,</p>

<pre>   $myproc-&gt;kill();
</pre>
<p>terminates the process by sending it the SIGTERM signal. As an option, another signal can be specified.</p>

<pre>   $myproc-&gt;kill(&quot;SIGUSR1&quot;);
</pre>
<p>sends the SIGUSR1 signal to the running process. <i>kill</i> returns <i>1</i> if it succeeds in sending the signal, <i>0</i> if it doesn't.</p>
<p>The methods are discussed in more detail in the next section.</p>
<p>A destructor is provided so that a signal can be sent to the forked processes automatically should the process object be destroyed or if the process exits. By default this behaviour is turned off (see the kill_on_destroy and signal_on_destroy methods).</p> <h2>METHODS</h2>
<p>The following methods are available:</p>
<dl> 
<dt>new (Constructor)</dt> 
<dd>Create a new instance of this class by writing  <pre>  $proc = new Proc::Simple;
    </pre> <p>or</p>  <pre>  $proc = Proc::Simple-&gt;new();
    </pre> <p>It takes no arguments.</p> </dd> 
<dt>start</dt> 
<dd>Launches a new process. The &quot;start()&quot; method can be used to launch both external programs (like &quot;/bin/echo&quot;) or one of your self-defined subroutines (like &quot;foo()&quot;) in a new process. <p>For an external program to be started, call</p>  <pre> $status = $proc-&gt;start(&quot;program-name&quot;);
    </pre> <p>If you want to pass a couple of parameters to the launched program, there's two options: You can either pass them in one argument like in</p>  <pre> $status = $proc-&gt;start(&quot;/bin/echo hello world&quot;);
    </pre> <p>or in several arguments like in</p>  <pre> $status = $proc-&gt;start(&quot;/bin/echo&quot;, &quot;hello&quot;, &quot;world&quot;);
    </pre> <p>Just as in Perl's function &quot;system()&quot;, there's a big difference between the two methods: If you provide one argument containing a blank-separated command line, your shell is going to process any meta-characters (if you choose to use some) before the process is actually launched:</p>  <pre> $status = $proc-&gt;start(&quot;/bin/ls -l /etc/initt*&quot;);
    </pre> <p>will expand &quot;/etc/initt*&quot; to &quot;/etc/inittab&quot; before running the &quot;ls&quot; command. If, on the other hand, you say</p>  <pre> $status = $proc-&gt;start(&quot;/bin/ls&quot;, &quot;-l&quot;, &quot;*&quot;);
    </pre> <p>the &quot;*&quot; will stay unexpanded, meaning you'll look for a file with the literal name &quot;*&quot; (which is unlikely to exist on your system unless you deliberately create confusingly named files :). For more info on this, look up &quot;perldoc -f exec&quot;.</p> <p>If, on the other hand, you want to start a Perl subroutine in the background, simply provide the function reference like</p>  <pre> $status = $proc-&gt;start(\&amp;your_function);
    </pre> <p>or supply an unnamed subroutine:</p>  <pre> $status = $proc-&gt;start( sub { sleep(1) } );
    </pre> <p>You can also provide additional parameters to be passed to the function:</p>  <pre> $status = $proc-&gt;start(\&amp;printme, &quot;hello&quot;, &quot;world&quot;);
    </pre> <p>The <i>start</i> Method returns immediately after starting the specified process in background, i.e. non-blocking mode. It returns <i>1</i> if the process has been launched successfully and <i>0</i> if not.</p> </dd> 
<dt>poll</dt> 
<dd>The <i>poll</i> method checks if the process is still running  <pre>   $running = $myproc-&gt;poll();
    </pre> <p>and returns <i>1</i> if it is, <i>0</i> if it's not.</p> </dd> 
<dt>kill</dt> 
<dd>The <b>kill()</b> method:  <pre>   $myproc-&gt;kill();
    </pre> <p>terminates the process by sending it the SIGTERM signal. As an option, another signal can be specified.</p>  <pre>   $myproc-&gt;kill(&quot;SIGUSR1&quot;);
    </pre> <p>sends the SIGUSR1 signal to the running process. <i>kill</i> returns <i>1</i> if it succeeds in sending the signal, <i>0</i> if it doesn't.</p> </dd> 
<dt>kill_on_destroy</dt> 
<dd>Set a flag to determine whether the process attached to this object should be killed when the object is destroyed. By default, this flag is set to false. The current value is returned.  <pre>  $current = $proc-&gt;kill_on_destroy;
  $proc-&gt;kill_on_destroy(1); # Set flag to true
  $proc-&gt;kill_on_destroy(0); # Set flag to false
    </pre> </dd> 
<dt>signal_on_destroy</dt> 
<dd>Method to set the signal that will be sent to the process when the object is destroyed (Assuming kill_on_destroy is true). Returns the current setting.  <pre>  $current = $proc-&gt;signal_on_destroy;
  $proc-&gt;signal_on_destroy(&quot;KILL&quot;);
    </pre> </dd> 
<dt>redirect_output</dt> 
<dd>Redirects stdout and/or stderr output to a file. Specify undef to leave the stderr/stdout handles of the process alone.  <pre>  # stdout to a file, left stderr unchanged
  $proc-&gt;redirect_output (&quot;/tmp/someapp.stdout&quot;, undef);
  
  # stderr to a file, left stdout unchanged
  $proc-&gt;redirect_output (undef, &quot;/tmp/someapp.stderr&quot;);
  
  # stdout and stderr to a separate file
  $proc-&gt;redirect_output (&quot;/tmp/someapp.stdout&quot;, &quot;/tmp/someapp.stderr&quot;);
    </pre> <p>Call this method before running the start method.</p> </dd> 
<dt>pid</dt> 
<dd>Returns the pid of the forked process associated with this object  <pre>  $pid = $proc-&gt;pid;
    </pre> </dd> 
<dt>t0</dt> 
<dd>Returns the start <b>time()</b> of the forked process associated with this object  <pre>  $t0 = $proc-&gt;t0();
    </pre> </dd> 
<dt>t1</dt> 
<dd>Returns the stop <b>time()</b> of the forked process associated with this object  <pre>  $t1 = $proc-&gt;t1();
    </pre> </dd> 
<dt>DESTROY (Destructor)</dt> 
<dd>Object destructor. This method is called when the object is destroyed (eg with &quot;undef&quot; or on exiting perl). If kill_on_destroy is true the process associated with the object is sent the signal_on_destroy signal (SIGTERM if undefined).</dd> 
<dt>exit_status</dt> 
<dd>Returns the exit status of the process as the $! variable indicates. If the process is still running, &quot;undef&quot; is returned.</dd> 
<dt>wait</dt> 
<dd>The <i>wait</i> method:  <pre>   $exit_status = $myproc-&gt;wait();
    </pre> <p>waits until the process is done and returns its exit status.</p> </dd> 
<dt>debug</dt> 
<dd>Switches debug messages on and off -- <b>Proc::Simple::debug</b>(1) switches them on, <b>Proc::Simple::debug</b>(0) keeps Proc::Simple quiet.</dd> 
<dt>cleanup</dt> 
<dd>Proc::Simple keeps around data of terminated processes, e.g. you can check via &quot;t0()&quot; and &quot;t1()&quot; how long a process ran, even if it's long gone. Over time, this data keeps occupying more and more memory and if you have a long-running program, you might want to run &quot;Proc::Simple-&gt;cleanup()&quot; every once in a while to get rid of data pertaining to processes no longer in use.</dd>
</dl> <h2>NOTE</h2>
<p>Please keep in mind that there is no guarantee that the SIGTERM signal really terminates a process. Processes can have signal handlers defined that avoid the shutdown. If in doubt, whether a process still exists, check it repeatedly with the <i>poll</i> routine after sending the signal.</p> <h2>Shell Processes</h2>
<p>If you pass a shell program to Proc::Simple, it'll use &quot;exec()&quot; to launch it. As noted in Perl's &quot;exec()&quot; manpage, simple commands for the one-argument version of &quot;exec()&quot; will be passed to &quot;execvp()&quot; directly, while commands containing characters like &quot;;&quot; or &quot;*&quot; will be passed to a shell to make sure those get the shell expansion treatment.</p>
<p>This has the interesting side effect that if you launch something like</p>

<pre>    $p-&gt;start(&quot;./womper *&quot;);
</pre>
<p>then you'll see two processes in your process list:</p>

<pre>    $ ps auxww | grep womper
    mschilli  9126 11:21 0:00 sh -c ./womper *
    mschilli  9127 11:21 0:00 /usr/local/bin/perl -w ./womper ...
</pre>
<p>A regular &quot;kill()&quot; on the process PID would only kill the first process, but Proc::Simple's &quot;kill()&quot; will use a negative signal and send it to the first process (9126). Since it has marked the process as a process group leader when it created it previously (via <b>setsid()</b>), this will cause both processes above to receive the signal sent by &quot;kill()&quot;.</p> <h2>Contributors</h2>
<p>Tim Jenness &lt;t.jenness@jach.hawaii.edu&gt; <br/> did kill_on_destroy/signal_on_destroy/pid</p>
<p>Mark R. Southern &lt;mark_southern@merck.com&gt; <br/> worked on EXIT_STATUS tracking</p>
<p>Tobias Jahn &lt;tjahn@users.sourceforge.net&gt; <br/> added redirection to stdout/stderr</p>
<p>Clauss Strauch &lt;Clauss_Strauch@aquila.fac.cs.cmu.edu&gt; suggested the multi-arg <b>start()</b>-methods.</p>
<p>Chip Capelik contributed a patch with the <b>wait()</b> method.</p>
<p>Jeff Holt provided a patch for time tracking with <b>t0()</b> and <b>t1()</b>.</p>
<p>Brad Cavanagh fixed RT33440 (unreliable $?)</p> <h2>AUTHOR</h2>
<pre>    1996, Mike Schilli &lt;cpan@perlmeister.com&gt;
</pre> <h2>LICENSE</h2>
<p>Copyright 1996-2011 by Mike Schilli, all rights reserved. This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
