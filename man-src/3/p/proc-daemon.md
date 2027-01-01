---
title: "Proc::Daemon(3)"
name: "proc-daemon"
section: "3"
letter: "p"
url: "/docs/linux/man/3-proc-daemon/"
description: "Proc::Daemon – Run Perl program(s) as a daemon process."
---

<p>Proc::Daemon – Run Perl program(s) as a daemon process.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Proc::Daemon;
    $daemon = Proc::Daemon-&gt;new(
        work_dir =&gt; '/my/daemon/directory',
        .....
    );
    $Kid_1_PID = $daemon-&gt;Init;
    unless ( $Kid_1_PID ) {
        # code executed only by the child ...
    }
    $Kid_2_PID = $daemon-&gt;Init( { 
                    work_dir     =&gt; '/other/daemon/directory',
                    exec_command =&gt; 'perl /home/my_script.pl',
                 } );
    $pid = $daemon-&gt;Status( ... );
    $stopped = $daemon-&gt;Kill_Daemon( ... );</code></pre><h2>DESCRIPTION</h2>
<p>This module can be used by a Perl program to initialize itself as a daemon or to execute (&quot;exec&quot;) a system command as daemon. You can also check the status of the daemon (alive or dead) and you can kill the daemon.</p>
<p>A daemon is a process that runs in the background with no controlling terminal. Generally servers (like FTP, HTTP and SIP servers) run as daemon processes. Do not make the mistake to think that a daemon is a server. ;-)</p>
<p>Proc::Daemon does the following:</p>
<dl> 
<dt>1.</dt> 
<dd>The script forks a child.</dd> 
<dt>2.</dt> 
<dd>The child changes the current working directory to the value of 'work_dir'.</dd> 
<dt>3.</dt> 
<dd>The child clears the file creation mask.</dd> 
<dt>4.</dt> 
<dd>The child becomes a session leader, which detaches the program from the controlling terminal.</dd> 
<dt>5.</dt> 
<dd>The child forks another child (the final daemon process). This prevents the potential of acquiring a controlling terminal at all and detaches the daemon completely from the first parent.</dd> 
<dt>6.</dt> 
<dd>The second child closes all open file descriptors (unless you define &quot;dont_close_fh&quot; and/or &quot;dont_close_fd&quot;).</dd> 
<dt>7.</dt> 
<dd>The second child opens STDIN, STDOUT and STDERR to the location defined in the constructor (&quot;new&quot;).</dd> 
<dt>8.</dt> 
<dd>The second child returns to the calling script, or the program defined in 'exec_command' is executed and the second child never returns.</dd> 
<dt>9.</dt> 
<dd>The first child transfers the PID of the second child (daemon) to the parent. Additionally the PID of the daemon process can be written into a file if 'pid_file' is defined. Then the first child exits.</dd> 
<dt>10.</dt> 
<dd>If the parent script is looking for a return value, then the PID(s) of the child/ren will be returned. Otherwise the parent will exit.</dd>
</dl>
<p>NOTE: Because of the second fork the daemon will not be a session-leader and therefore Signals will not be send to other members of his process group. If you need the functionality of a session-leader you may want to call <b>POSIX::setsid()</b> manually at your daemon.</p>
<p>INFO: Since &quot;fork&quot; is not performed the same way on Windows systems as on Linux, this module does not work with Windows. Patches appreciated!</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( %ARGS )</dt> 
<dd>The constructor creates a new Proc::Daemon object based on the hash %ARGS. The following keys from %ARGS are used:</dd>
</dl> <dl> 
<dt>work_dir</dt> 
<dd>Defines the path to the working directory of your daemon. Defaults to &quot;/&quot;.</dd> 
<dt>setuid</dt> 
<dd>Sets the real user identifier ($&lt;) and the effective user identifier ($&gt;) for the daemon process using &quot;POSIX::setuid( ... )&quot;, in case you want to run your daemon under a different user from the parent. Obviously the first user must have the rights to switch to the new user otherwise it will stay the same. It is helpful to define the argument &quot;setuid&quot; if you start your script at boot time by init with the superuser, but wants the daemon to run under a normal user account.</dd> 
<dt>setgid</dt> 
<dd>Sets the real group identifier ($() and the effective group identifier ($)) for the daemon process using &quot;POSXI::setgid( ... )&quot;, just like &quot;setuid&quot;. As with &quot;setuid&quot;, the first user must have the rights to switch to the new group, otherwise the group id will not be changed.</dd> 
<dt>child_STDIN</dt> 
<dd>Defines the path to STDIN for your daemon. Defaults to &quot;/dev/null&quot;. Default Mode is '&lt;' (read). You can define other Mode the same way as you do using Perls &quot;open&quot; in a two-argument form.</dd> 
<dt>child_STDOUT</dt> 
<dd>Defines the path where the output of your daemon will go. Defaults to &quot;/dev/null&quot;. Default Mode is '+&gt;' (write/read). You can define other Mode the same way as you do using Perls &quot;open&quot; in a two-argument form.</dd> 
<dt>child_STDERR</dt> 
<dd>Defines the path where the error output of your daemon will go. Defaults to &quot;/dev/null&quot;. Default Mode is '+&gt;' (write/read). You can define other Mode the same way as you do using Perls &quot;open&quot; in a two-argument form, see example below.</dd> 
<dt>dont_close_fh</dt> 
<dd>If you define it, it must be an arrayref with file handles you want to preserve from the parent into the child (daemon). This may be the case if you have code below a &quot;__DATA__&quot; token in your script or module called by &quot;use&quot; or &quot;require&quot;.  <pre>    dont_close_fh =&gt; [ 'main::DATA', 'PackageName::DATA', $my_filehandle, ... ],
    </pre> <p>You can add any kind of file handle to the array (expression in single quotes or a scalar variable), including 'STDIN', 'STDOUT' and 'STDERR'. Logically the path settings from above (&quot;child_STDIN&quot;, ...) will be ignored in this case.</p> <p>DISCLAIMER: Using this argument may not detach your daemon fully from the parent! Use it at your own risk.</p> </dd> 
