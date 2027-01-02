---
title: "MooseX::Daemonize(3)"
name: "moosex-daemonize"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-daemonize/"
description: "MooseX::Daemonize – Role for daemonizing your Moose based application"
---

<p>MooseX::Daemonize – Role for daemonizing your Moose based application</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Daemon;
    use Moose;
    with qw(MooseX::Daemonize);
    # ... define your class ....
    after start =&gt; sub {
        my $self = shift;
        return unless $self-&gt;is_daemon;
        # your daemon code here ...
    };
    # then in your script ...
    my $daemon = My::Daemon-&gt;new_with_options();
    my ($command) = @{$daemon-&gt;extra_argv}
    defined $command || die "No command specified";
    $daemon-&gt;start   if $command eq 'start';
    $daemon-&gt;status  if $command eq 'status';
    $daemon-&gt;restart if $command eq 'restart';
    $daemon-&gt;stop    if $command eq 'stop';
    warn($daemon-&gt;status_message);
    exit($daemon-&gt;exit_code);</code></pre><h2>DESCRIPTION</h2>
<p>Often you want to write a persistent daemon that has a pid file, and responds appropriately to Signals. This module provides a set of basic roles as an infrastructure to do that.</p> <h2>WARNING</h2>
<p>The maintainers of this module now recommend using Daemon::Control instead.</p> <h2>CAVEATS</h2>
<p>When going into background MooseX::Daemonize closes all open file handles. This may interfere with you logging because it may also close the log file handle you want to write to. To prevent this you can either defer opening the log file until after start. Alternatively, use can use the 'dont_close_all_files' option either from the command line or in your .sh script.</p>
<p>Assuming you want to use Log::Log4perl for example you could expand the MooseX::Daemonize example above like this.</p>

<pre>    after start =&gt; sub {
        my $self = shift;
        return unless $self-&gt;is_daemon;
        Log::Log4perl-&gt;init(\$log4perl_config);
        my $logger = Log::Log4perl-&gt;get_logger();
        $logger-&gt;info(&quot;Daemon started&quot;);
        # your daemon code here ...
    };
</pre> <h2>ATTRIBUTES</h2>
<p>This list includes attributes brought in from other roles as well we include them here for ease of documentation. All of these attributes are settable though MooseX::Getopt's command line handling, with the exception of &quot;is_daemon&quot;.</p>
<dl> 
<dt><i>progname Path::Class::Dir | Str</i></dt> 
<dd>The name of our daemon, defaults to &quot;$package_name =~ s/::/_/&quot;;</dd> 
<dt><i>pidbase Path::Class::Dir | Str</i></dt> 
<dd>The base for our PID, defaults to &quot;/var/run/&quot;</dd> 
<dt><i>basedir Path::Class::Dir | Str</i></dt> 
<dd>The directory we chdir to; defaults to &quot;/&quot;.</dd> 
<dt><i>pidfile MooseX::Daemonize::Pid::File | Str</i></dt> 
<dd>The file we store our PID in, defaults to &quot;$pidbase/$progname.pid&quot;</dd> 
<dt><i>foreground Bool</i></dt> 
<dd>If true, the process won't background. Useful for debugging. This option can be set via Getopt's -f.</dd> 
<dt><i>no_double_fork Bool</i></dt> 
<dd>If true, the process will not perform the typical double-fork, which is extra added protection from your process accidentally acquiring a controlling terminal. More information can be found by Googling &quot;double fork daemonize&quot;.</dd> 
<dt><i>ignore_zombies Bool</i></dt> 
<dd>If true, the process will not clean up zombie processes. Normally you don't want this.</dd> 
<dt><i>dont_close_all_files Bool</i></dt> 
<dd>If true, the objects open filehandles will not be closed when daemonized. Normally you don't want this.</dd> 
<dt><i>is_daemon Bool</i></dt> 
<dd>If true, the process is the backgrounded daemon process, if false it is the parent process. This is useful for example in an &quot;after 'start' =&quot; sub { }&gt; block. <p><b>NOTE:</b> This option is explicitly <b>not</b> available through MooseX::Getopt.</p> </dd> 
<dt><i>stop_timeout</i></dt> 
<dd>Number of seconds to wait for the process to stop, before trying harder to kill it. Defaults to 2 seconds.</dd>
</dl>
<p>These are the internal attributes, which are not available through MooseX::Getopt.</p>
<dl> 
<dt><i>exit_code Int</i></dt> 
 
