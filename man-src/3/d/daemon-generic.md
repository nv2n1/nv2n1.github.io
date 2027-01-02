---
title: "Daemon::Generic(3)"
name: "daemon-generic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-daemon-generic/"
description: "Daemon::Generic provides a framework for starting, stopping, reconfiguring daemon-like programs."
---

<pre> Daemon::Generic - framework to provide start/stop/reload for a daemon
</pre> <h2>SYNOPSIS</h2>
<pre><code> use Daemon::Generic;
 sub gd_run { ... stuff }
 newdaemon();</code></pre><h2>DESCRIPTION</h2>
<p>Daemon::Generic provides a framework for starting, stopping, reconfiguring daemon-like programs. The framework provides for standard commands that work for as init.d files and as apachectl-like commands.</p>
<p>Programs that use Daemon::Generic subclass Daemon::Generic to override its behavior. Almost everything that Genric::Daemon does can be overridden as needed.</p> <h2>EXAMPLE USAGE OUTPUT</h2>
<p>Unless overridden, the usage output for your program will look something like this:</p>

<pre> Usage: $progname [ -c file ] [ -f ] { start | stop | reload | restart | help | version | check }
  -c            Specify configuration file (defaults to $configfile)
  -f            Run in the foreground (don't detach)
  start         Starts a new $progname if there isn't one running already
  stop          Stops a running $progname
  reload        Causes a running $progname to reload it's config file.  Starts
                a new one if none is running.
  restart       Stops a running $progname if one is running.  Starts a new one.
  check         Check the configuration file and report the daemon state
  help          Display this usage info
  version       Display the version of $progname
</pre> <h2>CONSTRUCTION</h2>
<p>To hand control over to &quot;Daemon::Generic&quot;, call &quot;newdaemon()&quot;. Control will be handed back through method calls to functions you define.</p>
<p>Your @ISA will be modified to include &quot;Daemon::Generic&quot; if if it isn't already there.</p>
<p>These are the arguments to &quot;newdaemon()&quot;. Defaults are in (parenthesis).</p>
<dl> 
<dt>progname</dt> 
<dd>($0) The name of this program. This will be used for logging and for naming the PID file.</dd> 
<dt>configfile</dt> 
<dd>(&quot;/etc/$progname.conf&quot;) The location of the configuration file for this daemon.</dd> 
<dt>pidbase</dt> 
<dd>(/var/run/$progname) We include the configuration file name as part of the pid file in case there are multiple instances of this daemon. The pidbase is the part of the PID file that does not include the configuration file name.</dd> 
<dt>pidfile</dt> 
<dd>(&quot;$pidbase.$configfile.pid&quot;) The location of the process id file.</dd> 
<dt>foreground</dt> 
<dd>(0) Do not detach/daemon and run in the foreground instead.</dd> 
<dt>debug</dt> 
<dd>(0) Turn on debugging.</dd> 
<dt>no_srand</dt> 
<dd>(0) Normall <b>srand()</b> is called. If no_srand is set then <b>srand()</b> won't be called.</dd> 
<dt>options</dt> 
<dd>() Additional arguments for Getopt::Long::GetOptions which is used to parse @ARGV. Alternatively: define &quot;&amp;gd_more_opt()&quot;.</dd> 
<dt>minimum_args</dt> 
<dd>(1) Minimum number of @ARGV arguments after flags have been processed.</dd> 
<dt>maximum_args</dt> 
<dd>(1) Maximum number of @ARGV arguments after flags have been processed.</dd> 
<dt>version</dt> 
<dd>($pkg::VERSION) The version number of the daemon.</dd> 
<dt>logpriority</dt> 
<dd>Used for &quot;logger -p&quot;.</dd>
</dl> <h2>MUST-OVERRIDE CALLBACK METHODS</h2>
<p>The package that subclasses Daemon::Generic must provide the following callback methods.</p>
<dl> 
<dt><b>gd_run()</b></dt> 
<dd>This is where you put your main program. <p>It is okay to change userid/group as the first action of <b>gd_run()</b>.</p> </dd>
</dl> <h2>MAY-OVERRIDE CALLBACK METHODS</h2>
<p>The package that subclasses Daemon::Generic does not have to override these methods but it may want to.</p>
<dl> 
<dt><b>gd_preconfig()</b></dt> 
<dd>&quot;gd_preconfig()&quot; is called to parse the configuration file (&quot;$self-&gt;{configfile}&quot;). Preconfig is called on all invocations of the daemon (&quot;daemon reload&quot;, &quot;daemon check&quot;, &quot;daemon stop&quot;, etc). It shouldn't start anything but it can and should verify that the config file is fine. <p>The return value should be a hash. With one exception, the return value is only used by &quot;gd_postconfig()&quot;. The exception is that &quot;gd_preconfig()&quot; may return a revised PID file location (key &quot;pidfile&quot;).</p> <p>Most uses of Daemon::Generic should define &quot;gd_preconfig&quot;.</p> </dd> 
<dt>gd_postconfig(%config)</dt> 
<dd><b>Postconfig()</b> is called only when the daemon is actually starting up. (Or on reconfigs). It is passed the return value from &quot;gd_preconfig&quot;.</dd> 
<dt><b>gd_setup_signals()</b></dt> 
<dd>Set things up so that SIGHUP calls <b>gd_reconfig_event()</b> and SIGINT calls <b>gd_quit_event()</b>. It will call these at any time so if you want to delay signal delivery or something you should override this method.</dd> 
<dt><b>gd_getopt()</b></dt> 
<dd>This is invoked to parse the command line. Useful things to modify are:</dd>
</dl> <dl> 
<dt>$self-&gt;{configfile}</dt> 
<dd>The location of the configuration file to be parsed by &quot;gd_preconfig()&quot;.</dd> 
<dt>$self-&gt;{foreground}</dt> 
<dd>Run in the foreground (don't daemonize).</dd> 
<dt>$self-&gt;{debug}</dt> 
<dd>Use it yourself.</dd>
</dl> <p>The supplied &quot;gd_getopt()&quot; method uses Getopt::Long.</p> <dl> 
<dt><b>gd_parse_argv()</b></dt> 
<dd>Parse any additional command line arguments beyond what &quot;gd_getopt()&quot; handled. <p>$ARGV[0] needs to be left alone if it is one of the following standard items:</p> </dd>
</dl> <dl> 
<dt>start</dt> 
<dd>Start up a new daemon.</dd> 
<dt>stop</dt> 
<dd>Stop the running daemon.</dd> 
<dt>restart</dt> 
<dd>Stop the running daemon, start a new one.</dd> 
<dt>reload</dt> 
<dd>Send a signal to the running daemon, asking it to reconfigure itself.</dd> 
<dt>check</dt> 
<dd>Just check the configuration file.</dd> 
<dt>help</dt> 
<dd>Print the help screen (probably <b>usage()</b>).</dd> 
<dt>version</dt> 
<dd>Display the daemon's version.</dd>
</dl> <p>There is no default &quot;gd_parse_argv()&quot;.</p> <dl> 
<dt>gd_check($pidfile, $pid)</dt> 
<dd>Normal behavior: return. Define additional checks to run when the &quot;check&quot; command is given. A $pid will only be supplied if there is a daemon running.</dd> 
<dt><b>gd_version()</b></dt> 
<dd>Normal behavior: display a version message and exit.</dd> 
<dt><b>gd_help()</b></dt> 
<dd>Normal behavior: call &quot;gd_usage()&quot;.</dd> 
<dt><b>gd_commands_more()</b></dt> 
<dd>Used by &quot;gd_usage()&quot;: provide information on additional commands beyond &quot;start&quot;, &quot;stop&quot;, &quot;reload&quot;, etc. Return is an array of key value pairs.  <pre> sub gd_commands_more 
 {
        return (
                savestate =&gt; 'Tell xyz server to save its state',
                reset     =&gt; 'Tell xyz servr to reset',
        );
 }
    </pre> </dd> 
<dt>gd_flags_more</dt> 
<dd>Like &quot;gd_commands_more()&quot; but defines additional command line flags. There should also be a &quot;gd_more_opt()&quot; or an &quot;options&quot; argument to &quot;new()&quot;.</dd> 
<dt>gd_positional_more</dt> 
<dd>Like &quot;gd_commands_more()&quot; but defines positional arguments.</dd> 
<dt><b>gd_usage()</b></dt> 
<dd>Display a usage message. The return value from &quot;gd_usage()&quot; is the exit code for the program.</dd> 
<dt><b>gd_more_opt()</b></dt> 
<dd>() Additional arguments for Getopt::Long::GetOptions which is used to parse @ARGV. Alternatively: pass &quot;options&quot; to &quot;new()&quot;.</dd> 
<dt><b>gd_pidfile()</b></dt> 
<dd>Figure out the PID file should be.</dd> 
<dt><b>gd_error()</b></dt> 
<dd>Print out an error (call die?)</dd> 
<dt><b>gd_other_cmd()</b></dt> 
<dd>Called $ARGV[0] isn't one of the commands that Daemon::Generic knows by default. Default behavior: call &quot;gd_usage()&quot; and <a href="/docs/linux/man/1-exit/">exit</a>(1).</dd> 
<dt><b>gd_daemonize()</b></dt> 
<dd>Normal behavior: &quot;fork()&quot;, &quot;fork()&quot;, detach from tty.</dd> 
<dt><b>gd_redirect_output()</b></dt> 
<dd>This is a mis-named method. Sorry. This directs &quot;STDOUT&quot;/&quot;STDERR&quot;/&quot;STDIN&quot; to &quot;/dev/null&quot; as part of daemonizing. Used by &quot;gd_daemonize()&quot;.</dd> 
<dt><b>gd_reopen_output()</b></dt> 
<dd>After daemonizing, output file descriptors are be re-established. Normal behavior: redirect &quot;STDOUT&quot; and &quot;STDERR&quot; to &quot;logger -t $progname[$$]&quot;. Used by &quot;gd_daemonize()&quot;.</dd> 
<dt><b>gd_logname()</b></dt> 
<dd>Normal behavior: $progname[$$]. Used by &quot;gd_redirect_output()&quot;.</dd> 
<dt><b>gd_reconfig_event()</b></dt> 
<dd>Normal behavior: call &quot;gd_postconfig(gd_preconfig))&quot;. Only referenced by &quot;gd_setup_signals()&quot;.</dd> 
<dt><b>gd_quit_event()</b></dt> 
<dd>Normal behavior: exit. Only referenced by &quot;gd_setup_signals()&quot;.</dd> 
<dt><b>gd_kill_groups()</b></dt> 
<dd>Return true if gd_kill should kill process groups ($pid) instead of just the one daemon ($pid). Default is false.</dd> 
<dt>gd_kill($pid)</dt> 
<dd>Used by the &quot;stop&quot; and &quot;restart&quot; commands to get rid of the old daemon. Normal behavior: send a SIGINT. Check to see if process $pid has died. If it has not, keep checking and if it's still alive. After $Daemon::Generic::force_quit_delay seconds, send a SIGTERM. Keep checking. After another $Daemon::Generic::force_quit_delay seconds, send a SIGKILL (-9). Keep checking. After &quot;$Daemon::Generic::force_quit_delay * 4&quot; seconds or 60 seconds (whichever is smaller), give up and <b><a href="/docs/linux/man/1-exit/">exit</a></b>(1).</dd> 
<dt>gd_install</dt> 
<dd>Installs the daemon so that it runs automatically at next reboot. Currently done with a symlink to $0 and &quot;/usr/sbin/update-rc.d&quot;. Please send patches for other methods!</dd> 
<dt>gd_can_install</dt> 
<dd>Returns a function to do an &quot;gd_install&quot; if installation is possible. Returns 0 otherwise.</dd> 
<dt>gd_install_pre($method)</dt> 
<dd>Normal behavior: return. Called just before doing an installation. The method indicates the installation method (currently always &quot;update-rc.d&quot;.)</dd> 
<dt>gd_install_post($method)</dt> 
<dd>Normal behavior: return. Called just after doing an installation.</dd> 
<dt>gd_uninstall</dt> 
<dd>Will remove the daemon from the automatic startup regime.</dd> 
<dt>gd_can_uninstall</dt> 
<dd>Returns a function to do the work for &quot;gd_uninstall&quot; if it's possible. 0 otherwise.</dd> 
<dt>gd_uninstall_pre($method)</dt> 
<dd>Normal behavior: return. Called just before doing an un-installation. The method indicates the installation method (currently always &quot;update-rc.d&quot;.)</dd> 
<dt>gd_install_post($method)</dt> 
<dd>Normal behavior: return. Called just after doing an un-installation.</dd>
</dl> <h2>MEMBER DATA</h2>
<p>Since you need to subclass Daemon::Generic, you need to know what the internal data structures for Daemon::Generic are. With two exceptions, all of the member data items begin with the prefix &quot;gd_&quot;.</p>
<dl> 
<dt>configfile</dt> 
<dd>The location of the configuration file. (Not used by Daemon::Generic).</dd> 
<dt>debug</dt> 
<dd>Display debugging? (Not used by Daemon::Generic)</dd> 
<dt>gd_args</dt> 
<dd>The original %args passed to &quot;new&quot;.</dd> 
<dt>gd_progname</dt> 
<dd>The process name. (defaults to $0)</dd> 
<dt>gd_pidfile</dt> 
<dd>The location of the process ID file.</dd> 
<dt>gd_logpriority</dt> 
<dd>Used for &quot;logger -p&quot;.</dd> 
<dt>gd_foreground</dt> 
<dd>Are we running in the foreground?</dd>
</dl> <h2>EXAMPLE PROGRAM</h2>
<pre> my $sleeptime = 1;
 newdaemon(
        progname        =&gt; 'ticktockd',
        pidfile         =&gt; '/var/run/ticktockd.pid',
        configfile      =&gt; '/etc/ticktockd.conf',
 );
 sub gd_preconfig
 {
        my ($self) = @_;
        open(CONFIG, &quot;&lt;$self-&gt;{configfile}&quot;) or die;
        while(&lt;CONFIG&gt;) {
                $sleeptime = $1 if /^sleeptime\s+(\d+)/;
        }
        close(CONFIG);
        return ();
 }
 sub gd_run
 {
        while(1) {
                sleep($sleeptime);
                print scalar(localtime(time)).&quot;\n&quot;;
        }
 }
</pre> <h2>SEE ALSO</h2>
<p>With a <b>while</b>(1) and delayed signal delivery: Daemon::Generic::While1.</p>
<p>With Event: Daemon::Generic::Event.</p>
<p>With AnyEvent: Daemon::Generic::AnyEvent.</p>
<p>Modules that use Daemon::Generic: SyslogScan::Daemon; IO::Event (rinetd.pl)</p>
<p>Other modules that do similar things: Net::Daemon, Net::Server, Net::Server::Daemonize, NetServer::Generic, Proc::Application::Daemon, Proc::Daemon, Proc::Forking.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2006-2010 David Muir Sharnoff &lt;cpan@dave.sharnoff.org&gt;. Copyright (C) 2011 Google, Inc. This module may be used and distributed on the same terms as Perl itself.</p> <h2>PACKAGERS</h2>
<p>Daemon::Generic is packaged for Fedora by Emmanuel Seyman &lt;emmanuel.seyman@club-internet.fr&gt;.</p>