<dt>dont_close_fd</dt> 
<dd>Same function and disclaimer as &quot;dont_close_fh&quot;, but instead of file handles you write the numeric file descriptors inside the arrayref.</dd> 
<dt>pid_file</dt> 
<dd>Defines the path to a file (owned by the parent user) where the PID of the daemon process will be stored. Defaults to &quot;undef&quot; (= write no file).</dd> 
<dt>file_umask</dt> 
<dd>Defines umask for &quot;pid_file&quot;, &quot;child_STDIN&quot;, &quot;child_STDOUT&quot; and &quot;child_STDERR&quot; files. Defaults to 066 (other users may not modify or read the files).</dd> 
<dt>exec_command</dt> 
<dd>Scalar or arrayref with system command(s) that will be executed by the daemon via Perls &quot;exec PROGRAM_LIST&quot;. In this case the child will never return to the parents process!</dd>
</dl> <p>Example:</p>

<pre>    my $daemon = Proc::Daemon-&gt;new(
        work_dir     =&gt; '/working/daemon/directory',
        child_STDOUT =&gt; '/path/to/daemon/output.file',
        child_STDERR =&gt; '+&gt;&gt;debug.txt',
        pid_file     =&gt; 'pid.txt',
        exec_command =&gt; 'perl /home/my_script.pl',
      # or:
      # exec_command =&gt; [ 'perl /home/my_script.pl', 'perl /home/my_other_script.pl' ],
    );
</pre>
<p>In this example:</p>
<ul> <li>the PID of the daemon will be returned to $daemon in the parent process and a pid-file will be created at &quot;/working/daemon/directory/pid.txt&quot;.</li> <li>STDOUT will be open with Mode '+&gt;' (write/read) to &quot;/path/to/daemon/output.file&quot; and STDERR will be open to &quot;/working/daemon/directory/debug.txt&quot; with Mode '+&gt;&gt;' (write/read opened for appending).</li> <li>the script &quot;/home/my_script.pl&quot; will be executed by &quot;perl&quot; and run as daemon. Therefore the child process will never return to this parent script.</li>
</ul>  <h2>METHODS</h2>
<dl> 
<dt>Init( [ { %ARGS } ] )</dt> 
<dd>Become a daemon. <p>If used for the first time after &quot;new&quot;, you call &quot;Init&quot; with the object reference to start the daemon.</p>  <pre>    $pid = $daemon-&gt;Init();
    </pre> <p>If you want to use the object reference created by &quot;new&quot; for other daemons, you write &quot;Init( { %ARGS } )&quot;. %ARGS are the same as described in &quot;new&quot;. Notice that you shouldn't call &quot;Init()&quot; without argument in this case, or the next daemon will execute and/or write in the same files as the first daemon. To prevent this use at least an empty anonymous hash here.</p>  <pre>    $pid = $daemon-&gt;Init( {} );
    @pid = $daemon-&gt;Init( {
        work_dir     =&gt; '/other/daemon/directory',
        exec_command =&gt; [ 'perl /home/my_second_script.pl', 'perl /home/my_third_script.pl' ],
    } );
    </pre> <p>If you don't need the Proc::Daemon object reference in your script, you can also use the method without object reference:</p>  <pre>    $pid = Proc::Daemon::Init();
    # or
    $pid = Proc::Daemon::Init( { %ARGS } );
    </pre> <p>&quot;Init&quot; returns the PID (scalar) of the daemon to the parent, or the PIDs (array) of the daemons created if &quot;exec_command&quot; has more then one program to execute. See examples above.</p> <p>&quot;Init&quot; returns 0 to the child (daemon).</p> <p>If you call the &quot;Init&quot; method in the context without looking for a return value (void context) the parent process will &quot;exit&quot; here like in earlier versions:</p>  <pre>    Proc::Daemon::Init();
    </pre> </dd> 
