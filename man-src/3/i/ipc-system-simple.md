---
title: "IPC::System::Simple(3)"
name: "ipc-system-simple"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-system-simple/"
description: "IPC::System::Simple – Run commands simply, with detailed diagnostics"
---

<p>IPC::System::Simple – Run commands simply, with detailed diagnostics</p> <h2>SYNOPSIS</h2>
<pre><code>  use IPC::System::Simple qw(system systemx capture capturex);
  system("some_command");        # Command succeeds or dies!
  system("some_command",@args);  # Succeeds or dies, avoids shell if @args
  systemx("some_command",@args); # Succeeds or dies, NEVER uses the shell
  # Capture the output of a command (just like backticks). Dies on error.
  my $output = capture("some_command");
  # Just like backticks in list context.  Dies on error.
  my @output = capture("some_command");
  # As above, but avoids the shell if @args is non-empty
  my $output = capture("some_command", @args);
  # As above, but NEVER invokes the shell.
  my $output = capturex("some_command", @args);
  my @output = capturex("some_command", @args);</code></pre><h2>DESCRIPTION</h2>
<p>Calling Perl's in-built &quot;system()&quot; function is easy, determining if it was successful is <i>hard</i>. Let's face it, $? isn't the nicest variable in the world to play with, and even if you <i>do</i> check it, producing a well-formatted error string takes a lot of work.</p>
<p>&quot;IPC::System::Simple&quot; takes the hard work out of calling external commands. In fact, if you want to be really lazy, you can just write:</p>

<pre>    use IPC::System::Simple qw(system);
</pre>
<p>and all of your &quot;system&quot; commands will either succeed (run to completion and return a zero exit value), or die with rich diagnostic messages.</p>
<p>The &quot;IPC::System::Simple&quot; module also provides a simple replacement to Perl's backticks operator. Simply write:</p>

<pre>    use IPC::System::Simple qw(capture);
</pre>
<p>and then use the &quot;<b>capture()</b>&quot; command just like you'd use backticks. If there's an error, it will die with a detailed description of what went wrong. Better still, you can even use &quot;capturex()&quot; to run the equivalent of backticks, but without the shell:</p>

<pre>    use IPC::System::Simple qw(capturex);
    my $result = capturex($command, @args);
</pre>
<p>If you want more power than the basic interface, including the ability to specify which exit values are acceptable, trap errors, or process diagnostics, then read on!</p> <h2>ADVANCED SYNOPSIS</h2>
<pre>  use IPC::System::Simple qw(
    capture capturex system systemx run runx $EXITVAL EXIT_ANY
  );
  # Run a command, throwing exception on failure
  run(&quot;some_command&quot;);
  runx(&quot;some_command&quot;,@args);  # Run a command, avoiding the shell
  # Do the same thing, but with the drop-in system replacement.
  system(&quot;some_command&quot;);
  systemx(&quot;some_command&quot;, @args);
  # Run a command which must return 0..5, avoid the shell, and get the
  # exit value (we could also look at $EXITVAL)
  my $exit_value = runx([0..5], &quot;some_command&quot;, @args);
  # The same, but any exit value will do.
  my $exit_value = runx(EXIT_ANY, &quot;some_command&quot;, @args);
  # Capture output into $result and throw exception on failure
  my $result = capture(&quot;some_command&quot;); 
  # Check exit value from captured command
  print &quot;some_command exited with status $EXITVAL\n&quot;;
  # Captures into @lines, splitting on $/
  my @lines = capture(&quot;some_command&quot;); 
  # Run a command which must return 0..5, capture the output into
  # @lines, and avoid the shell.
  my @lines  = capturex([0..5], &quot;some_command&quot;, @args);
</pre> <h2>ADVANCED USAGE</h2> <h3><b>run()</b> and <b>system()</b></h3>
<p>&quot;IPC::System::Simple&quot; provides a subroutine called &quot;run&quot;, that executes a command using the same semantics as Perl's built-in &quot;system&quot;:</p>

<pre>    use IPC::System::Simple qw(run);
    run(&quot;cat *.txt&quot;);           # Execute command via the shell
    run(&quot;cat&quot;,&quot;/etc/motd&quot;);     # Execute command without shell
</pre>
<p>The primary difference between Perl's in-built system and the &quot;run&quot; command is that &quot;run&quot; will throw an exception on failure, and allows a list of acceptable exit values to be set. See &quot;Exit values&quot; for further information.</p>
<p>In fact, you can even have &quot;IPC::System::Simple&quot; replace the default &quot;system&quot; function for your package so it has the same behaviour:</p>

<pre>    use IPC::System::Simple qw(system);
    system(&quot;cat *.txt&quot;);  # system now succeeds or dies!
