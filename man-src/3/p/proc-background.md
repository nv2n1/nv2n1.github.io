---
title: "Proc::Background(3)"
name: "proc-background"
section: "3"
letter: "p"
url: "/docs/linux/man/3-proc-background/"
description: "Proc::Background – Generic interface to Unix and Win32 background process management"
---

<p>Proc::Background – Generic interface to Unix and Win32 background process management</p> <h2>SYNOPSIS</h2>
<pre><code>  use Proc::Background 'timeout_system';
  timeout_system($seconds, $command, $arg1, $arg2);
  timeout_system($seconds, "$command $arg1 $arg2");
  
  my $proc1 = Proc::Background-&gt;new($command, $arg1, $arg2) || die "failed";
  my $proc2 = Proc::Background-&gt;new("$command $arg1 1&gt;&amp;2") || die "failed";
  if ($proc1-&gt;alive) {
    $proc1-&gt;terminate;
    $proc1-&gt;wait;
  }
  say 'Ran for ' . ($proc1-&gt;end_time - $proc1-&gt;start_time) . ' seconds';
  
  Proc::Background-&gt;new({
    autodie =&gt; 1,           # Throw exceptions instead of returning undef
    cwd =&gt; 'some/path/',    # Set working directory for the new process
    exe =&gt; 'busybox',       # Specify executable different from argv[0]
    command =&gt; [ $command ] # resolve ambiguity of command line vs. argv[0]
  });
  
  # Set initial file handles
  Proc::Background-&gt;new({
    stdin =&gt; undef,                # /dev/null or NUL
    stdout =&gt; '/append/to/fname',  # will try to open()
    stderr =&gt; $log_fh,             # use existing handle
    command =&gt; \@command,
  });
  
  # Automatically kill the process if the object gets destroyed
  my $proc4 = Proc::Background-&gt;new({ autoterminate =&gt; 1 }, $command);
  $proc4    = undef;  # calls -&gt;terminate</code></pre><h2>DESCRIPTION</h2>
<p>This is a generic interface for placing processes in the background on both Unix and Win32 platforms. This module lets you start, kill, wait on, retrieve exit values, and see if background processes still exist.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><b>new</b> [options] <i>command</i>, [<i>arg</i>, [<i>arg</i>, ...]]</dt> 
 