<dt>Status( [ $ARG ] )</dt> 
<dd>This function checks the status of the process (daemon). Returns the PID number (alive) or 0 (dead). <p>$ARG can be a string with:</p> </dd>
</dl> <ul> <li>&quot;undef&quot;, in this case it tries to get the PID to check out of the object reference settings.</li> <li>a PID number to check.</li> <li>the path to a file containing the PID to check.</li> <li>the command line entry of the running program to check. This requires Proc::ProcessTable to be installed.</li>
</ul> 
<dl> 
<dt>Kill_Daemon( [ $ARG [, SIGNAL] ] )</dt> 
<dd>This function kills the Daemon process. Returns the number of processes successfully killed (which mostly is not the same as the PID number), or 0 if the process wasn't found. <p>$ARG is the same as of &quot;Status()&quot;. SIGNAL is an optional signal name or number as required by Perls &quot;kill&quot; function and listed out by &quot;kill -l&quot; on your system. Default value is 9 ('KILL' = non-catchable, non-ignorable kill).</p> </dd> 
<dt>Fork</dt> 
<dd>Is like the Perl built-in &quot;fork&quot;, but it retries to fork over 30 seconds if necessary and if possible to fork at all. It returns the child PID to the parent process and 0 to the child process. If the fork is unsuccessful it &quot;warn&quot;s and returns &quot;undef&quot;.</dd>
</dl> <h2>OTHER METHODS</h2>
<p>Proc::Daemon also defines some other functions. See source code for more details:</p>
<dl> 
<dt>OpenMax( [ $NUMBER ] )</dt> 
<dd>Returns the maximum file descriptor number. If undetermined $NUMBER will be returned.</dd> 
<dt>adjust_settings</dt> 
<dd>Does some fixes/adjustments on the &quot;new&quot; settings together with &quot;fix_filename&quot;.</dd> 
<dt>fix_filename( $KEYNAME )</dt> 
<dd>Prevents double use of same filename in different processes.</dd> 
<dt>get_pid( [ $STRING ] )</dt> 
<dd>Returns the wanted PID if it can be found.</dd> 
<dt>get_pid_by_proc_table_attr( $ATTR, $MATCH )</dt> 
<dd>Returns the wanted PID by looking into the process table, or &quot;undef&quot;. Requires the &quot;Proc::ProcessTable&quot; module to be installed.</dd>
</dl> <h2>NOTES</h2>
<p>&quot;Proc::Daemon::init&quot; is still available for backwards capability.</p>
<p>Proc::Daemon is now taint safe (assuming it is not passed any tainted parameters).</p> <h2>AUTHORS</h2>
<p>Primary-maintainer and code writer until version 0.03:</p>
<dl> 
<dt>•</dt> 
<dd>Earl Hood, earl@earlhood.com, http://www.earlhood.com/</dd>
</dl>
<p>Co-maintainer and code writer since version 0.04 until version 0.14:</p>
<dl> 
<dt>•</dt> 
<dd>Detlef Pilzecker, http://search.cpan.org/~deti/, http://www.secure-sip-server.net/</dd>
</dl>
<p>Co-maintainer and code writer since version 0.15:</p>
<dl> 
<dt>•</dt> 
<dd>Pavel Denisov, http://search.cpan.org/~akreal/</dd>
</dl> <h2>CREDITS</h2>
<p>Initial implementation of &quot;Proc::Daemon&quot; derived from the following sources:</p>
<ul> <li>&quot;Advanced Programming in the UNIX Environment&quot; by W. Richard Stevens. Addison-Wesley, Copyright 1992.</li> <li>&quot;UNIX Network Programming&quot;, Vol 1, by W. Richard Stevens. Prentice-Hall PTR, Copyright 1998.</li>
</ul> <h2>PREREQUISITES</h2>
<p>This module requires the &quot;POSIX&quot; module to be installed.</p>
<p>The &quot;Proc::ProcessTable&quot; module is not essentially required but it can be useful if it is installed (see above).</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/akreal/Proc-Daemon&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), POSIX, Proc::ProcessTable</p> <h2>COPYRIGHT</h2>
<p>This module is Copyright (C) 1997-2015 by Earl Hood, Detlef Pilzecker and Pavel Denisov.</p>
<p>All Rights Reserved.</p>
<p>This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