<dt><i>status_message Str</i></dt> 

</dl> <h2>METHODS</h2> <h3>Daemon Control Methods</h3>
<p>These methods can be used to control the daemon behavior. Every effort has been made to have these methods DWIM (Do What I Mean), so that you can focus on just writing the code for your daemon.</p>
<p>Extending these methods is best done with the Moose method modifiers, such as &quot;before&quot;, &quot;after&quot; and &quot;around&quot;.</p>
<dl> 
<dt><b>start</b></dt> 
<dd>Setup a pidfile, fork, then setup the signal handlers.</dd> 
<dt><b>stop</b></dt> 
<dd>Stop the process matching the pidfile, and unlinks the pidfile.</dd> 
<dt><b>restart</b></dt> 
<dd>Literally this is:  <pre>    $self-&gt;stop();
    $self-&gt;start();
    </pre> </dd> 
<dt><b>status</b></dt> 
 
<dt><b>shutdown</b></dt> 

</dl> <h3>Pidfile Handling Methods</h3>
<dl> 
<dt><b>init_pidfile</b></dt> 
<dd>This method will create a MooseX::Daemonize::Pid::File object and tell it to store the PID in the file &quot;$pidbase/$progname.pid&quot;.</dd> 
<dt><b>check</b></dt> 
<dd>This checks to see if the daemon process is currently running by checking the pidfile.</dd> 
<dt><b>get_pid</b></dt> 
<dd>Returns the PID of the daemon process.</dd> 
<dt><b>save_pid</b></dt> 
<dd>Write the pidfile.</dd> 
<dt><b>remove_pid</b></dt> 
<dd>Removes the pidfile.</dd>
</dl> <h3>Signal Handling Methods</h3>
<dl> 
<dt><b>setup_signals</b></dt> 
<dd>Setup the signal handlers, by default it only sets up handlers for SIGINT and SIGHUP. If you wish to add more signals just use the &quot;after&quot; method modifier and add them.</dd> 
<dt><b>handle_sigint</b></dt> 
<dd>Handle a INT signal, by default calls &quot;$self-&quot;<b>stop()</b>&gt;</dd> 
<dt><b>handle_sighup</b></dt> 
<dd>Handle a HUP signal. By default calls &quot;$self-&quot;<b>restart()</b>&gt;</dd>
</dl> <h3>Exit Code Methods</h3>
<p>These are overridable constant methods used for setting the exit code.</p>
<dl> 
<dt>OK</dt> 
<dd>Returns 0.</dd> 
<dt>ERROR</dt> 
<dd>Returns 1.</dd>
</dl> <h3>Introspection</h3>
<dl> 
<dt><b>meta()</b></dt> 
<dd>The meta() method from Class::MOP::Class</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>Moose, MooseX::Getopt, MooseX::Types::Path::Class and POSIX</p> <h2>INCOMPATIBILITIES</h2>
<p>Obviously this will not work on Windows.</p> <h2>SEE ALSO</h2>
<p>Daemon::Control, Proc::Daemon, Daemon::Generic</p> <h2>THANKS</h2>
<p>Mike Boyko, Matt S. Trout, Stevan Little, Brandon Black, Ash Berlin and the #moose denizens</p>
<p>Some bug fixes sponsored by Takkle Inc.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Daemonize&gt; (or bug-MooseX-Daemonize@rt.cpan.org &lt;mailto:bug-MooseX-Daemonize@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Michael Reddick &lt;michael.reddick@gmail.com&gt;</li> <li>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</li> <li>Ash Berlin &lt;ash@cpan.org&gt;</li> <li>Brandon L Black &lt;blblack@gmail.com&gt;</li> <li>Jonathan Sailor &lt;jsailor@cpan.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Michael Schwern &lt;mschwern@cpan.org&gt;</li> <li>Shoichi Kaji &lt;skaji@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Chisel Wright &lt;chisel@chizography.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Chris Prather.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