<dt><b>new</b> [options] '<i>command</i> [<i>arg</i> [<i>arg</i> ...]]'</dt> 
<dd>This creates a new background process. Just like system(), you can supply a single string of the entire command line, or individual arguments. The first argument may be a hashref of named options. To resolve the ambiguity between a command line vs. a single-element argument list, see the &quot;command&quot; option below. <p>By default, the constructor returns an empty list on failure, except for a few cases of invalid arguments which call &quot;croak&quot;.</p> <p>For platform-specific details, see &quot;IMPLEMENTATION&quot; in Proc::Background::Unix or &quot;IMPLEMENTATION&quot; in Proc::Background::Win32, but in short:</p> </dd>
</dl> <dl> 
<dt>Unix</dt> 
<dd>This implementation uses &quot;fork&quot;/&quot;exec&quot;. If you supply a single-string command line, it is passed to the shell. If you supply multiple arguments, they are passed to &quot;exec&quot;. In the multi-argument case, it will also check that the executable exists before calling &quot;fork&quot;.</dd> 
<dt>Win32</dt> 
<dd>This implementation uses the Windows CreateProcess API. If you supply a single-string command line, it derives the executable by parsing the command line and looking for the first element in the &quot;PATH&quot;, appending &quot;.exe&quot; if needed. If you supply multiple arguments, the first is used as the &quot;exe&quot; and the command line is built using Win32::ShellQuote. To let Windows search for the executable, pass option &quot;{ exe =&gt; undef }&quot;.</dd>
</dl> <p><b>Options:</b></p>
<dl> 
<dt>&quot;autodie&quot;</dt> 
<dd>This module traditionally has returned &quot;undef&quot; if the child could not be started. Modern Perl recommends the use of exceptions for things like this. This option, like Perl's autodie pragma, causes all fatal errors in starting the process to die with exceptions instead of returning undef. (module-usage errors or other problems prior to launching the process may still 'croak' regardless of this setting)</dd> 
<dt>&quot;command&quot;</dt> 
<dd>You may specify the command as an option instead of passing the command as a list. A string value is considered a command line, and an arrayref value is considered an argument list. Using this option resolves the ambiguity in the plain-list constructor between a command line vs. a single-element argument list.</dd> 
<dt>&quot;exe&quot;</dt> 
<dd>Specify the executable. This can serve two purposes: on Win32 it avoids the need to parse the commandline, and on Unix it can be used to run an executable while passing a different value for $ARGV[0].</dd> 
<dt>&quot;stdin&quot;, &quot;stdout&quot;, &quot;stderr&quot;</dt> 
<dd>Specify one or more overrides for the standard handles of the child. The value should be a Perl filehandle with an underlying system &quot;fileno&quot; value. As a convenience, you can pass &quot;undef&quot; to open the &quot;NUL&quot; device on Win32 or &quot;/dev/null&quot; on Unix. You may also pass a plain-scalar file name which this module will attmept to open for reading or appending. <p>(for anything more elaborate, see IPC::Run instead)</p> <p>Note that on Win32, none of the parent's handles are inherited by default, which is the opposite on Unix. When you specify any of these handles on Win32 the default will change to inherit the rest from the parent.</p> </dd> 
<dt>&quot;cwd&quot;</dt> 
<dd>Specify a path which should become the child process's current working directory. The path must already exist.</dd> 
<dt>&quot;autoterminate&quot;</dt> 
<dd>If you pass a true value for this option, then destruction of the Proc::Background object (going out of scope, or script-end) will kill the process via &quot;-&gt;terminate&quot;. Without this option, the child process continues running. &quot;die_upon_destroy&quot; is an alias for this option, used by previous versions of this module.</dd>
</dl>  <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>command</b></dt> 
<dd>The command (string or arrayref) that was passed to the constructor.</dd> 
<dt><b>exe</b></dt> 
<dd>The path to the executable that was passed as an option to the constructor, or derived from the &quot;command&quot;.</dd> 
<dt><b>start_time</b></dt> 
<dd>Return the value that the Perl function <b>time()</b> returned when the process was started.</dd> 
<dt><b>pid</b></dt> 
<dd>Returns the process ID of the created process. This value is saved even if the process has already finished.</dd> 
<dt><b>alive</b></dt> 
<dd>Return 1 if the process is still active, 0 otherwise. This makes a non-blocking call to &quot;wait&quot; to check the real status of the process if it has not been reaped yet.</dd> 
<dt><b>suspended</b></dt> 
<dd>Boolean whether the process is thought to be stopped. This does not actually consult the operating system, and just returns the last known status from a call to &quot;suspend&quot; or &quot;resume&quot;. It is always false if &quot;alive&quot; is false.</dd> 
<dt><b>exit_code</b></dt> 
<dd>Returns the exit code of the process, assuming it exited cleanly. Returns &quot;undef&quot; if the process has not exited yet, and 0 if the process exited with a signal (or TerminateProcess). Since 0 is ambiguous, check for &quot;exit_signal&quot; first.</dd> 
<dt><b>exit_signal</b></dt> 
<dd>Returns the value of the signal the process exited with, assuming it died on a signal. Returns &quot;undef&quot; if it has not exited yet, and 0 if it did not die to a signal.</dd> 
<dt><b>end_time</b></dt> 
<dd>Return the value that the Perl function <b>time()</b> returned when the exit status was obtained from the process.</dd> 
<dt><b>autoterminate</b></dt> 
<dd>This writeable attribute lets you enable or disable the autoterminate option, which could also be passed to the constructor.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>wait</b></dt> 
<dd> <pre>  $exit= $proc-&gt;wait; # blocks forever
  $exit= $proc-&gt;wait($timeout_seconds); # since version 1.20
    </pre> <p>Wait for the process to exit. Return the exit status of the command as returned by <b>wait()</b> on the system. To get the actual exit value, divide by 256 or right bit shift by 8, regardless of the operating system being used. If the process never existed, this returns undef. This function may be called multiple times even after the process has exited and it will return the same exit status.</p> <p>Since version 1.20, you may pass an optional argument of the number of seconds to wait for the process to exit. This may be fractional, and if it is zero then the wait will be non-blocking. Note that on Unix this is implemented with &quot;alarm&quot; in Time::HiRes before a call to <b>wait()</b>, so it may not be compatible with scripts that use <b>alarm()</b> for other purposes, or systems/perls that resume system calls after a signal. In the event of a timeout, the return will be undef.</p> </dd> 
