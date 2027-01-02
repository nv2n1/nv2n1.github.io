---
title: "App::Control(3)"
name: "app-control"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-control/"
description: "App::Control – Perl module for apachectl style control of another script or executable"
---

<p>App::Control – Perl module for apachectl style control of another script or executable</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::Control;
    my $ctl = App::Control-&gt;new(
        EXEC =&gt; $exec,
        ARGS =&gt; \@args,
        PIDFILE =&gt; $pidfile,
        SLEEP =&gt; 1,
        VERBOSE =&gt; 1,
    );
    my $pid = $ctl-&gt;pid;
    if ( $ctl-&gt;running )
    {
        print "$pid is running\n";
    }
    else
    {
        print "$pid is not running\n";
    }
    # or alternatively ...
    print $ctl-&gt;status;
    $ctl-&gt;start;
    # or alternatively ...
    $ctl-&gt;cmd( 'start' );
    $ctl-&gt;stop;
    $ctl-&gt;hup;
    $ctl-&gt;restart;</code></pre><h2>DESCRIPTION</h2>
<p>App::Control is a simple module to replicate the kind of functionality you get with apachectl to control apache, but for any script or executable. There is a very simple OO interface, where the constructor is used to specify the executable, command line arguments, and pidfile, and various methods (start, stop, etc.) are used to control the executable in the obvious way.</p>
<p>The module is intended to be used in a simple wrapper control script. Currently the module does a fork and exec to start the executable, and sets the signal handler for SIGCHLD to 'IGNORE' to avoid zombie processes.</p> <h2>CONSTRUCTOR</h2>
<p>The constructor is called with a hash of options in the standard way. The options are as follows:</p> <h3>EXEC</h3>
<p>Path to the executable to be controlled. This option is REQUIRED.</p> <h3>ARGS</h3>
<p>Command line arguments for the executable. This option is OPTIONAL, but if set, should be an ARRAY reference.</p> <h3>PIDFILE</h3>
<p>Path to the pidfile for the executable. This need not exists, but the constructor will die if it thinks it can't create it. If the path where the pidfile lives doesn't exist the constructor will try to create it. This option is REQUIRED.</p> <h3>IGNOREFILE</h3>
<p>The ignore file allows you to temporarily disable the control functionality. Suppose you have a chkdaemon / crontab entry that restarts a service; specifying an IGNOREFILE means that you can disable this wihtout having to edit the relevant config files.</p> <h3>CREATE_PIDFILE</h3>
<p>By default, App::Control depends on the application to manage the pid file. This is consistent will analogous utilities (apachectl, chkdaemon, etc.), but if you would like App::Control to create and remove pid files for you, then set this option to a true value.</p> <h3>SLEEP</h3>
<p>Number of seconds to sleep before checking that the process has been started. If the start fails, the control script will loop with a SLEEP delay per iteration until it has (see &lt;&quot;LOOP&quot;&gt;). Default is 1 second.</p>
<p>head2 LOOP</p>
<p>Number of times to loop before giving up on starting the process.</p> <h3>VERBOSE</h3>
<p>If set to a true value, the module will output verbose messages to STDERR.</p> <h2>METHODS</h2> <h3>start</h3>
<p>Start the executable specified in the constructor. This method waits until it is convinced that the executable has started. It then writes the new pid to the pidfile.</p> <h3>stop</h3>
<p>Stop the executable specified in the constructor. It assumes that the pid listed in the pidfile specified in the constructor is the process to kill. This method waits until it is convinced that the executable has stopped.</p> <h3>hup</h3>
<p>Send a SIGHUP to the executable.</p> <h3>restart</h3>
<p>Basically; stop if running, and then start.</p> <h3>status</h3>
<p>Returns a status message along the lines of &quot;$exec ($pid) is / is not running&quot;.</p> <h3>cmd</h3>
<p>All of the above methods can also be invoked using cmd; i.e.:</p>

<pre>    $ctl-&gt;start;
</pre>
<p>is equivilent to:</p>

<pre>    $ctl-&gt;cmd( 'start' );
</pre>
<p>give or take a call to AUTOLOAD!</p> <h3>pid</h3>
<p>Returns the current value of the pid in the pidfile.</p> <h3>running</h3>
<p>returns true if the pid in the pidfile is running.</p> <h2>AUTHOR</h2>
<p>Ave Wrigley &lt;ave.wrigley@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 Ave Wrigley. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
