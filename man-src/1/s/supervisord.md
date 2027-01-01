---
title: "supervisord(1)"
name: "supervisord"
section: "1"
letter: "s"
url: "/docs/linux/man/1-supervisord/"
description: "supervisord – supervisord Documentation"
---

<p>supervisord – supervisord Documentation</p>
<p>Supervisor is a client/server system that allows its users to monitor and control a number of processes on UNIX-like operating systems.</p>
<p>It shares some of the same goals of programs like launchd, daemontools, and runit. Unlike some of these programs, it is not meant to be run as a substitute for <b>init</b> as &quot;process id 1&quot;. Instead it is meant to be used to control processes related to a project or a customer, and is meant to start like any other program at boot time.</p> <h2>DOCUMENTATION</h2> <h3><b>supervisord</b></h3>
<p>The server piece of supervisor is named <b>supervisord</b>. It is responsible for starting child programs at its own invocation, responding to commands from clients, restarting crashed or exited subprocesseses, logging its subprocess <b>stdout</b> and <b>stderr</b> output, and generating and handling &quot;events&quot; corresponding to points in subprocess lifetimes.</p>
<p>The server process uses a configuration file. This is typically located in <b>/etc/supervisord.conf</b>. This configuration file is a &quot;Windows-INI&quot; style config file. It is important to keep this file secure via proper filesystem permissions because it may contain unencrypted usernames and passwords. <br/> <br/> <br/> <br/>
</p> <h3>Running Supervisor</h3>
<p>This section makes reference to a <b>BINDIR</b> when explaining how to run the <b>supervisord</b> and <b>supervisorctl</b> commands. This is the &quot;bindir&quot; directory that your Python installation has been configured with. For example, for an installation of Python installed via <b>./configure</b> <b>--prefix=/usr/local/py; make; make install</b>, <b>BINDIR</b> would be <b>/usr/local/py/bin</b>. Python interpreters on different platforms use a different <b>BINDIR</b>. Look at the output of <b>setup.py install</b> if you can't figure out where yours is.</p> <h3>Adding a Program</h3>
<p>Before <b>supervisord</b> will do anything useful for you, you'll need to add at least one <b>program</b> section to its configuration. The <b>program</b> section will define a program that is run and managed when you invoke the <b>supervisord</b> command. To add a program, you'll need to edit the <b>supervisord.conf</b> file.</p>
<p>One of the simplest possible programs to run is the UNIX <b>cat</b> program. A <b>program</b> section that will run <b>cat</b> when the <b>supervisord</b> process starts up is shown below.</p> 
<pre>[program:foo]
command=/bin/cat
</pre>
<p>This stanza may be cut and pasted into the <b>supervisord.conf</b> file. This is the simplest possible program configuration, because it only names a command. Program configuration sections have many other configuration options which aren't shown here. See programx_section for more information.</p> <h3>Running <b>supervisord</b></h3>
<p>To start <b>supervisord</b>, run <b>$BINDIR/supervisord</b>. The resulting process will daemonize itself and detach from the terminal. It keeps an operations log at <b>$CWD/supervisor.log</b> by default.</p>
<p>You may start the <b>supervisord</b> executable in the foreground by passing the <b>-n</b> flag on its command line. This is useful to debug startup problems.</p>
<p><b>WARNING:</b></p> <p>When <b>supervisord</b> starts up, it will search for its configuration file in default locations <i>including the current working</i> <i>directory</i>. If you are security-conscious you will probably want to specify a &quot;-c&quot; argument after the <b>supervisord</b> command specifying an absolute path to a configuration file to ensure that someone doesn't trick you into running supervisor from within a directory that contains a rogue <b>supervisord.conf</b> file. A warning is emitted when supervisor is started as root without this <b>-c</b> argument.</p><p>To change the set of programs controlled by <b>supervisord</b>, edit the <b>supervisord.conf</b> file and <b>kill -HUP</b> or otherwise restart the <b>supervisord</b> process. This file has several example program definitions.</p>
<p>The <b>supervisord</b> command accepts a number of command-line options. Each of these command line options overrides any equivalent value in the configuration file.</p> <h3><b>supervisord</b> Command-Line Options</h3> <dl> 
<dt><b>-c</b><i> FILE<b>,</b><b></b></i><b><b> --configuration</b><b>=</b></b><i><b>FILE</b></i></dt> 
<dd>The path to a <b>supervisord</b> configuration file.</dd> 
<dt><b>-n<b>,</b><b> --nodaemon</b></b></dt> 
<dd>Run <b>supervisord</b> in the foreground.</dd> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Show <b>supervisord</b> command help.</dd> 
<dt><b>-u</b><i> USER<b>,</b><b></b></i><b><b> --user</b><b>=</b></b><i><b>USER</b></i></dt> 
<dd>UNIX username or numeric user id. If <b>supervisord</b> is started as the root user, setuid to this user as soon as possible during startup.</dd> 
<dt><b>-m</b><i> OCTAL<b>,</b><b></b></i><b><b> --umask</b><b>=</b></b><i><b>OCTAL</b></i></dt> 
<dd>Octal number (e.g. 022) representing the umask that should be used by <b>supervisord</b> after it starts.</dd> 
<dt><b>-d</b><i> PATH<b>,</b><b></b></i><b><b> --directory</b><b>=</b></b><i><b>PATH</b></i></dt> 
<dd>When supervisord is run as a daemon, cd to this directory before daemonizing.</dd> 
<dt><b>-l</b><i> FILE<b>,</b><b></b></i><b><b> --logfile</b><b>=</b></b><i><b>FILE</b></i></dt> 
<dd>Filename path to use as the supervisord activity log.</dd> 
<dt><b>-y</b><i> BYTES<b>,</b><b></b></i><b><b> --logfile_maxbytes</b><b>=</b></b><i><b>BYTES</b></i></dt> 
<dd>Max size of the supervisord activity log file before a rotation occurs. The value is suffix-multiplied, e.g &quot;1&quot; is one byte, &quot;1MB&quot; is 1 megabyte, &quot;1GB&quot; is 1 gigabyte.</dd> 
<dt><b>-y</b><i> NUM<b>,</b><b></b></i><b><b> --logfile_backups</b><b>=</b></b><i><b>NUM</b></i></dt> 
<dd>Number of backup copies of the supervisord activity log to keep around. Each logfile will be of size <b>logfile_maxbytes</b>.</dd> 
<dt><b>-e</b><i> LEVEL<b>,</b><b></b></i><b><b> --loglevel</b><b>=</b></b><i><b>LEVEL</b></i></dt> 
<dd>The logging level at which supervisor should write to the activity log. Valid levels are <b>trace</b>, <b>debug</b>, <b>info</b>, <b>warn</b>, <b>error</b>, and <b>critical</b>.</dd> 
<dt><b>-j</b><i> FILE<b>,</b><b></b></i><b><b> --pidfile</b><b>=</b></b><i><b>FILE</b></i></dt> 
<dd>The filename to which supervisord should write its pid file.</dd> 
<dt><b>-i</b><i> STRING<b>,</b><b></b></i><b><b> --identifier</b><b>=</b></b><i><b>STRING</b></i></dt> 
<dd>Arbitrary string identifier exposed by various client UIs for this instance of supervisor.</dd> 
<dt><b>-q</b><i> PATH<b>,</b><b></b></i><b><b> --childlogdir</b><b>=</b></b><i><b>PATH</b></i></dt> 
<dd>A path to a directory (it must already exist) where supervisor will write its <b>AUTO</b> -mode child process logs.</dd> 
<dt><b>-k<b>,</b><b> --nocleanup</b></b></dt> 
<dd>Prevent <b>supervisord</b> from performing cleanup (removal of old <b>AUTO</b> process log files) at startup.</dd> 
<dt><b>-a</b><i> NUM<b>,</b><b></b></i><b><b> --minfds</b><b>=</b></b><i><b>NUM</b></i></dt> 
<dd>The minimum number of file descriptors that must be available to the supervisord process before it will start successfully.</dd> 
<dt><b>-t<b>,</b><b> --strip_ansi</b></b></dt> 
<dd>Strip ANSI escape sequences from all child log process.</dd> 
<dt><b>-v<b>,</b><b> --version</b></b></dt> 
<dd>Print the supervisord version number out to stdout and exit.</dd> 
<dt><b>--profile_options<b>=</b></b><i><b>LIST</b></i></dt> 
<dd>Comma-separated options list for profiling. Causes <b>supervisord</b> to run under a profiler, and output results based on the options, which is a comma-separated list of the following: <b>cumulative</b>, <b>calls</b>, <b>callers</b>. E.g. <b>cumulative,callers</b>.</dd> 
<dt><b>--minprocs<b>=</b></b><i><b>NUM</b></i></dt> 
<dd>The minimum number of OS process slots that must be available to the supervisord process before it will start successfully.</dd>
</dl><h3>Signals</h3>
<p>The <b>supervisord</b> program may be sent signals which cause it to perform certain actions while it's running.</p>
<p>You can send any of these signals to the single <b>supervisord</b> process id. This process id can be found in the file represented by the <b>pidfile</b> parameter in the <b>[supervisord]</b> section of the configuration file (by default it's <b>$CWD/supervisord.pid</b>).</p> <h3>Signal Handlers</h3>
<p><b>SIGTERM</b></p> <p><b>supervisord</b> and all its subprocesses will shut down. This may take several seconds.</p><p><b>SIGINT</b></p> <p><b>supervisord</b> and all its subprocesses will shut down. This may take several seconds.</p><p><b>SIGQUIT</b></p> <p><b>supervisord</b> and all its subprocesses will shut down. This may take several seconds.</p><p><b>SIGHUP</b></p> <p><b>supervisord</b> will stop all processes, reload the configuration from the first config file it finds, and restart all processes.</p><p><b>SIGUSR2</b></p> <p><b>supervisord</b> will close and reopen the main activity log and all child log files.</p><h3>Runtime Security</h3>
<p>The developers have done their best to assure that use of a <b>supervisord</b> process running as root cannot lead to unintended privilege escalation. But <b>caveat emptor</b>. Supervisor is not as paranoid as something like DJ Bernstein's daemontools, inasmuch as <b>supervisord</b> allows for arbitrary path specifications in its configuration file to which data may be written. Allowing arbitrary path selections can create vulnerabilities from symlink attacks. Be careful when specifying paths in your configuration. Ensure that the <b>supervisord</b> configuration file cannot be read from or written to by unprivileged users and that all files installed by the supervisor package have &quot;sane&quot; file permission protection settings. Additionally, ensure that your <b>PYTHONPATH</b> is sane and that all Python standard library files have adequate file permission protections.</p> <h3>Running <b>supervisord</b> automatically on startup</h3>
<p>If you are using a distribution-packaged version of Supervisor, it should already be integrated into the service management infrastructure of your distribution.</p>
<p>There are user-contributed scripts for various operating systems at: <i>https://github.com/Supervisor/initscripts</i></p>
<p>There are some answers at Serverfault in case you get stuck: <i>How to automatically start supervisord on Linux (Ubuntu)</i></p> <h2>Subprocesses</h2>
<p><b>supervisord</b>'s primary purpose is to create and manage processes based on data in its configuration file. It does this by creating subprocesses. Each subprocess spawned by supervisor is managed for the entirety of its lifetime by supervisord (<b>supervisord</b> is the parent process of each process it creates). When a child dies, supervisor is notified of its death via the <b>SIGCHLD</b> signal, and it performs the appropriate operation.</p> <h3>Nondaemonizing of Subprocesses</h3>
<p>Programs meant to be run under supervisor should not daemonize themselves. Instead, they should run in the foreground. They should not detach from the terminal from which they are started.</p>
<p>The easiest way to tell if a program will run in the foreground is to run the command that invokes the program from a shell prompt. If it gives you control of the terminal back, but continues running, it's daemonizing itself and that will almost certainly be the wrong way to run it under supervisor. You want to run a command that essentially requires you to press <b>Ctrl-C</b> to get control of the terminal back. If it gives you a shell prompt back after running it without needing to press <b>Ctrl-C</b>, it's not useful under supervisor. All programs have options to be run in the foreground but there's no &quot;standard way&quot; to do it; you'll need to read the documentation for each program.</p>
<p>Below are configuration file examples that are known to start common programs in &quot;foreground&quot; mode under Supervisor.</p> <h3>Examples of Program Configurations</h3>
<p>Here are some &quot;real world&quot; program configuration examples:</p> <h3>Apache 2.2.6</h3> 
<pre>[program:apache2]
command=/path/to/httpd -c &quot;ErrorLog /dev/stdout&quot; -DFOREGROUND
redirect_stderr=true
</pre>
<h3>Two Zope 2.X instances and one ZEO server</h3> 
<pre>[program:zeo]
command=/path/to/runzeo
priority=1
[program:zope1]
command=/path/to/instance/home/bin/runzope
priority=2
redirect_stderr=true
[program:zope2]
command=/path/to/another/instance/home/bin/runzope
priority=2
redirect_stderr=true
</pre>
<h3>Postgres 8.X</h3> 
<pre>[program:postgres]
command=/path/to/postmaster
; we use the &quot;fast&quot; shutdown signal SIGINT
stopsignal=INT
redirect_stderr=true
</pre>
<h3>OpenLDAP <b>slapd</b></h3> 
<pre>[program:slapd]
command=/path/to/slapd -f /path/to/slapd.conf -h ldap://0.0.0.0:8888
redirect_stderr=true
</pre>
<h3>Other Examples</h3>
<p>Other examples of shell scripts that could be used to start services under <b>supervisord</b> can be found at <i>http://thedjbway.b0llix.net/services.html</i>. These examples are actually for <b>daemontools</b> but the premise is the same for supervisor.</p>
<p>Another collection of recipes for starting various programs in the foreground is available from <i>http://smarden.org/runit/runscripts.html</i>.</p> <h3><b>pidproxy</b> Program</h3>
<p>Some processes (like <b>mysqld</b>) ignore signals sent to the actual process which is spawned by <b>supervisord</b>. Instead, a &quot;special&quot; thread/process is created by these kinds of programs which is responsible for handling signals. This is problematic because <b>supervisord</b> can only kill a process which it creates itself. If a process created by <b>supervisord</b> creates its own child processes, <b>supervisord</b> cannot kill them.</p>
<p>Fortunately, these types of programs typically write a &quot;pidfile&quot; which contains the &quot;special&quot; process' PID, and is meant to be read and used in order to kill the process. As a workaround for this case, a special <b>pidproxy</b> program can handle startup of these kinds of processes. The <b>pidproxy</b> program is a small shim that starts a process, and upon the receipt of a signal, sends the signal to the pid provided in a pidfile. A sample configuration program entry for a pidproxy-enabled program is provided below.</p> 
<pre>[program:mysql]
command=/path/to/pidproxy /path/to/pidfile /path/to/mysqld_safe
</pre>
<p>The <b>pidproxy</b> program is put into your configuration's <b>$BINDIR</b> when supervisor is installed (it is a &quot;console script&quot;).</p> <h3>Subprocess Environment</h3>
<p>Subprocesses will inherit the environment of the shell used to start the <b>supervisord</b> program. Several environment variables will be set by <b>supervisord</b> itself in the child's environment also, including <b>SUPERVISOR_ENABLED</b> (a flag indicating the process is under supervisor control), <b>SUPERVISOR_PROCESS_NAME</b> (the config-file-specified process name for this process) and <b>SUPERVISOR_GROUP_NAME</b> (the config-file-specified process group name for the child process).</p>
<p>These environment variables may be overridden within the <b>[supervisord]</b> section config option named <b>environment</b> (applies to all subprocesses) or within the per- <b>[program:x]</b> section <b>environment</b> config option (applies only to the subprocess specified within the <b>[program:x]</b> section). These &quot;environment&quot; settings are additive. In other words, each subprocess' environment will consist of:</p> <p>The environment variables set within the shell used to start supervisord...</p><p>... added-to/overridden-by ...</p> <dl> 
<dt><b>... the environment variables set within the environment global</b></dt> 

</dl> <p>config option ...</p><p>... added-to/overridden-by ...</p> <dl> 
<dt><b>... supervisor-specific environment variables</b></dt> 
<dd>(<b>SUPERVISOR_ENABLED</b>, <b>SUPERVISOR_PROCESS_NAME</b>, <b>SUPERVISOR_GROUP_NAME</b>) ..</dd>
</dl>
<p>... added-to/overridden-by ...</p> <dl> 
<dt><b>... the environment variables set within the per-process</b></dt> 
<dd>&quot;environment&quot; config option.</dd>
</dl>
<p>No shell is executed by <b>supervisord</b> when it runs a subprocess, so environment variables such as <b>USER</b>, <b>PATH</b>, <b>HOME</b>, <b>SHELL</b>, <b>LOGNAME</b>, etc. are not changed from their defaults or otherwise reassigned. This is particularly important to note when you are running a program from a <b>supervisord</b> run as root with a <b>user=</b> stanza in the configuration. Unlike <b>cron</b>, <b>supervisord</b> does not attempt to divine and override &quot;fundamental&quot; environment variables like <b>USER</b>, <b>PATH</b>, <b>HOME</b>, and <b>LOGNAME</b> when it performs a setuid to the user defined within the <b>user=</b> program config option. If you need to set environment variables for a particular program that might otherwise be set by a shell invocation for a particular user, you must do it explicitly within the <b>environment=</b> program config option. An example of setting these environment variables is as below.</p> 
<pre>[program:apache2]
command=/home/chrism/bin/httpd -c &quot;ErrorLog /dev/stdout&quot; -DFOREGROUND
user=chrism
environment=HOME=&quot;/home/chrism&quot;,USER=&quot;chrism&quot;
</pre>
<h3>Process States</h3>
<p>A process controlled by supervisord will be in one of the below states at any given time. You may see these state names in various user interface elements in clients.</p>
<p><b>STOPPED</b> (0)</p> <p>The process has been stopped due to a stop request or has never been started.</p><p><b>STARTING</b> (10)</p> <p>The process is starting due to a start request.</p><p><b>RUNNING</b> (20)</p> <p>The process is running.</p><p><b>BACKOFF</b> (30)</p> <p>The process entered the <b>STARTING</b> state but subsequently exited too quickly to move to the <b>RUNNING</b> state.</p><p><b>STOPPING</b> (40)</p> <p>The process is stopping due to a stop request.</p><p><b>EXITED</b> (100)</p> <p>The process exited from the <b>RUNNING</b> state (expectedly or unexpectedly).</p><p><b>FATAL</b> (200)</p> <p>The process could not be started successfully.</p><p><b>UNKNOWN</b> (1000)</p> <p>The process is in an unknown state (<b>supervisord</b> programming error).</p><p>Each process run under supervisor progresses through these states as per the following directed graph.</p> <p>[image: Subprocess State Transition Graph] [image] Subprocess State Transition Graph.UNINDENT</p><p>A process is in the <b>STOPPED</b> state if it has been stopped adminstratively or if it has never been started.</p>
<p>When an autorestarting process is in the <b>BACKOFF</b> state, it will be automatically restarted by <b>supervisord</b>. It will switch between <b>STARTING</b> and <b>BACKOFF</b> states until it becomes evident that it cannot be started because the number of <b>startretries</b> has exceeded the maximum, at which point it will transition to the <b>FATAL</b> state. Each start retry will take progressively more time.</p>
<p>When a process is in the <b>EXITED</b> state, it will automatically restart:</p> <ul> <li>never if its <b>autorestart</b> parameter is set to <b>false</b>.</li> <li>unconditionally if its <b>autorestart</b> parameter is set to <b>true</b>.</li> <li>conditionally if its <b>autorestart</b> parameter is set to <b>unexpected</b>. If it exited with an exit code that doesn't match one of the exit codes defined in the <b>exitcodes</b> configuration parameter for the process, it will be restarted.</li>
</ul>
<p>A process automatically transitions from <b>EXITED</b> to <b>RUNNING</b> as a result of being configured to autorestart conditionally or unconditionally. The number of transitions between <b>RUNNING</b> and <b>EXITED</b> is not limited in any way: it is possible to create a configuration that endlessly restarts an exited process. This is a feature, not a bug.</p>
<p>An autorestarted process will never be automatically restarted if it ends up in the <b>FATAL</b> state (it must be manually restarted from this state).</p>
<p>A process transitions into the <b>STOPPING</b> state via an administrative stop request, and will then end up in the <b>STOPPED</b> state.</p>
<p>A process that cannot be stopped successfully will stay in the <b>STOPPING</b> state forever. This situation should never be reached during normal operations as it implies that the process did not respond to a final <b>SIGKILL</b> signal sent to it by supervisor, which is &quot;impossible&quot; under UNIX.</p>
<p>State transitions which always require user action to invoke are these:</p>
<p><b>FATAL</b> -&gt; <b>STARTING</b></p>
<p><b>RUNNING</b> -&gt; <b>STOPPING</b></p>
<p>State transitions which typically, but not always, require user action to invoke are these, with exceptions noted:</p>
<p><b>STOPPED</b> -&gt; <b>STARTING</b> (except at supervisord startup if process is configured to autostart)</p>
<p><b>EXITED</b> -&gt; <b>STARTING</b> (except if process is configured to autorestart)</p>
<p>All other state transitions are managed by supervisord automatically.</p> <h3>Glossary</h3> <dl> 
<dt><b>daemontools</b></dt> 
<dd>A <i>process control system by D.J. Bernstein</i>.</dd> 
<dt><b>launchd</b></dt> 
<dd>A <i>process control system used by Apple</i> as process 1 under Mac OS X.</dd> 
<dt><b>runit</b></dt> 
<dd>A <i>process control system</i>.</dd> 
<dt><b>Superlance</b></dt> 
<dd>A package which provides various event listener implementations that plug into Supervisor which can help monitor process memory usage and crash status: <i>http://pypi.python.org/pypi/superlance</i>.</dd> 
<dt><b>umask</b></dt> 
<dd>Abbreviation of <i>user mask</i>: sets the file mode creation mask of the current process. See <i>http://en.wikipedia.org/wiki/Umask</i>.</dd>
</dl> <h2>AUTHOR</h2>
<p>This man page was created by Orestis Ioannou &lt;orestis@oioannou.com&gt; using the official documentation.</p> <h2>COPYRIGHT</h2>
<p>2004-2015, Agendaless Consulting and Contributors</p>