<dt><b>suspend</b></dt> 
<dd>Pause the process. This returns true if the process is stopped afterward. This throws an excetion if the process is not &quot;alive&quot; and &quot;autodie&quot; is enabled.</dd> 
<dt><b>resume</b></dt> 
<dd>Resume a paused process. This returns true if the process is not stopped afterward. This throws an exception if the process is not &quot;alive&quot; and &quot;autodie&quot; is enabled.</dd> 
<dt><b>terminate</b>, <b>terminate(@kill_sequence)</b></dt> 
<dd>Reliably try to kill the process. Returns 1 if the process no longer exists once <b>terminate</b> has completed, 0 otherwise. This will also return 1 if the process has already exited. <p>@kill_sequence is a list of actions and seconds-to-wait for that action to end the process. The default is &quot; TERM 2 TERM 8 KILL 3 KILL 7 &quot;. On Unix this sends SIGTERM and SIGKILL; on Windows it just calls TerminateProcess (graceful termination is still a TODO).</p> <p>Note that terminate() (formerly named die()) on Proc::Background 1.10 and earlier on Unix called a sequence of:</p>  <pre>  -&gt;die( ( HUP =&gt; 1 )x5, ( QUIT =&gt; 1 )x5, ( INT =&gt; 1 )x5, ( KILL =&gt; 1 )x5 );
    </pre> <p>which wasn't what most people need, since SIGHUP is open to interpretation, and QUIT is almost always immediately fatal and generates a coredump. The new default should accomodate programs that acknowledge a second SIGTERM, and give enough time for it to exit on a laggy system while still not holding up the main script too much.</p> <p>&quot;die&quot; is preserved as an alias for &quot;terminate&quot;.</p> <p>This throws an exception if the process has been reaped and &quot;autodie&quot; is enabled.</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>timeout_system</b> <i>timeout</i>, <i>command</i>, [<i>arg</i>, [<i>arg</i>...]]</dt> 
 
<dt><b>timeout_system</b> '<i>timeout</i> <i>command</i> [<i>arg</i> [<i>arg</i>...]]'</dt> 
<dd>Run a command for <i>timeout</i> seconds and if the process did not exit, then kill it. <p>In a scalar context, <b>timeout_system</b> returns the exit status from the process. In an array context, <b>timeout_system</b> returns a two element array, where the first element is the exist status from the process and the second is set to 1 if the process was killed by <b>timeout_system</b> or 0 if the process exited by itself.</p> <p>The exit status is the value returned from the <b>wait()</b> call. If the process was killed, then the return value will include the killing of it. To get the actual exit value, divide by 256.</p> <p>If something failed in the creation of the process, the subroutine returns an empty list in a list context, an undefined value in a scalar context, or nothing in a void context.</p> </dd>
</dl> <h2>BUGS</h2>
<p>The following behaviors aren't ideal, but are preserved for backward-compatibility.</p>
<dl> 
<dt>Commandline vs. Single Argv[]</dt> 
<dd>&quot;-&gt;new($x)&quot; is treated as a command line. In &quot;-&gt;new({ exe =&gt; $y }, $x)&quot;, $x is treated as $ARGV[0]. Use &quot;-&gt;new({ command =&gt; ... })&quot; (scalar vs. arrayref) to dis-ambiguate.</dd> 
<dt>Win32 Argv Quoting</dt> 
<dd>This is a bug in Windows, not this module. It is not possible to universally convert an @ARGV into a commandline, because each Win32 program performs its own command line parsing, and cmd.exe and find.exe deviate from the majority of other executables. Those things could be improved with hieuristics, which this module doesn't have.</dd> 
<dt>Win32 exe determination</dt> 
<dd>If you don't specify an absolute path for option &quot;exe&quot;, this module manually searches the %PATH% looking for the executable, and is less thorough than the native Windows shell behavior. Use &quot;{ exe =&gt; undef }&quot; to get the naive Windows exe search. (but you need Win32::Process version 0.17 or newer)</dd> 
<dt>Win32 SIGTERM</dt> 
<dd>This module only supports TerminateProcess, which is equivalent to SIGKILL, not SIGTERM. SIGTERM could be emulated by calling taskkill.exe, or using windows messages. Patches welcome.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>IPC::Run</dt> 
<dd>IPC::Run is a much more complete solution for running child processes. It handles dozens of forms of redirection and pipe pumping, and should probably be your first stop for any complex needs. <p>However, also note the very large and slightly alarming list of limitations it lists for Win32. Proc::Background is a much simpler design and should be more reliable for simple needs.</p> </dd> 
<dt>Win32::ShellQuote</dt> 
<dd>If you are running on Win32, this article by Daniel Colascione helps describe the problem you are up against for passing argument lists: Everyone quotes command line arguments the wrong way &lt;https://blogs.msdn.microsoft.com/twistylittlepassagesallalike/2011/04/23/everyone-quotes-command-line-arguments-the-wrong-way/&gt; <p>This module gives you parsing / quoting per the standard CommandLineToArgvW behavior. But, if you need to pass arguments to be processed by &quot;cmd.exe&quot; then you need to do additional work.</p> </dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Blair Zajac &lt;blair@orcaware.com&gt;</li> <li>Michael Conrad &lt;mike@nrdvana.net&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Florian Schlichting &lt;fsfs@debian.org&gt;</li> <li>Kevin Ryde &lt;user42@zip.com.au&gt;</li> <li>Salvador Fandiño &lt;sfandino@yahoo.com&gt;</li> <li>Sven Kirmess &lt;sven.kirmess@kzone.ch&gt;</li>
</ul> <h2>VERSION</h2>
<p>version 1.32</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Michael Conrad, (C) 1998-2009 by Blair Zajac.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
