---
title: "IPC::Cmd(3)"
name: "ipc-cmd"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-cmd/"
description: "IPC::Cmd – finding and running system commands made easy"
---

<p>IPC::Cmd – finding and running system commands made easy</p> <h2>SYNOPSIS</h2>
<pre><code>    use IPC::Cmd qw[can_run run run_forked];
    my $full_path = can_run('wget') or warn 'wget is not installed!';
    ### commands can be arrayrefs or strings ###
    my $cmd = "$full_path -b theregister.co.uk";
    my $cmd = [$full_path, '-b', 'theregister.co.uk'];
    ### in scalar context ###
    my $buffer;
    if( scalar run( command =&gt; $cmd,
                    verbose =&gt; 0,
                    buffer  =&gt; \$buffer,
                    timeout =&gt; 20 )
    ) {
        print "fetched webpage successfully: $buffer\n";
    }
    ### in list context ###
    my( $success, $error_message, $full_buf, $stdout_buf, $stderr_buf ) =
            run( command =&gt; $cmd, verbose =&gt; 0 );
    if( $success ) {
        print "this is what the command printed:\n";
        print join "", @$full_buf;
    }
    ### run_forked example ###
    my $result = run_forked("$full_path -q -O - theregister.co.uk", {'timeout' =&gt; 20});
    if ($result-&gt;{'exit_code'} eq 0 &amp;&amp; !$result-&gt;{'timeout'}) {
        print "this is what wget returned:\n";
        print $result-&gt;{'stdout'};
    }
    ### check for features
    print "IPC::Open3 available: "  . IPC::Cmd-&gt;can_use_ipc_open3;
    print "IPC::Run available: "    . IPC::Cmd-&gt;can_use_ipc_run;
    print "Can capture buffer: "    . IPC::Cmd-&gt;can_capture_buffer;
    ### don't have IPC::Cmd be verbose, ie don't print to stdout or
    ### stderr when running commands -- default is '0'
    $IPC::Cmd::VERBOSE = 0;</code></pre><h2>DESCRIPTION</h2>