</pre>
<p>&quot;system&quot; and &quot;run&quot; are aliases to each other.</p>
<p>See also &quot;<b>runx()</b>, <b>systemx()</b> and <b>capturex()</b>&quot; for variants of &quot;system()&quot; and &quot;run()&quot; that never invoke the shell, even with a single argument.</p> <h3><b>capture()</b></h3>
<p>A second subroutine, named &quot;capture&quot; executes a command with the same semantics as Perl's built-in backticks (and &quot;qx()&quot;):</p>

<pre>    use IPC::System::Simple qw(capture);
    # Capture text while invoking the shell.
    my $file  = capture(&quot;cat /etc/motd&quot;);
    my @lines = capture(&quot;cat /etc/passwd&quot;);
</pre>
<p>However unlike regular backticks, which always use the shell, &quot;capture&quot; will bypass the shell when called with multiple arguments:</p>

<pre>    # Capture text while avoiding the shell.
    my $file  = capture(&quot;cat&quot;, &quot;/etc/motd&quot;);
    my @lines = capture(&quot;cat&quot;, &quot;/etc/passwd&quot;);
</pre>
<p>See also &quot;<b>runx()</b>, <b>systemx()</b> and <b>capturex()</b>&quot; for a variant of &quot;capture()&quot; that never invokes the shell, even with a single argument.</p> <h3><b>runx()</b>, <b>systemx()</b> and <b>capturex()</b></h3>
<p>The &quot;runx()&quot;, &quot;systemx()&quot; and &quot;capturex()&quot; commands are identical to the multi-argument forms of &quot;run()&quot;, &quot;system()&quot; and &quot;capture()&quot; respectively, but <i>never</i> invoke the shell, even when called with a single argument. These forms are particularly useful when a command's argument list <i>might</i> be empty, for example:</p>

<pre>    systemx($cmd, @args);
</pre>
<p>The use of &quot;systemx()&quot; here guarantees that the shell will <i>never</i> be invoked, even if @args is empty.</p> <h3>Exception handling</h3>
<p>In the case where the command returns an unexpected status, both &quot;run&quot; and &quot;capture&quot; will throw an exception, which if not caught will terminate your program with an error.</p>
<p>Capturing the exception is easy:</p>

<pre>    eval {
        run(&quot;cat *.txt&quot;);
    };
    if ($@) {
        print &quot;Something went wrong - $@\n&quot;;
    }
</pre>
<p>See the diagnostics section below for more details.</p>
<p><i>Exception cases</i></p>
<p>&quot;IPC::System::Simple&quot; considers the following to be unexpected, and worthy of exception:</p>
<ul> <li>Failing to start entirely (eg, command not found, permission denied).</li> <li>Returning an exit value other than zero (but see below).</li> <li>Being killed by a signal.</li> <li>Being passed tainted data (in taint mode).</li>
</ul> <h3>Exit values</h3>
<p>Traditionally, system commands return a zero status for success and a non-zero status for failure. &quot;IPC::System::Simple&quot; will default to throwing an exception if a non-zero exit value is returned.</p>
<p>You may specify a range of values which are considered acceptable exit values by passing an <i>array reference</i> as the first argument. The special constant &quot;EXIT_ANY&quot; can be used to allow <i>any</i> exit value to be returned.</p>

<pre>        use IPC::System::Simple qw(run system capture EXIT_ANY);
        run( [0..5], &quot;cat *.txt&quot;);             # Exit values 0-5 are OK
        system( [0..5], &quot;cat *.txt&quot;);          # This works the same way
        my @lines = capture( EXIT_ANY, &quot;cat *.txt&quot;); # Any exit is fine.
</pre>
<p>The &quot;run&quot; and replacement &quot;system&quot; subroutines returns the exit value of the process:</p>

<pre>        my $exit_value = run( [0..5], &quot;cat *.txt&quot;);
        # OR:
        my $exit_value = system( [0..5] &quot;cat *.txt&quot;);
        print &quot;Program exited with value $exit_value\n&quot;;
</pre>
<p><i></i><i>$EXITVAL</i><i></i></p>
<p>The exit value of any command executed by &quot;IPC::System::Simple&quot; can always be retrieved from the $IPC::System::Simple::EXITVAL variable:</p>
<p>This is particularly useful when inspecting results from &quot;capture&quot;, which returns the captured text from the command.</p>

<pre>        use IPC::System::Simple qw(capture $EXITVAL EXIT_ANY);
        my @enemies_defeated = capture(EXIT_ANY, &quot;defeat_evil&quot;, &quot;/dev/mordor&quot;);
        print &quot;Program exited with value $EXITVAL\n&quot;;