<p>IPC::Cmd allows you to run commands platform independently, interactively if desired, but have them still work.</p>
<p>The &quot;can_run&quot; function can tell you if a certain binary is installed and if so where, whereas the &quot;run&quot; function can actually execute any of the commands you give it and give you a clear return value, as well as adhere to your verbosity settings.</p> <h2>CLASS METHODS</h2> <h3>$ipc_run_version = IPC::Cmd-&gt;can_use_ipc_run( [VERBOSE] )</h3>
<p>Utility function that tells you if &quot;IPC::Run&quot; is available. If the &quot;verbose&quot; flag is passed, it will print diagnostic messages if IPC::Run can not be found or loaded.</p> <h3>$ipc_open3_version = IPC::Cmd-&gt;can_use_ipc_open3( [VERBOSE] )</h3>
<p>Utility function that tells you if &quot;IPC::Open3&quot; is available. If the verbose flag is passed, it will print diagnostic messages if &quot;IPC::Open3&quot; can not be found or loaded.</p> <h3>$bool = IPC::Cmd-&gt;can_capture_buffer</h3>
<p>Utility function that tells you if &quot;IPC::Cmd&quot; is capable of capturing buffers in it's current configuration.</p> <h3>$bool = IPC::Cmd-&gt;can_use_run_forked</h3>
<p>Utility function that tells you if &quot;IPC::Cmd&quot; is capable of providing &quot;run_forked&quot; on the current platform.</p> <h2>FUNCTIONS</h2> <h3>$path = can_run( PROGRAM );</h3>
<p>&quot;can_run&quot; takes only one argument: the name of a binary you wish to locate. &quot;can_run&quot; works much like the unix binary &quot;which&quot; or the bash command &quot;type&quot;, which scans through your path, looking for the requested binary.</p>
<p>Unlike &quot;which&quot; and &quot;type&quot;, this function is platform independent and will also work on, for example, Win32.</p>
<p>If called in a scalar context it will return the full path to the binary you asked for if it was found, or &quot;undef&quot; if it was not.</p>
<p>If called in a list context and the global variable $INSTANCES is a true value, it will return a list of the full paths to instances of the binary where found in &quot;PATH&quot;, or an empty list if it was not found.</p> <h3>$ok | ($ok, $err, $full_buf, $stdout_buff, $stderr_buff) = run( command =&gt; COMMAND, [verbose =&gt; BOOL, buffer =&gt; \$SCALAR, timeout =&gt; DIGIT] );</h3>
<p>&quot;run&quot; takes 4 arguments:</p>
<dl> 
<dt>command</dt> 
<dd>This is the command to execute. It may be either a string or an array reference. This is a required argument. <p>See &quot;Caveats&quot; for remarks on how commands are parsed and their limitations.</p> </dd> 
<dt>verbose</dt> 
<dd>This controls whether all output of a command should also be printed to STDOUT/STDERR or should only be trapped in buffers (NOTE: buffers require IPC::Run to be installed, or your system able to work with IPC::Open3). <p>It will default to the global setting of $IPC::Cmd::VERBOSE, which by default is 0.</p> </dd> 
<dt>buffer</dt> 
<dd>This will hold all the output of a command. It needs to be a reference to a scalar. Note that this will hold both the STDOUT and STDERR messages, and you have no way of telling which is which. If you require this distinction, run the &quot;run&quot; command in list context and inspect the individual buffers. <p>Of course, this requires that the underlying call supports buffers. See the note on buffers above.</p> </dd> 
<dt>timeout</dt> 
<dd>Sets the maximum time the command is allowed to run before aborting, using the built-in alarm() call. If the timeout is triggered, the &quot;errorcode&quot; in the return value will be set to an object of the &quot;IPC::Cmd::TimeOut&quot; class. See the &quot;error message&quot; section below for details. <p>Defaults to 0, meaning no timeout is set.</p> </dd>
</dl>
<p>&quot;run&quot; will return a simple &quot;true&quot; or &quot;false&quot; when called in scalar context. In list context, you will be returned a list of the following items:</p>
<dl> 
<dt>success</dt> 
<dd>A simple boolean indicating if the command executed without errors or not.</dd> 
<dt>error message</dt> 
<dd>If the first element of the return value (&quot;success&quot;) was 0, then some error occurred. This second element is the error message the command you requested exited with, if available. This is generally a pretty printed value of $? or $@. See &quot;perldoc perlvar&quot; for details on what they can contain. If the error was a timeout, the &quot;error message&quot; will be prefixed with the string &quot;IPC::Cmd::TimeOut&quot;, the timeout class.</dd> 
<dt>full_buffer</dt> 
<dd>This is an array reference containing all the output the command generated. Note that buffers are only available if you have IPC::Run installed, or if your system is able to work with IPC::Open3 -- see below). Otherwise, this element will be &quot;undef&quot;.</dd> 
<dt>out_buffer</dt> 
<dd>This is an array reference containing all the output sent to STDOUT the command generated. The notes from &quot;full_buffer&quot; apply.</dd> 
<dt>error_buffer</dt> 
<dd>This is an arrayreference containing all the output sent to STDERR the command generated. The notes from &quot;full_buffer&quot; apply.</dd>
</dl>
<p>See the &quot;HOW IT WORKS&quot; section below to see how &quot;IPC::Cmd&quot; decides what modules or function calls to use when issuing a command.</p> <h3>$hashref = run_forked( COMMAND, { child_stdin =&gt; SCALAR, timeout =&gt; DIGIT, stdout_handler =&gt; CODEREF, stderr_handler =&gt; CODEREF} );</h3>
<p>&quot;run_forked&quot; is used to execute some program or a coderef, optionally feed it with some input, get its return code and output (both stdout and stderr into separate buffers). In addition, it allows to terminate the program if it takes too long to finish.</p>
<p>The important and distinguishing feature of run_forked is execution timeout which at first seems to be quite a simple task but if you think that the program which you're spawning might spawn some children itself (which in their turn could do the same and so on) it turns out to be not a simple issue.</p>
<p>&quot;run_forked&quot; is designed to survive and successfully terminate almost any long running task, even a fork bomb in case your system has the resources to survive during given timeout.</p>
<p>This is achieved by creating separate watchdog process which spawns the specified program in a separate process session and supervises it: optionally feeds it with input, stores its exit code, stdout and stderr, terminates it in case it runs longer than specified.</p>
<p>Invocation requires the command to be executed or a coderef and optionally a hashref of options:</p>
<dl> 
<dt>&quot;timeout&quot;</dt> 
<dd>Specify in seconds how long to run the command before it is killed with SIG_KILL (9), which effectively terminates it and all of its children (direct or indirect).</dd> 
<dt>&quot;child_stdin&quot;</dt> 
<dd>Specify some text that will be passed into the &quot;STDIN&quot; of the executed program.</dd> 
<dt>&quot;stdout_handler&quot;</dt> 
<dd>Coderef of a subroutine to call when a portion of data is received on STDOUT from the executing program.</dd> 
<dt>&quot;stderr_handler&quot;</dt> 
<dd>Coderef of a subroutine to call when a portion of data is received on STDERR from the executing program.</dd> 
<dt>&quot;wait_loop_callback&quot;</dt> 
<dd>Coderef of a subroutine to call inside of the main waiting loop (while &quot;run_forked&quot; waits for the external to finish or fail). It is useful to stop running external process before it ends by itself, e.g.  <pre>  my $r = run_forked(&quot;some external command&quot;, {
          'wait_loop_callback' =&gt; sub {
          if (condition) {
              kill(1, $$);
          }
          },
          'terminate_on_signal' =&gt; 'HUP',
          });
    </pre> <p>Combined with &quot;stdout_handler&quot; and &quot;stderr_handler&quot; allows terminating external command based on its output. Could also be used as a timer without engaging with alarm (signals).</p> <p>Remember that this code could be called every millisecond (depending on the output which external command generates), so try to make it as lightweight as possible.</p> </dd> 
<dt>&quot;discard_output&quot;</dt> 
<dd>Discards the buffering of the standard output and standard errors for return by <b>run_forked()</b>. With this option you have to use the std*_handlers to read what the command outputs. Useful for commands that send a lot of output.</dd> 
<dt>&quot;terminate_on_parent_sudden_death&quot;</dt> 
<dd>Enable this option if you wish all spawned processes to be killed if the initially spawned process (the parent) is killed or dies without waiting for child processes.</dd>
</dl>
<p>&quot;run_forked&quot; will return a HASHREF with the following keys:</p>
<dl> 
<dt>&quot;exit_code&quot;</dt> 
<dd>The exit code of the executed program.</dd> 
<dt>&quot;timeout&quot;</dt> 
<dd>The number of seconds the program ran for before being terminated, or 0 if no timeout occurred.</dd> 
<dt>&quot;stdout&quot;</dt> 
<dd>Holds the standard output of the executed command (or empty string if there was no STDOUT output or if &quot;discard_output&quot; was used; it's always defined!)</dd> 
<dt>&quot;stderr&quot;</dt> 
<dd>Holds the standard error of the executed command (or empty string if there was no STDERR output or if &quot;discard_output&quot; was used; it's always defined!)</dd> 
<dt>&quot;merged&quot;</dt> 
<dd>Holds the standard output and error of the executed command merged into one stream (or empty string if there was no output at all or if &quot;discard_output&quot; was used; it's always defined!)</dd> 
<dt>&quot;err_msg&quot;</dt> 
<dd>Holds some explanation in the case of an error.</dd>
</dl> <h3>$q = QUOTE</h3>
<p>Returns the character used for quoting strings on this platform. This is usually a &quot;'&quot; (single quote) on most systems, but some systems use different quotes. For example, &quot;Win32&quot; uses &quot;&quot;&quot; (double quote).</p>
<p>You can use it as follows:</p>

<pre>  use IPC::Cmd qw[run QUOTE];
  my $cmd = q[echo ] . QUOTE . q[foo bar] . QUOTE;
</pre>
<p>This makes sure that &quot;foo bar&quot; is treated as a string, rather than two separate arguments to the &quot;echo&quot; function.</p> <h2>HOW IT WORKS</h2>
<p>&quot;run&quot; will try to execute your command using the following logic:</p>
<ul> <li>If you have &quot;IPC::Run&quot; installed, and the variable $IPC::Cmd::USE_IPC_RUN is set to true (See the &quot;Global Variables&quot; section) use that to execute the command. You will have the full output available in buffers, interactive commands are sure to work and you are guaranteed to have your verbosity settings honored cleanly.</li> <li>Otherwise, if the variable $IPC::Cmd::USE_IPC_OPEN3 is set to true (See the &quot;Global Variables&quot; section), try to execute the command using IPC::Open3. Buffers will be available on all platforms, interactive commands will still execute cleanly, and also your verbosity settings will be adhered to nicely;</li> <li>Otherwise, if you have the &quot;verbose&quot; argument set to true, we fall back to a simple system() call. We cannot capture any buffers, but interactive commands will still work.</li> <li>Otherwise we will try and temporarily redirect STDERR and STDOUT, do a system() call with your command and then re-open STDERR and STDOUT. This is the method of last resort and will still allow you to execute your commands cleanly. However, no buffers will be available.</li>
</ul> <h2>Global Variables</h2>
<p>The behaviour of IPC::Cmd can be altered by changing the following global variables:</p> <h3>$IPC::Cmd::VERBOSE</h3>
<p>This controls whether IPC::Cmd will print any output from the commands to the screen or not. The default is 0.</p> <h3>$IPC::Cmd::USE_IPC_RUN</h3>
<p>This variable controls whether IPC::Cmd will try to use IPC::Run when available and suitable.</p> <h3>$IPC::Cmd::USE_IPC_OPEN3</h3>
<p>This variable controls whether IPC::Cmd will try to use IPC::Open3 when available and suitable. Defaults to true.</p> <h3>$IPC::Cmd::WARN</h3>
<p>This variable controls whether run-time warnings should be issued, like the failure to load an &quot;IPC::*&quot; module you explicitly requested.</p>
<p>Defaults to true. Turn this off at your own risk.</p> <h3>$IPC::Cmd::INSTANCES</h3>
<p>This variable controls whether &quot;can_run&quot; will return all instances of the binary it finds in the &quot;PATH&quot; when called in a list context.</p>
<p>Defaults to false, set to true to enable the described behaviour.</p> <h3>$IPC::Cmd::ALLOW_NULL_ARGS</h3>
<p>This variable controls whether &quot;run&quot; will remove any empty/null arguments it finds in command arguments.</p>
<p>Defaults to false, so it will remove null arguments. Set to true to allow them.</p> <h2>Caveats</h2>
<dl> 
<dt>Whitespace and IPC::Open3 / <b>system()</b></dt> 
<dd>When using &quot;IPC::Open3&quot; or &quot;system&quot;, if you provide a string as the &quot;command&quot; argument, it is assumed to be appropriately escaped. You can use the &quot;QUOTE&quot; constant to use as a portable quote character (see above). However, if you provide an array reference, special rules apply: <p>If your command contains <b>special characters</b> (&lt; &gt; | &amp;), it will be internally stringified before executing the command, to avoid that these special characters are escaped and passed as arguments instead of retaining their special meaning.</p> <p>However, if the command contained arguments that contained whitespace, stringifying the command would lose the significance of the whitespace. Therefore, &quot;IPC::Cmd&quot; will quote any arguments containing whitespace in your command if the command is passed as an arrayref and contains special characters.</p> </dd> 
<dt>Whitespace and IPC::Run</dt> 
<dd>When using &quot;IPC::Run&quot;, if you provide a string as the &quot;command&quot; argument, the string will be split on whitespace to determine the individual elements of your command. Although this will usually just Do What You Mean, it may break if you have files or commands with whitespace in them. <p>If you do not wish this to happen, you should provide an array reference, where all parts of your command are already separated out. Note however, if there are extra or spurious whitespaces in these parts, the parser or underlying code may not interpret it correctly, and cause an error.</p> <p>Example: The following code</p>  <pre>    gzip -cdf foo.tar.gz | tar -xf -
    </pre> <p>should either be passed as</p>  <pre>    &quot;gzip -cdf foo.tar.gz | tar -xf -&quot;
    </pre> <p>or as</p>  <pre>    ['gzip', '-cdf', 'foo.tar.gz', '|', 'tar', '-xf', '-']
    </pre> <p>But take care not to pass it as, for example</p>  <pre>    ['gzip -cdf foo.tar.gz', '|', 'tar -xf -']
    </pre> <p>Since this will lead to issues as described above.</p> </dd> 
<dt>IO Redirect</dt> 
<dd>Currently it is too complicated to parse your command for IO redirections. For capturing STDOUT or STDERR there is a work around however, since you can just inspect your buffers for the contents.</dd> 
<dt>Interleaving STDOUT/STDERR</dt> 
<dd>Neither IPC::Run nor IPC::Open3 can interleave STDOUT and STDERR. For short bursts of output from a program, e.g. this sample,  <pre>    for ( 1..4 ) {
        $_ % 2 ? print STDOUT $_ : print STDERR $_;
    }
    </pre> <p>IPC::[Run|Open3] will first read all of STDOUT, then all of STDERR, meaning the output looks like '13' on STDOUT and '24' on STDERR, instead of</p>  <pre>    1
    2
    3
    4
    </pre> <p>This has been recorded in rt.cpan.org as bug #37532: Unable to interleave STDOUT and STDERR.</p> </dd>
</dl> <h2>See Also</h2>
<p>IPC::Run, IPC::Open3</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to James Mastros and Martijn van der Streek for their help in getting IPC::Open3 to behave nicely.</p>
<p>Thanks to Petya Kohts for the &quot;run_forked&quot; code.</p> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-ipc-cmd@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Original author: Jos Boumans &lt;kane@cpan.org&gt;. Current maintainer: Chris Williams &lt;bingos@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