</pre>
<p>$EXITVAL will be set to &quot;-1&quot; if the command did not exit normally (eg, being terminated by a signal) or did not start. In this situation an exception will also be thrown.</p> <h3>WINDOWS-SPECIFIC NOTES</h3>
<p>The &quot;run&quot; subroutine make available the full 32-bit exit value on Win32 systems. This has been true since &quot;IPC::System::Simple&quot; v0.06 when called with multiple arguments, and since v1.25 when called with a single argument. This is different from the previous versions of &quot;IPC::System::Simple&quot; and from Perl's in-build &quot;system()&quot; function, which can only handle 8-bit return values.</p>
<p>The &quot;capture&quot; subroutine always returns the 32-bit exit value under Windows. The &quot;capture&quot; subroutine also never uses the shell, even when passed a single argument.</p>
<p>The &quot;run&quot; subroutine always uses a shell when passed a single argument. On NT systems, it uses &quot;cmd.exe&quot; in the system root, and on non-NT systems it uses &quot;command.com&quot; in the system root.</p>
<p>As of &quot;IPC::System::Simple&quot; v1.25, the &quot;runx&quot; and &quot;capturex&quot; subroutines, as well as multiple-argument calls to the &quot;run&quot; and &quot;capture&quot; subroutines, have their arguments properly quoted, so that arugments with spaces and the like work properly. Unfortunately, this breaks any attempt to invoke the shell itself. If you really need to execute &quot;cmd.exe&quot; or &quot;command.com&quot;, use the single-argument form. For single-argument calls to &quot;run&quot; and &quot;capture&quot;, the argument must be properly shell-quoted in advance of the call.</p>
<p>Versions of &quot;IPC::System::Simple&quot; before v0.09 would not search the &quot;PATH&quot; environment variable when the multi-argument form of &quot;run()&quot; was called. Versions from v0.09 onwards correctly search the path provided the command is provided including the extension (eg, &quot;notepad.exe&quot; rather than just &quot;notepad&quot;, or &quot;gvim.bat&quot; rather than just &quot;gvim&quot;). If no extension is provided, &quot;.exe&quot; is assumed.</p>
<p>Signals are not supported on Windows systems. Sending a signal to a Windows process will usually cause it to exit with the signal number used.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;%s&quot; failed to start: &quot;%s&quot;</dt> 
<dd>The command specified did not even start. It may not exist, or you may not have permission to use it. The reason it could not start (as determined from $!) will be provided.</dd> 
<dt>&quot;%s&quot; unexpectedly returned exit value %d</dt> 
<dd>The command ran successfully, but returned an exit value we did not expect. The value returned is reported.</dd> 
<dt>&quot;%s&quot; died to signal &quot;%s&quot; (%d) %s</dt> 
<dd>The command was killed by a signal. The name of the signal will be reported, or &quot;UNKNOWN&quot; if it cannot be determined. The signal number is always reported. If we detected that the process dumped core, then the string &quot;and dumped core&quot; is appended.</dd> 
<dt>IPC::System::Simple::%s called with no arguments</dt> 
<dd>You attempted to call &quot;run&quot; or &quot;capture&quot; but did not provide any arguments at all. At the very lease you need to supply a command to run.</dd> 
<dt>IPC::System::Simple::%s called with no command</dt> 
<dd>You called &quot;run&quot; or &quot;capture&quot; with a list of acceptable exit values, but no actual command.</dd> 
<dt>IPC::System::Simple::%s called with tainted argument &quot;%s&quot;</dt> 
<dd>You called &quot;run&quot; or &quot;capture&quot; with tainted (untrusted) arguments, which is almost certainly a bad idea. To untaint your arguments you'll need to pass your data through a regular expression and use the resulting match variables. See &quot;Laundering and Detecting Tainted Data&quot; in perlsec for more information.</dd> 
<dt>IPC::System::Simple::%s called with tainted environment $ENV{%s}</dt> 
<dd>You called &quot;run&quot; or &quot;capture&quot; but part of your environment was tainted (untrusted). You should either delete the named environment variable before calling &quot;run&quot;, or set it to an untainted value (usually one set inside your program). See &quot;Cleaning Up Your Path&quot; in perlsec for more information.</dd> 
<dt>Error in IPC::System::Simple plumbing: &quot;%s&quot; - &quot;%s&quot;</dt> 
<dd>Implementing the &quot;capture&quot; command involves dark and terrible magicks involving pipes, and one of them has sprung a leak. This could be due to a lack of file descriptors, although there are other possibilities. <p>If you are able to reproduce this error, you are encouraged to submit a bug report according to the &quot;Reporting bugs&quot; section below.</p> </dd> 
<dt>Internal error in IPC::System::Simple: &quot;%s&quot;</dt> 
<dd>You've found a bug in &quot;IPC::System::Simple&quot;. Please check to see if an updated version of &quot;IPC::System::Simple&quot; is available. If not, please file a bug report according to the &quot;Reporting bugs&quot; section below.</dd> 
<dt>IPC::System::Simple::%s called with undefined command</dt> 
<dd>You've passed the undefined value as a command to be executed. While this is a very Zen-like action, it's not supported by Perl's current implementation.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>This module depends upon Win32::Process when used on Win32 system. &quot;Win32::Process&quot; is bundled as a core module in ActivePerl 5.6 and above.</p>
<p>There are no non-core dependencies on non-Win32 systems.</p> <h2>COMPARISON TO OTHER APIs</h2>
<p>Perl provides a range of in-built functions for handling external commands, and CPAN provides even more. The &quot;IPC::System::Simple&quot; differentiates itself from other options by providing:</p>
<dl> 
<dt>Extremely detailed diagnostics</dt> 
<dd>The diagnostics produced by &quot;IPC::System::Simple&quot; are designed to provide as much information as possible. Rather than requiring the developer to inspect $?, &quot;IPC::System::Simple&quot; does the hard work for you. <p>If an odd exit status is provided, you're informed of what it is. If a signal kills your process, you are informed of both its name and number. If tainted data or environment prevents your command from running, you are informed of exactly which data or environmental variable is tainted.</p> </dd> 
<dt>Exceptions on failure</dt> 
<dd>&quot;IPC::System::Simple&quot; takes an aggressive approach to error handling. Rather than allow commands to fail silently, exceptions are thrown when unexpected results are seen. This allows for easy development using a try/catch style, and avoids the possibility of accidentally continuing after a failed command.</dd> 
<dt>Easy access to exit status</dt> 
<dd>The &quot;run&quot;, &quot;system&quot; and &quot;capture&quot; commands all set $EXITVAL, making it easy to determine the exit status of a command. Additionally, the &quot;system&quot; and &quot;run&quot; interfaces return the exit status.</dd> 
<dt>Consistent interfaces</dt> 
<dd>When called with multiple arguments, the &quot;run&quot;, &quot;system&quot; and &quot;capture&quot; interfaces <i>never</i> invoke the shell. This differs from the in-built Perl &quot;system&quot; command which may invoke the shell under Windows when called with multiple arguments. It differs from the in-built Perl backticks operator which always invokes the shell.</dd>
</dl> <h2>BUGS</h2>
<p>When &quot;system&quot; is exported, the exotic form &quot;system { $cmd } @args&quot; is not supported. Attemping to use the exotic form is a syntax error. This affects the calling package <i>only</i>. Use &quot;CORE::system&quot; if you need it, or consider using the autodie module to replace &quot;system&quot; with lexical scope.</p>
<p>Core dumps are only checked for when a process dies due to a signal. It is not believed there are any systems where processes can dump core without dying to a signal.</p>
<p>&quot;WIFSTOPPED&quot; status is not checked, as perl never spawns processes with the &quot;WUNTRACED&quot; option.</p>
<p>Signals are not supported under Win32 systems, since they don't work at all like Unix signals. Win32 signals cause commands to exit with a given exit value, which this modules <i>does</i> capture.</p> <h3>Reporting bugs</h3>
<p>Before reporting a bug, please check to ensure you are using the most recent version of &quot;IPC::System::Simple&quot;. Your problem may have already been fixed in a new release.</p>
<p>You can find the &quot;IPC::System::Simple&quot; bug-tracker at &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=IPC-System-Simple&gt; . Please check to see if your bug has already been reported; if in doubt, report yours anyway.</p>
<p>Submitting a patch and/or failing test case will greatly expedite the fixing of bugs.</p> <h2>FEEDBACK</h2>
<p>If you find this module useful, please consider rating it on the CPAN Ratings service at &lt;http://cpanratings.perl.org/rate/?distribution=IPC-System-Simple&gt; .</p>
<p>The module author loves to hear how &quot;IPC::System::Simple&quot; has made your life better (or worse). Feedback can be sent to &lt;pjf@perltraining.com.au&gt;.</p> <h2>SEE ALSO</h2>
<p>autodie uses &quot;IPC::System::Simple&quot; to provide succeed-or-die replacements to &quot;system&quot; (and other built-ins) with lexical scope.</p>
<p>POSIX, IPC::Run::Simple, perlipc, perlport, IPC::Run, IPC::Run3, Win32::Process</p> <h2>AUTHOR</h2>
<p>Paul Fenwick &lt;pjf@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006-2008 by Paul Fenwick</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.6.0 or, at your option, any later version of Perl 5 you may have available.</p>
