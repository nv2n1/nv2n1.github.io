---
title: "supervisor(1)"
name: "supervisor"
section: "1"
letter: "s"
url: "/docs/linux/man/1-supervisor/"
description: "supervisor – Supervisor Documentation"
---

<p>supervisor – Supervisor Documentation</p>
<p>Supervisor is a client/server system that allows its users to monitor and control a number of processes on UNIX-like operating systems.</p>
<p>It shares some of the same goals of programs like launchd, daemontools, and runit. Unlike some of these programs, it is not meant to be run as a substitute for <b>init</b> as &quot;process id 1&quot;. Instead it is meant to be used to control processes related to a project or a customer, and is meant to start like any other program at boot time.</p> <h2>NARRATIVE DOCUMENTATION</h2> <h3>Introduction</h3> <h3>Overview</h3>
<p>Supervisor is a client/server system that allows its users to control a number of processes on UNIX-like operating systems. It was inspired by the following:</p>
<p>Convenience</p> <p>It is often inconvenient to need to write <b>rc.d</b> scripts for every single process instance. <b>rc.d</b> scripts are a great lowest-common-denominator form of process initialization/autostart/management, but they can be painful to write and maintain. Additionally, <b>rc.d</b> scripts cannot automatically restart a crashed process and many programs do not restart themselves properly on a crash. Supervisord starts processes as its subprocesses, and can be configured to automatically restart them on a crash. It can also automatically be configured to start processes on its own invocation.</p><p>Accuracy</p> <p>It's often difficult to get accurate up/down status on processes on UNIX. Pidfiles often lie. Supervisord starts processes as subprocesses, so it always knows the true up/down status of its children and can be queried conveniently for this data.</p><p>Delegation</p> <p>Users who need to control process state often need only to do that. They don't want or need full-blown shell access to the machine on which the processes are running. Processes which listen on &quot;low&quot; TCP ports often need to be started and restarted as the root user (a UNIX misfeature). It's usually the case that it's perfectly fine to allow &quot;normal&quot; people to stop or restart such a process, but providing them with shell access is often impractical, and providing them with root access or sudo access is often impossible. It's also (rightly) difficult to explain to them why this problem exists. If supervisord is started as root, it is possible to allow &quot;normal&quot; users to control such processes without needing to explain the intricacies of the problem to them. Supervisorctl allows a very limited form of access to the machine, essentially allowing users to see process status and control supervisord-controlled subprocesses by emitting &quot;stop&quot;, &quot;start&quot;, and &quot;restart&quot; commands from a simple shell or web UI.</p><p>Process Groups</p> <p>Processes often need to be started and stopped in groups, sometimes even in a &quot;priority order&quot;. It's often difficult to explain to people how to do this. Supervisor allows you to assign priorities to processes, and allows user to emit commands via the supervisorctl client like &quot;start all&quot;, and &quot;restart all&quot;, which starts them in the preassigned priority order. Additionally, processes can be grouped into &quot;process groups&quot; and a set of logically related processes can be stopped and started as a unit.</p><h3>Features</h3>
<p>Simple</p> <p>Supervisor is configured through a simple INI-style config file that’s easy to learn. It provides many per-process options that make your life easier like restarting failed processes and automatic log rotation.</p><p>Centralized</p> <p>Supervisor provides you with one place to start, stop, and monitor your processes. Processes can be controlled individually or in groups. You can configure Supervisor to provide a local or remote command line and web interface.</p><p>Efficient</p> <p>Supervisor starts its subprocesses via fork/exec and subprocesses don’t daemonize. The operating system signals Supervisor immediately when a process terminates, unlike some solutions that rely on troublesome PID files and periodic polling to restart failed processes.</p><p>Extensible</p> <p>Supervisor has a simple event notification protocol that programs written in any language can use to monitor it, and an XML-RPC interface for control. It is also built with extension points that can be leveraged by Python developers.</p><p>Compatible</p> <p>Supervisor works on just about everything except for Windows. It is tested and supported on Linux, Mac OS X, Solaris, and FreeBSD. It is written entirely in Python, so installation does not require a C compiler.</p><p>Proven</p> <p>While Supervisor is very actively developed today, it is not new software. Supervisor has been around for years and is already in use on many servers.</p><h3>Supervisor Components</h3>
<p><b>supervisord</b></p> <p>The server piece of supervisor is named <b>supervisord</b>. It is responsible for starting child programs at its own invocation, responding to commands from clients, restarting crashed or exited subprocesseses, logging its subprocess <b>stdout</b> and <b>stderr</b> output, and generating and handling &quot;events&quot; corresponding to points in subprocess lifetimes.</p><p>The server process uses a configuration file. This is typically located in <b>/etc/supervisord.conf</b>. This configuration file is a &quot;Windows-INI&quot; style config file. It is important to keep this file secure via proper filesystem permissions because it may contain unencrypted usernames and passwords.</p>
<p><b>supervisorctl</b></p> <p>The command-line client piece of the supervisor is named <b>supervisorctl</b>. It provides a shell-like interface to the features provided by <b>supervisord</b>. From <b>supervisorctl</b>, a user can connect to different <b>supervisord</b> processes, get status on the subprocesses controlled by, stop and start subprocesses of, and get lists of running processes of a <b>supervisord</b>.</p><p>The command-line client talks to the server across a UNIX domain socket or an internet (TCP) socket. The server can assert that the user of a client should present authentication credentials before it allows him to perform commands. The client process typically uses the same configuration file as the server but any configuration file with a <b>[supervisorctl]</b> section in it will work.</p>
<p>Web Server</p> <p>A (sparse) web user interface with functionality comparable to <b>supervisorctl</b> may be accessed via a browser if you start <b>supervisord</b> against an internet socket. Visit the server URL (e.g. <b>http://localhost:9001/</b>) to view and control process status through the web interface after activating the configuration file's <b>[inet_http_server]</b> section.</p><p>XML-RPC Interface</p> <p>The same HTTP server which serves the web UI serves up an XML-RPC interface that can be used to interrogate and control supervisor and the programs it runs. See xml_rpc.</p><h3>Platform Requirements</h3>
<p>Supervisor has been tested and is known to run on Linux (Ubuntu 9.10), Mac OS X (10.4/10.5/10.6), and Solaris (10 for Intel) and FreeBSD 6.1. It will likely work fine on most UNIX systems.</p>
<p>Supervisor will <i>not</i> run at all under any version of Windows.</p>
<p>Supervisor is known to work with Python 2.4 or later but will not work under any version of Python 3.</p> <h3>Running Supervisor</h3>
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
</dl><h3><b>supervisorctl</b> Command-Line Options</h3> <dl> 
<dt><b>-c<b>,</b><b> --configuration</b></b></dt> 
<dd>Configuration file path (default /etc/supervisord.conf)</dd> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage message and exit</dd> 
<dt><b>-i<b>,</b><b> --interactive</b></b></dt> 
<dd>Start an interactive shell after executing commands</dd> 
<dt><b>-s<b>,</b><b></b></b><i><b>--serverurl</b></i><b><b> URL</b></b></dt> 
<dd>URL on which supervisord server is listening (default &quot;<i>http://localhost:9001</i>&quot;).</dd> 
<dt><b>-u<i>,</i><b> --username</b></b></dt> 
<dd>Username to use for authentication with server</dd> 
<dt><b>-p<b>,</b><b> --password</b></b></dt> 
<dd>Password to use for authentication with server</dd> 
<dt><b>-r<b>,</b><b> --history-file</b></b></dt> 
<dd>Keep a readline history (if readline is available)</dd>
</dl><p><i>action [arguments]</i></p>
<p>Actions are commands like &quot;tail&quot; or &quot;stop&quot;. If -i is specified or no action is specified on the command line, a &quot;shell&quot; interpreting actions typed interactively is started. Use the action &quot;help&quot; to find out about available actions.</p> <h3>Running <b>supervisorctl</b></h3>
<p>To start <b>supervisorctl</b>, run <b>$BINDIR/supervisorctl</b>. A shell will be presented that will allow you to control the processes that are currently managed by <b>supervisord</b>. Type &quot;help&quot; at the prompt to get information about the supported commands.</p>
<p>The <b>supervisorctl</b> executable may be invoked with &quot;one time&quot; commands when invoked with arguments from a command line. An example: <b>supervisorctl stop all</b>. If arguments are present on the command-line, it will prevent the interactive shell from being invoked. Instead, the command will be executed and <b>supervisorctl</b> will exit.</p>
<p>If <b>supervisorctl</b> is invoked in interactive mode against a <b>supervisord</b> that requires authentication, you will be asked for authentication credentials.</p> <h3>Signals</h3>
<p>The <b>supervisord</b> program may be sent signals which cause it to perform certain actions while it's running.</p>
<p>You can send any of these signals to the single <b>supervisord</b> process id. This process id can be found in the file represented by the <b>pidfile</b> parameter in the <b>[supervisord]</b> section of the configuration file (by default it's <b>$CWD/supervisord.pid</b>).</p> <h3>Signal Handlers</h3>
<p><b>SIGTERM</b></p> <p><b>supervisord</b> and all its subprocesses will shut down. This may take several seconds.</p><p><b>SIGINT</b></p> <p><b>supervisord</b> and all its subprocesses will shut down. This may take several seconds.</p><p><b>SIGQUIT</b></p> <p><b>supervisord</b> and all its subprocesses will shut down. This may take several seconds.</p><p><b>SIGHUP</b></p> <p><b>supervisord</b> will stop all processes, reload the configuration from the first config file it finds, and restart all processes.</p><p><b>SIGUSR2</b></p> <p><b>supervisord</b> will close and reopen the main activity log and all child log files.</p><h3>Runtime Security</h3>
<p>The developers have done their best to assure that use of a <b>supervisord</b> process running as root cannot lead to unintended privilege escalation. But <b>caveat emptor</b>. Supervisor is not as paranoid as something like DJ Bernstein's daemontools, inasmuch as <b>supervisord</b> allows for arbitrary path specifications in its configuration file to which data may be written. Allowing arbitrary path selections can create vulnerabilities from symlink attacks. Be careful when specifying paths in your configuration. Ensure that the <b>supervisord</b> configuration file cannot be read from or written to by unprivileged users and that all files installed by the supervisor package have &quot;sane&quot; file permission protection settings. Additionally, ensure that your <b>PYTHONPATH</b> is sane and that all Python standard library files have adequate file permission protections.</p> <h3>Running <b>supervisord</b> automatically on startup</h3>
<p>If you are using a distribution-packaged version of Supervisor, it should already be integrated into the service management infrastructure of your distribution.</p>
<p>There are user-contributed scripts for various operating systems at: <i>https://github.com/Supervisor/initscripts</i></p>
<p>There are some answers at Serverfault in case you get stuck: <i>How to automatically start supervisord on Linux (Ubuntu)</i></p> <h3>Configuration File</h3>
<p>The Supervisor configuration file is conventionally named <b>supervisord.conf</b>. It is used by both <b>supervisord</b> and <b>supervisorctl</b>. If either application is started without the <b>-c</b> option (the option which is used to tell the application the configuration filename explicitly), the application will look for a file named <b>supervisord.conf</b> within the following locations, in the specified order. It will use the first file it finds.</p> <dl> 
<dt>1.</dt> 
<dd><b>$CWD/supervisord.conf</b></dd> 
<dt>2.</dt> 
<dd><b>$CWD/etc/supervisord.conf</b></dd> 
<dt>3.</dt> 
<dd><b>/etc/supervisord.conf</b></dd> 
<dt>4.</dt> 
<dd><b>../etc/supervisord.conf</b> (Relative to the executable)</dd> 
<dt>5.</dt> 
<dd><b>../supervisord.conf</b> (Relative to the executable)</dd>
</dl><p><b>NOTE:</b></p> <p>Some distributions have packaged Supervisor with their own customizations. These modified versions of Supervisor may load the configuration file from locations other than those described here. Notably, Ubuntu packages have been found that use <b>/etc/supervisor/supervisord.conf</b>.</p><h3>File Format</h3>
<p><b>supervisord.conf</b> is a Windows-INI-style (Python ConfigParser) file. It has sections (each denoted by a <b>[header]</b>) and key / value pairs within the sections. The sections and their allowable values are described below.</p> <h3>Environment Variables</h3>
<p>Environment variables that are present in the environment at the time that <b>supervisord</b> is started can be used in the configuration file using the Python string expression syntax <b>%(ENV_X)s</b>:</p> 
<pre>[program:example]
command=/usr/bin/example --loglevel=%(ENV_LOGLEVEL)s
</pre>
<p>In the example above, the expression <b>%(ENV_LOGLEVEL)s</b> would be expanded to the value of the environment variable <b>LOGLEVEL</b>.</p>
<p><b>NOTE:</b></p> <p>In Supervisor 3.2 and later, <b>%(ENV_X)s</b> expressions are supported in all options. In prior versions, some options support them, but most do not. See the documentation for each option below.</p><h3><b>[unix_http_server]</b> Section Settings</h3>
<p>The <b>supervisord.conf</b> file contains a section named <b>[unix_http_server]</b> under which configuration parameters for an HTTP server that listens on a UNIX domain socket should be inserted. If the configuration file has no <b>[unix_http_server]</b> section, a UNIX domain socket HTTP server will not be started. The allowable configuration values are as follows.</p> <h3><b>[unix_http_server]</b> Section Values</h3>
<p><b>file</b></p> <p>A path to a UNIX domain socket (e.g. <b>/tmp/supervisord.sock</b>) on which supervisor will listen for HTTP/XML-RPC requests. <b>supervisorctl</b> uses XML-RPC to communicate with <b>supervisord</b> over this port. This option can include the value <b>%(here)s</b>, which expands to the directory in which the <b>supervisord</b> configuration file was found.</p><p><i>Default</i>: None.</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>chmod</b></p> <p>Change the UNIX permission mode bits of the UNIX domain socket to this value at startup.</p><p><i>Default</i>: <b>0700</b></p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>chown</b></p> <p>Change the user and group of the socket file to this value. May be a UNIX username (e.g. <b>chrism</b>) or a UNIX username and group separated by a colon (e.g. <b>chrism:wheel</b>).</p><p><i>Default</i>: Use the username and group of the user who starts supervisord.</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>username</b></p> <p>The username required for authentication to this HTTP server.</p><p><i>Default</i>: No username required.</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>password</b></p> <p>The password required for authentication to this HTTP server. This can be a cleartext password, or can be specified as a SHA-1 hash if prefixed by the string <b>{SHA}</b>. For example, <b>{SHA}82ab876d1387bfafe46cc1c8a2ef074eae50cb1d</b> is the SHA-stored version of the password &quot;thepassword&quot;.</p><p>Note that hashed password must be in hex format.</p>
<p><i>Default</i>: No password required.</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<h3><b>[unix_http_server]</b> Section Example</h3> 
<pre>[unix_http_server]
file = /tmp/supervisor.sock
chmod = 0777
chown= nobody:nogroup
username = user
password = 123
</pre>
<h3><b>[inet_http_server]</b> Section Settings</h3>
<p>The <b>supervisord.conf</b> file contains a section named <b>[inet_http_server]</b> under which configuration parameters for an HTTP server that listens on a TCP (internet) socket should be inserted. If the configuration file has no <b>[inet_http_server]</b> section, an inet HTTP server will not be started. The allowable configuration values are as follows.</p> <h3><b>[inet_http_server]</b> Section Values</h3>
<p><b>port</b></p> <p>A TCP host:port value or (e.g. <b>127.0.0.1:9001</b>) on which supervisor will listen for HTTP/XML-RPC requests. <b>supervisorctl</b> will use XML-RPC to communicate with <b>supervisord</b> over this port. To listen on all interfaces in the machine, use <b>:9001</b> or <b>*:9001</b>.</p><p><i>Default</i>: No default.</p>
<p><i>Required</i>: Yes.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>username</b></p> <p>The username required for authentication to this HTTP server.</p><p><i>Default</i>: No username required.</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>password</b></p> <p>The password required for authentication to this HTTP server. This can be a cleartext password, or can be specified as a SHA-1 hash if prefixed by the string <b>{SHA}</b>. For example, <b>{SHA}82ab876d1387bfafe46cc1c8a2ef074eae50cb1d</b> is the SHA-stored version of the password &quot;thepassword&quot;.</p><p>Note that hashed password must be in hex format.</p>
<p><i>Default</i>: No password required.</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<h3><b>[inet_http_server]</b> Section Example</h3> 
<pre>[inet_http_server]
port = 127.0.0.1:9001
username = user
password = 123
</pre>
<h3><b>[supervisord]</b> Section Settings</h3>
<p>The <b>supervisord.conf</b> file contains a section named <b>[supervisord]</b> in which global settings related to the <b>supervisord</b> process should be inserted. These are as follows.</p> <h3><b>[supervisord]</b> Section Values</h3>
<p><b>logfile</b></p> <p>The path to the activity log of the supervisord process. This option can include the value <b>%(here)s</b>, which expands to the directory in which the supervisord configuration file was found.</p><p><i>Default</i>: <b>$CWD/supervisord.log</b></p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>logfile_maxbytes</b></p> <p>The maximum number of bytes that may be consumed by the activity log file before it is rotated (suffix multipliers like &quot;KB&quot;, &quot;MB&quot;, and &quot;GB&quot; can be used in the value). Set this value to 0 to indicate an unlimited log size.</p><p><i>Default</i>: 50MB</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>logfile_backups</b></p> <p>The number of backups to keep around resulting from activity log file rotation. If set to 0, no backups will be kept.</p><p><i>Default</i>: 10</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>loglevel</b></p> <p>The logging level, dictating what is written to the supervisord activity log. One of <b>critical</b>, <b>error</b>, <b>warn</b>, <b>info</b>, <b>debug</b>, <b>trace</b>, or <b>blather</b>. Note that at log level <b>debug</b>, the supervisord log file will record the stderr/stdout output of its child processes and extended info info about process state changes, which is useful for debugging a process which isn't starting properly. See also: activity_log_levels.</p><p><i>Default</i>: info</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>pidfile</b></p> <p>The location in which supervisord keeps its pid file. This option can include the value <b>%(here)s</b>, which expands to the directory in which the supervisord configuration file was found.</p><p><i>Default</i>: <b>$CWD/supervisord.pid</b></p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>umask</b></p> <p>The umask of the supervisord process.</p><p><i>Default</i>: <b>022</b></p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>nodaemon</b></p> <p>If true, supervisord will start in the foreground instead of daemonizing.</p><p><i>Default</i>: false</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>minfds</b></p> <p>The minimum number of file descriptors that must be available before supervisord will start successfully. A call to setrlimit will be made to attempt to raise the soft and hard limits of the supervisord process to satisfy <b>minfds</b>. The hard limit may only be raised if supervisord is run as root. supervisord uses file descriptors liberally, and will enter a failure mode when one cannot be obtained from the OS, so it's useful to be able to specify a minimum value to ensure it doesn't run out of them during execution. This option is particularly useful on Solaris, which has a low per-process fd limit by default.</p><p><i>Default</i>: 1024</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>minprocs</b></p> <p>The minimum number of process descriptors that must be available before supervisord will start successfully. A call to setrlimit will be made to attempt to raise the soft and hard limits of the supervisord process to satisfy <b>minprocs</b>. The hard limit may only be raised if supervisord is run as root. supervisord will enter a failure mode when the OS runs out of process descriptors, so it's useful to ensure that enough process descriptors are available upon <b>supervisord</b> startup.</p><p><i>Default</i>: 200</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>nocleanup</b></p> <p>Prevent supervisord from clearing any existing <b>AUTO</b> child log files at startup time. Useful for debugging.</p><p><i>Default</i>: false</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>childlogdir</b></p> <p>The directory used for <b>AUTO</b> child log files. This option can include the value <b>%(here)s</b>, which expands to the directory in which the <b>supervisord</b> configuration file was found.</p><p><i>Default</i>: value of Python's <b>tempfile.get_tempdir()</b></p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>user</b></p> <p>Instruct <b>supervisord</b> to switch users to this UNIX user account before doing any meaningful processing. The user can only be switched if <b>supervisord</b> is started as the root user. If <b>supervisord</b> can't switch users, it will still continue but will write a log message at the <b>critical</b> level saying that it can't drop privileges.</p><p><i>Default</i>: do not switch users</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>directory</b></p> <p>When <b>supervisord</b> daemonizes, switch to this directory. This option can include the value <b>%(here)s</b>, which expands to the directory in which the <b>supervisord</b> configuration file was found.</p><p><i>Default</i>: do not cd</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>strip_ansi</b></p> <p>Strip all ANSI escape sequences from child log files.</p><p><i>Default</i>: false</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>environment</b></p> <p>A list of key/value pairs in the form <b>KEY=&quot;val&quot;,KEY2=&quot;val2&quot;</b> that will be placed in the <b>supervisord</b> process' environment (and as a result in all of its child process' environments). This option can include the value <b>%(here)s</b>, which expands to the directory in which the supervisord configuration file was found. Values containing non-alphanumeric characters should be quoted (e.g. <b>KEY=&quot;val:123&quot;,KEY2=&quot;val,456&quot;</b>). Otherwise, quoting the values is optional but recommended. To escape percent characters, simply use two. (e.g. <b>URI=&quot;/first%%20name&quot;</b>) <b>Note</b> that subprocesses will inherit the environment variables of the shell used to start <b>supervisord</b> except for the ones overridden here and within the program's <b>environment</b> option. See subprocess_environment.</p><p><i>Default</i>: no values</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>identifier</b></p> <p>The identifier string for this supervisor process, used by the RPC interface.</p><p><i>Default</i>: supervisor</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<h3><b>[supervisord]</b> Section Example</h3> 
<pre>[supervisord]
logfile = /tmp/supervisord.log
logfile_maxbytes = 50MB
logfile_backups=10
loglevel = info
pidfile = /tmp/supervisord.pid
nodaemon = false
minfds = 1024
minprocs = 200
umask = 022
user = chrism
identifier = supervisor
directory = /tmp
nocleanup = true
childlogdir = /tmp
strip_ansi = false
environment = KEY1=&quot;value1&quot;,KEY2=&quot;value2&quot;
</pre>
<h3><b>[supervisorctl]</b> Section Settings</h3> <p>The configuration file may contain settings for the <b>supervisorctl</b> interactive shell program. These options are listed below.</p><h3><b>[supervisorctl]</b> Section Values</h3>
<p><b>serverurl</b></p> <p>The URL that should be used to access the supervisord server, e.g. <b>http://localhost:9001</b>. For UNIX domain sockets, use <b>unix:///absolute/path/to/file.sock</b>.</p><p><i>Default</i>: <b>http://localhost:9001</b></p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>username</b></p> <p>The username to pass to the supervisord server for use in authentication. This should be same as <b>username</b> from the supervisord server configuration for the port or UNIX domain socket you're attempting to access.</p><p><i>Default</i>: No username</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>password</b></p> <p>The password to pass to the supervisord server for use in authentication. This should be the cleartext version of <b>password</b> from the supervisord server configuration for the port or UNIX domain socket you're attempting to access. This value cannot be passed as a SHA hash. Unlike other passwords specified in this file, it must be provided in cleartext.</p><p><i>Default</i>: No password</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>prompt</b></p> <p>String used as supervisorctl prompt.</p><p><i>Default</i>: <b>supervisor</b></p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>history_file</b></p> <p>A path to use as the <b>readline</b> persistent history file. If you enable this feature by choosing a path, your supervisorctl commands will be kept in the file, and you can use readline (e.g. arrow-up) to invoke commands you performed in your last supervisorctl session.</p><p><i>Default</i>: No file</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0a5</p>
<h3><b>[supervisorctl]</b> Section Example</h3> 
<pre>[supervisorctl]
serverurl = unix:///tmp/supervisor.sock
username = chris
password = 123
prompt = mysupervisor
</pre>
<h3><b>[program:x]</b> Section Settings</h3>
<p>The configuration file must contain one or more <b>program</b> sections in order for supervisord to know which programs it should start and control. The header value is composite value. It is the word &quot;program&quot;, followed directly by a colon, then the program name. A header value of <b>[program:foo]</b> describes a program with the name of &quot;foo&quot;. The name is used within client applications that control the processes that are created as a result of this configuration. It is an error to create a <b>program</b> section that does not have a name. The name must not include a colon character or a bracket character. The value of the name is used as the value for the <b>%(program_name)s</b> string expression expansion within other values where specified.</p>
<p><b>NOTE:</b></p> <p>A <b>[program:x]</b> section actually represents a &quot;homogeneous process group&quot; to supervisor (as of 3.0). The members of the group are defined by the combination of the <b>numprocs</b> and <b>process_name</b> parameters in the configuration. By default, if numprocs and process_name are left unchanged from their defaults, the group represented by <b>[program:x]</b> will be named <b>x</b> and will have a single process named <b>x</b> in it. This provides a modicum of backwards compatibility with older supervisor releases, which did not treat program sections as homogeneous process group definitions.</p><p>But for instance, if you have a <b>[program:foo]</b> section with a <b>numprocs</b> of 3 and a <b>process_name</b> expression of <b>%(program_name)s_%(process_num)02d</b>, the &quot;foo&quot; group will contain three processes, named <b>foo_00</b>, <b>foo_01</b>, and <b>foo_02</b>. This makes it possible to start a number of very similar processes using a single <b>[program:x]</b> section. All logfile names, all environment strings, and the command of programs can also contain similar Python string expressions, to pass slightly different parameters to each process.</p>
<h3><b>[program:x]</b> Section Values</h3>
<p><b>command</b></p> <p>The command that will be run when this program is started. The command can be either absolute (e.g. <b>/path/to/programname</b>) or relative (e.g. <b>programname</b>). If it is relative, the supervisord's environment <b>$PATH</b> will be searched for the executable. Programs can accept arguments, e.g. <b>/path/to/program</b> <b>foo bar</b>. The command line can use double quotes to group arguments with spaces in them to pass to the program, e.g. <b>/path/to/program/name -p &quot;foo bar&quot;</b>. Note that the value of <b>command</b> may include Python string expressions, e.g. <b>/path/to/programname --port=80%(process_num)02d</b> might expand to <b>/path/to/programname --port=8000</b> at runtime. String expressions are evaluated against a dictionary containing the keys <b>group_name</b>, <b>host_node_name</b>, <b>process_num</b>, <b>program_name</b>, <b>here</b> (the directory of the supervisord config file), and all supervisord's environment variables prefixed with <b>ENV_</b>. Controlled programs should themselves not be daemons, as supervisord assumes it is responsible for daemonizing its subprocesses (see nondaemonizing_of_subprocesses).</p><p><i>Default</i>: No default.</p>
<p><i>Required</i>: Yes.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>process_name</b></p> <p>A Python string expression that is used to compose the supervisor process name for this process. You usually don't need to worry about setting this unless you change <b>numprocs</b>. The string expression is evaluated against a dictionary that includes <b>group_name</b>, <b>host_node_name</b>, <b>process_num</b>, <b>program_name</b>, and <b>here</b> (the directory of the supervisord config file).</p><p><i>Default</i>: <b>%(program_name)s</b></p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>numprocs</b></p> <p>Supervisor will start as many instances of this program as named by numprocs. Note that if numprocs &gt; 1, the <b>process_name</b> expression must include <b>%(process_num)s</b> (or any other valid Python string expression that includes <b>process_num</b>) within it.</p><p><i>Default</i>: 1</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>numprocs_start</b></p> <p>An integer offset that is used to compute the number at which <b>numprocs</b> starts.</p><p><i>Default</i>: 0</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>priority</b></p> <p>The relative priority of the program in the start and shutdown ordering. Lower priorities indicate programs that start first and shut down last at startup and when aggregate commands are used in various clients (e.g. &quot;start all&quot;/&quot;stop all&quot;). Higher priorities indicate programs that start last and shut down first.</p><p><i>Default</i>: 999</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>autostart</b></p> <p>If true, this program will start automatically when supervisord is started.</p><p><i>Default</i>: true</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>startsecs</b></p> <p>The total number of seconds which the program needs to stay running after a startup to consider the start successful (moving the process from the <b>STARTING</b> state to the <b>RUNNING</b> state). Set to <b>0</b> to indicate that the program needn't stay running for any particular amount of time.</p><p><b>NOTE:</b></p> <p>Even if a process exits with an &quot;expected&quot; exit code (see <b>exitcodes</b>), the start will still be considered a failure if the process exits quicker than <b>startsecs</b>.</p><p><i>Default</i>: 1</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>startretries</b></p> <p>The number of serial failure attempts that <b>supervisord</b> will allow when attempting to start the program before giving up and putting the process into an <b>FATAL</b> state. See process_states for explanation of the <b>FATAL</b> state.</p><p><i>Default</i>: 3</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>autorestart</b></p> <p>Specifies if <b>supervisord</b> should automatically restart a process if it exits when it is in the <b>RUNNING</b> state. May be one of <b>false</b>, <b>unexpected</b>, or <b>true</b>. If <b>false</b>, the process will not be autorestarted. If <b>unexpected</b>, the process will be restarted when the program exits with an exit code that is not one of the exit codes associated with this process' configuration (see <b>exitcodes</b>). If <b>true</b>, the process will be unconditionally restarted when it exits, without regard to its exit code.</p><p><b>NOTE:</b></p> <p><b>autorestart</b> controls whether <b>supervisord</b> will autorestart a program if it exits after it has successfully started up (the process is in the <b>RUNNING</b> state).</p><p><b>supervisord</b> has a different restart mechanism for when the process is starting up (the process is in the <b>STARTING</b> state). Retries during process startup are controlled by <b>startsecs</b> and <b>startretries</b>.</p>
<p><i>Default</i>: unexpected</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>exitcodes</b></p> <p>The list of &quot;expected&quot; exit codes for this program used with <b>autorestart</b>. If the <b>autorestart</b> parameter is set to <b>unexpected</b>, and the process exits in any other way than as a result of a supervisor stop request, <b>supervisord</b> will restart the process if it exits with an exit code that is not defined in this list.</p><p><i>Default</i>: 0,2</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>stopsignal</b></p> <p>The signal used to kill the program when a stop is requested. This can be any of TERM, HUP, INT, QUIT, KILL, USR1, or USR2.</p><p><i>Default</i>: TERM</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>stopwaitsecs</b></p> <p>The number of seconds to wait for the OS to return a SIGCHILD to <b>supervisord</b> after the program has been sent a stopsignal. If this number of seconds elapses before <b>supervisord</b> receives a SIGCHILD from the process, <b>supervisord</b> will attempt to kill it with a final SIGKILL.</p><p><i>Default</i>: 10</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>stopasgroup</b></p> <p>If true, the flag causes supervisor to send the stop signal to the whole process group and implies <b>killasgroup</b> is true. This is useful for programs, such as Flask in debug mode, that do not propagate stop signals to their children, leaving them orphaned.</p><p><i>Default</i>: false</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0b1</p>
<p><b>killasgroup</b></p> <p>If true, when resorting to send SIGKILL to the program to terminate it send it to its whole process group instead, taking care of its children as well, useful e.g with Python programs using <b>multiprocessing</b>.</p><p><i>Default</i>: false</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0a11</p>
<p><b>user</b></p> <p>Instruct <b>supervisord</b> to use this UNIX user account as the account which runs the program. The user can only be switched if <b>supervisord</b> is run as the root user. If <b>supervisord</b> can't switch to the specified user, the program will not be started.</p><p><b>NOTE:</b></p> <p>The user will be changed using <b>setuid</b> only. This does not start a login shell and does not change environment variables like <b>USER</b> or <b>HOME</b>. See subprocess_environment for details.</p><p><i>Default</i>: Do not switch users</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>redirect_stderr</b></p> <p>If true, cause the process' stderr output to be sent back to <b>supervisord</b> on its stdout file descriptor (in UNIX shell terms, this is the equivalent of executing <b>/the/program 2&gt;&amp;1</b>).</p><p><b>NOTE:</b></p> <p>Do not set <b>redirect_stderr=true</b> in an <b>[eventlistener:x]</b> section. Eventlisteners use <b>stdout</b> and <b>stdin</b> to communicate with <b>supervisord</b>. If <b>stderr</b> is redirected, output from <b>stderr</b> will interfere with the eventlistener protocol.</p><p><i>Default</i>: false</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0, replaces 2.0's <b>log_stdout</b> and <b>log_stderr</b></p>
<p><b>stdout_logfile</b></p> <p>Put process stdout output in this file (and if redirect_stderr is true, also place stderr output in this file). If <b>stdout_logfile</b> is unset or set to <b>AUTO</b>, supervisor will automatically choose a file location. If this is set to <b>NONE</b>, supervisord will create no log file. <b>AUTO</b> log files and their backups will be deleted when <b>supervisord</b> restarts. The <b>stdout_logfile</b> value can contain Python string expressions that will evaluated against a dictionary that contains the keys <b>group_name</b>, <b>host_node_name</b>, <b>process_num</b>, <b>program_name</b>, and <b>here</b> (the directory of the supervisord config file).</p><p><b>NOTE:</b></p> <p>It is not possible for two processes to share a single log file (<b>stdout_logfile</b>) when rotation (<b>stdout_logfile_maxbytes</b>) is enabled. This will result in the file being corrupted.</p><p><i>Default</i>: <b>AUTO</b></p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0, replaces 2.0's <b>logfile</b></p>
<p><b>stdout_logfile_maxbytes</b></p> <p>The maximum number of bytes that may be consumed by <b>stdout_logfile</b> before it is rotated (suffix multipliers like &quot;KB&quot;, &quot;MB&quot;, and &quot;GB&quot; can be used in the value). Set this value to 0 to indicate an unlimited log size.</p><p><i>Default</i>: 50MB</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0, replaces 2.0's <b>logfile_maxbytes</b></p>
<p><b>stdout_logfile_backups</b></p> <p>The number of <b>stdout_logfile</b> backups to keep around resulting from process stdout log file rotation. If set to 0, no backups will be kept.</p><p><i>Default</i>: 10</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0, replaces 2.0's <b>logfile_backups</b></p>
<p><b>stdout_capture_maxbytes</b></p> <p>Max number of bytes written to capture FIFO when process is in &quot;stdout capture mode&quot; (see capture_mode). Should be an integer (suffix multipliers like &quot;KB&quot;, &quot;MB&quot; and &quot;GB&quot; can used in the value). If this value is 0, process capture mode will be off.</p><p><i>Default</i>: 0</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0, replaces 2.0's <b>logfile_backups</b></p>
<p><b>stdout_events_enabled</b></p> <p>If true, PROCESS_LOG_STDOUT events will be emitted when the process writes to its stdout file descriptor. The events will only be emitted if the file descriptor is not in capture mode at the time the data is received (see capture_mode).</p><p><i>Default</i>: 0</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0a7</p>
<p><b>stderr_logfile</b></p> <p>Put process stderr output in this file unless <b>redirect_stderr</b> is true. Accepts the same value types as <b>stdout_logfile</b> and may contain the same Python string expressions.</p><p><b>NOTE:</b></p> <p>It is not possible for two processes to share a single log file (<b>stderr_logfile</b>) when rotation (<b>stderr_logfile_maxbytes</b>) is enabled. This will result in the file being corrupted.</p><p><i>Default</i>: <b>AUTO</b></p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>stderr_logfile_maxbytes</b></p> <p>The maximum number of bytes before logfile rotation for <b>stderr_logfile</b>. Accepts the same value types as <b>stdout_logfile_maxbytes</b>.</p><p><i>Default</i>: 50MB</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>stderr_logfile_backups</b></p> <p>The number of backups to keep around resulting from process stderr log file rotation. If set to 0, no backups will be kept.</p><p><i>Default</i>: 10</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>stderr_capture_maxbytes</b></p> <p>Max number of bytes written to capture FIFO when process is in &quot;stderr capture mode&quot; (see capture_mode). Should be an integer (suffix multipliers like &quot;KB&quot;, &quot;MB&quot; and &quot;GB&quot; can used in the value). If this value is 0, process capture mode will be off.</p><p><i>Default</i>: 0</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>stderr_events_enabled</b></p> <p>If true, PROCESS_LOG_STDERR events will be emitted when the process writes to its stderr file descriptor. The events will only be emitted if the file descriptor is not in capture mode at the time the data is received (see capture_mode).</p><p><i>Default</i>: false</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0a7</p>
<p><b>environment</b></p> <p>A list of key/value pairs in the form <b>KEY=&quot;val&quot;,KEY2=&quot;val2&quot;</b> that will be placed in the child process' environment. The environment string may contain Python string expressions that will be evaluated against a dictionary containing <b>group_name</b>, <b>host_node_name</b>, <b>process_num</b>, <b>program_name</b>, and <b>here</b> (the directory of the supervisord config file). Values containing non-alphanumeric characters should be quoted (e.g. <b>KEY=&quot;val:123&quot;,KEY2=&quot;val,456&quot;</b>). Otherwise, quoting the values is optional but recommended. <b>Note</b> that the subprocess will inherit the environment variables of the shell used to start &quot;supervisord&quot; except for the ones overridden here. See subprocess_environment.</p><p><i>Default</i>: No extra environment</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>directory</b></p> <p>A file path representing a directory to which <b>supervisord</b> should temporarily chdir before exec'ing the child.</p><p><i>Default</i>: No chdir (inherit supervisor's)</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>umask</b></p> <p>An octal number (e.g. 002, 022) representing the umask of the process.</p><p><i>Default</i>: No special umask (inherit supervisor's)</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>serverurl</b></p> <p>The URL passed in the environment to the subprocess process as <b>SUPERVISOR_SERVER_URL</b> (see <b>supervisor.childutils</b>) to allow the subprocess to easily communicate with the internal HTTP server. If provided, it should have the same syntax and structure as the <b>[supervisorctl]</b> section option of the same name. If this is set to AUTO, or is unset, supervisor will automatically construct a server URL, giving preference to a server that listens on UNIX domain sockets over one that listens on an internet socket.</p><p><i>Default</i>: AUTO</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<h3><b>[program:x]</b> Section Example</h3> 
<pre>[program:cat]
command=/bin/cat
process_name=%(program_name)s
numprocs=1
directory=/tmp
umask=022
priority=999
autostart=true
autorestart=unexpected
startsecs=10
startretries=3
exitcodes=0,2
stopsignal=TERM
stopwaitsecs=10
stopasgroup=false
killasgroup=false
user=chrism
redirect_stderr=false
stdout_logfile=/a/path
stdout_logfile_maxbytes=1MB
stdout_logfile_backups=10
stdout_capture_maxbytes=1MB
stdout_events_enabled=false
stderr_logfile=/a/path
stderr_logfile_maxbytes=1MB
stderr_logfile_backups=10
stderr_capture_maxbytes=1MB
stderr_events_enabled=false
environment=A=&quot;1&quot;,B=&quot;2&quot;
serverurl=AUTO
</pre>
<h3><b>[include]</b> Section Settings</h3>
<p>The <b>supervisord.conf</b> file may contain a section named <b>[include]</b>. If the configuration file contains an <b>[include]</b> section, it must contain a single key named &quot;files&quot;. The values in this key specify other configuration files to be included within the configuration.</p> <h3><b>[include]</b> Section Values</h3>
<p><b>files</b></p> <p>A space-separated sequence of file globs. Each file glob may be absolute or relative. If the file glob is relative, it is considered relative to the location of the configuration file which includes it. A &quot;glob&quot; is a file pattern which matches a specified pattern according to the rules used by the Unix shell. No tilde expansion is done, but <b>*</b>, <b>?</b>, and character ranges expressed with <b>[]</b> will be correctly matched. Recursive includes from included files are not supported.</p><p><i>Default</i>: No default (required)</p>
<p><i>Required</i>: Yes.</p>
<p><i>Introduced</i>: 3.0</p>
<h3><b>[include]</b> Section Example</h3> 
<pre>[include]
files = /an/absolute/filename.conf /an/absolute/*.conf foo.conf config??.conf
</pre>
<h3><b>[group:x]</b> Section Settings</h3>
<p>It is often useful to group &quot;homogeneous&quot; process groups (aka &quot;programs&quot;) together into a &quot;heterogeneous&quot; process group so they can be controlled as a unit from Supervisor's various controller interfaces.</p>
<p>To place programs into a group so you can treat them as a unit, define a <b>[group:x]</b> section in your configuration file. The group header value is a composite. It is the word &quot;group&quot;, followed directly by a colon, then the group name. A header value of <b>[group:foo]</b> describes a group with the name of &quot;foo&quot;. The name is used within client applications that control the processes that are created as a result of this configuration. It is an error to create a <b>group</b> section that does not have a name. The name must not include a colon character or a bracket character.</p>
<p>For a <b>[group:x]</b>, there must be one or more <b>[program:x]</b> sections elsewhere in your configuration file, and the group must refer to them by name in the <b>programs</b> value.</p>
<p>If &quot;homogeneous&quot; process groups (represented by program sections) are placed into a &quot;heterogeneous&quot; group via <b>[group:x]</b> section's <b>programs</b> line, the homogeneous groups that are implied by the program section will not exist at runtime in supervisor. Instead, all processes belonging to each of the homogeneous groups will be placed into the heterogeneous group. For example, given the following group configuration:</p> 
<pre>[group:foo]
programs=bar,baz
priority=999
</pre>
<p>Given the above, at supervisord startup, the <b>bar</b> and <b>baz</b> homogeneous groups will not exist, and the processes that would have been under them will now be moved into the <b>foo</b> group.</p> <h3><b>[group:x]</b> Section Values</h3>
<p><b>programs</b></p> <p>A comma-separated list of program names. The programs which are listed become members of the group.</p><p><i>Default</i>: No default (required)</p>
<p><i>Required</i>: Yes.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>priority</b></p> <p>A priority number analogous to a <b>[program:x]</b> priority value assigned to the group.</p><p><i>Default</i>: 999</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<h3><b>[group:x]</b> Section Example</h3> 
<pre>[group:foo]
programs=bar,baz
priority=999
</pre>
<h3><b>[fcgi-program:x]</b> Section Settings</h3>
<p>Supervisor can manage groups of <i>FastCGI</i> processes that all listen on the same socket. Until now, deployment flexibility for FastCGI was limited. To get full process management, you could use mod_fastcgi under Apache but then you were stuck with Apache's inefficient concurrency model of one process or thread per connection. In addition to requiring more CPU and memory resources, the process/thread per connection model can be quickly saturated by a slow resource, preventing other resources from being served. In order to take advantage of newer event-driven web servers such as lighttpd or nginx which don't include a built-in process manager, you had to use scripts like cgi-fcgi or spawn-fcgi. These can be used in conjunction with a process manager such as supervisord or daemontools but require each FastCGI child process to bind to its own socket. The disadvantages of this are: unnecessarily complicated web server configuration, ungraceful restarts, and reduced fault tolerance. With fewer sockets to configure, web server configurations are much smaller if groups of FastCGI processes can share sockets. Shared sockets allow for graceful restarts because the socket remains bound by the parent process while any of the child processes are being restarted. Finally, shared sockets are more fault tolerant because if a given process fails, other processes can continue to serve inbound connections.</p>
<p>With integrated FastCGI spawning support, Supervisor gives you the best of both worlds. You get full-featured process management with groups of FastCGI processes sharing sockets without being tied to a particular web server. It's a clean separation of concerns, allowing the web server and the process manager to each do what they do best.</p>
<p><b>NOTE:</b></p> <p>The socket manager in Supervisor was originally developed to support FastCGI processes but it is not limited to FastCGI. Other protocols may be used as well with no special configuration. Any program that can access an open socket from a file descriptor (e.g. with <i>socket.fromfd</i> in Python) can use the socket manager. Supervisor will automatically create the socket, bind, and listen before forking the first child in a group. The socket will be passed to each child on file descriptor number <b>0</b> (zero). When the last child in the group exits, Supervisor will close the socket.</p><p>All the options available to <b>[program:x]</b> sections are also respected by <b>fcgi-program</b> sections.</p> <h3><b>[fcgi-program:x]</b> Section Values</h3>
<p><b>[fcgi-program:x]</b> sections have a single key which <b>[program:x]</b> sections do not have.</p>
<p><b>socket</b></p> <p>The FastCGI socket for this program, either TCP or UNIX domain socket. For TCP sockets, use this format: <b>tcp://localhost:9002</b>. For UNIX domain sockets, use <b>unix:///absolute/path/to/file.sock</b>. String expressions are evaluated against a dictionary containing the keys &quot;program_name&quot; and &quot;here&quot; (the directory of the supervisord config file).</p><p><i>Default</i>: No default.</p>
<p><i>Required</i>: Yes.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>socket_owner</b></p> <p>For UNIX domain sockets, this parameter can be used to specify the user and group for the FastCGI socket. May be a UNIX username (e.g. chrism) or a UNIX username and group separated by a colon (e.g. chrism:wheel).</p><p><i>Default</i>: Uses the user and group set for the fcgi-program</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p><b>socket_mode</b></p> <p>For UNIX domain sockets, this parameter can be used to specify the permission mode.</p><p><i>Default</i>: 0700</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<p>Consult <i>[program:x] Section Settings</i> for other allowable keys, delta the above constraints and additions.</p> <h3><b>[fcgi-program:x]</b> Section Example</h3> 
<pre>[fcgi-program:fcgiprogramname]
command=/usr/bin/example.fcgi
socket=unix:///run/supervisor/%(program_name)s.sock
socket_owner=chrism
socket_mode=0700
process_name=%(program_name)s_%(process_num)02d
numprocs=5
directory=/tmp
umask=022
priority=999
autostart=true
autorestart=unexpected
startsecs=1
startretries=3
exitcodes=0,2
stopsignal=QUIT
stopasgroup=false
killasgroup=false
stopwaitsecs=10
user=chrism
redirect_stderr=true
stdout_logfile=/a/path
stdout_logfile_maxbytes=1MB
stdout_logfile_backups=10
stdout_events_enabled=false
stderr_logfile=/a/path
stderr_logfile_maxbytes=1MB
stderr_logfile_backups=10
stderr_events_enabled=false
environment=A=&quot;1&quot;,B=&quot;2&quot;
serverurl=AUTO
</pre>
<h3><b>[eventlistener:x]</b> Section Settings</h3>
<p>Supervisor allows specialized homogeneous process groups (&quot;event listener pools&quot;) to be defined within the configuration file. These pools contain processes that are meant to receive and respond to event notifications from supervisor's event system. See events for an explanation of how events work and how to implement programs that can be declared as event listeners.</p>
<p>Note that all the options available to <b>[program:x]</b> sections are respected by eventlistener sections <i>except</i> for <b>stdout_capture_maxbytes</b> and <b>stderr_capture_maxbytes</b> (event listeners cannot emit process communication events, see capture_mode).</p> <h3><b>[eventlistener:x]</b> Section Values</h3>
<p><b>[eventlistener:x]</b> sections have a few keys which <b>[program:x]</b> sections do not have.</p>
<p><b>buffer_size</b></p> <p>The event listener pool's event queue buffer size. When a listener pool's event buffer is overflowed (as can happen when an event listener pool cannot keep up with all of the events sent to it), the oldest event in the buffer is discarded.</p><p><b>events</b></p> <p>A comma-separated list of event type names that this listener is &quot;interested&quot; in receiving notifications for (see event_types for a list of valid event type names).</p><p><b>result_handler</b></p> <p>A <i>pkg_resources entry point string</i> that resolves to a Python callable. The default value is <b>supervisor.dispatchers:default_handler</b>. Specifying an alternate result handler is a very uncommon thing to need to do, and as a result, how to create one is not documented.</p><p>Consult <i>[program:x] Section Settings</i> for other allowable keys, delta the above constraints and additions.</p> <h3><b>[eventlistener:x]</b> Section Example</h3> 
<pre>[eventlistener:theeventlistenername]
command=/bin/eventlistener
process_name=%(program_name)s_%(process_num)02d
numprocs=5
events=PROCESS_STATE
buffer_size=10
directory=/tmp
umask=022
priority=-1
autostart=true
autorestart=unexpected
startsecs=1
startretries=3
exitcodes=0,2
stopsignal=QUIT
stopwaitsecs=10
stopasgroup=false
killasgroup=false
user=chrism
redirect_stderr=false
stdout_logfile=/a/path
stdout_logfile_maxbytes=1MB
stdout_logfile_backups=10
stdout_events_enabled=false
stderr_logfile=/a/path
stderr_logfile_maxbytes=1MB
stderr_logfile_backups=10
stderr_events_enabled=false
environment=A=&quot;1&quot;,B=&quot;2&quot;
serverurl=AUTO
</pre>
<h3><b>[rpcinterface:x]</b> Section Settings</h3>
<p>Adding <b>rpcinterface:x</b> settings in the configuration file is only useful for people who wish to extend supervisor with additional custom behavior.</p>
<p>In the sample config file, there is a section which is named <b>[rpcinterface:supervisor]</b>. By default it looks like the following.</p> 
<pre>[rpcinterface:supervisor]
supervisor.rpcinterface_factory = supervisor.rpcinterface:make_main_rpcinterface
</pre>
<p>The <b>[rpcinterface:supervisor]</b> section <i>must</i> remain in the configuration for the standard setup of supervisor to work properly. If you don't want supervisor to do anything it doesn't already do out of the box, this is all you need to know about this type of section.</p>
<p>However, if you wish to add rpc interface namespaces in order to customize supervisor, you may add additional <b>[rpcinterface:foo]</b> sections, where &quot;foo&quot; represents the namespace of the interface (from the web root), and the value named by <b>supervisor.rpcinterface_factory</b> is a factory callable which should have a function signature that accepts a single positional argument <b>supervisord</b> and as many keyword arguments as required to perform configuration. Any extra key/value pairs defined within the <b>[rpcinterface:x]</b> section will be passed as keyword arguments to the factory.</p>
<p>Here's an example of a factory function, created in the <b>__init__.py</b> file of the Python package <b>my.package</b>.</p> 
<pre>from my.package.rpcinterface import AnotherRPCInterface
def make_another_rpcinterface(supervisord, **config):
    retries = int(config.get('retries', 0))
    another_rpc_interface = AnotherRPCInterface(supervisord, retries)
    return another_rpc_interface
</pre>
<p>And a section in the config file meant to configure it.</p> 
<pre>[rpcinterface:another]
supervisor.rpcinterface_factory = my.package:make_another_rpcinterface
retries = 1
</pre>
<h3><b>[rpcinterface:x]</b> Section Values</h3>
<p><b>supervisor.rpcinterface_factory</b></p> <p><b>pkg_resources</b> &quot;entry point&quot; dotted name to your RPC interface's factory function.</p><p><i>Default</i>: N/A</p>
<p><i>Required</i>: No.</p>
<p><i>Introduced</i>: 3.0</p>
<h3><b>[rpcinterface:x]</b> Section Example</h3> 
<pre>[rpcinterface:another]
supervisor.rpcinterface_factory = my.package:make_another_rpcinterface
retries = 1
</pre>
<h3>Subprocesses</h3>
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
<p>All other state transitions are managed by supervisord automatically.</p> <h3>Logging</h3>
<p>One of the main tasks that <b>supervisord</b> performs is logging. <b>supervisord</b> logs an activity log detailing what it's doing as it runs. It also logs child process stdout and stderr output to other files if configured to do so.</p> <h3>Activity Log</h3>
<p>The activity log is the place where <b>supervisord</b> logs messages about its own health, its subprocess' state changes, any messages that result from events, and debug and informational messages. The path to the activity log is configured via the <b>logfile</b> parameter in the <b>[supervisord]</b> section of the configuration file, defaulting to <b>$CWD/supervisord.log</b>. Sample activity log traffic is shown in the example below. Some lines have been broken to better fit the screen.</p> <h3>Sample Activity Log Output</h3> 
<pre>2007-09-08 14:43:22,886 DEBG 127.0.0.1:Medusa (V1.11) started at Sat Sep  8 14:43:22 2007
        Hostname: kingfish
        Port:9001
2007-09-08 14:43:22,961 INFO RPC interface 'supervisor' initialized
2007-09-08 14:43:22,961 CRIT Running without any HTTP authentication checking
2007-09-08 14:43:22,962 INFO supervisord started with pid 27347
2007-09-08 14:43:23,965 INFO spawned: 'listener_00' with pid 27349
2007-09-08 14:43:23,970 INFO spawned: 'eventgen' with pid 27350
2007-09-08 14:43:23,990 INFO spawned: 'grower' with pid 27351
2007-09-08 14:43:24,059 DEBG 'listener_00' stderr output:
 /Users/chrism/projects/supervisor/supervisor2/dev-sandbox/bin/python:
 can't open file '/Users/chrism/projects/supervisor/supervisor2/src/supervisor/scripts/osx_eventgen_listener.py':
 [Errno 2] No such file or directory
2007-09-08 14:43:24,060 DEBG fd 7 closed, stopped monitoring &lt;PEventListenerDispatcher at 19910168 for
 &lt;Subprocess at 18892960 with name listener_00 in state STARTING&gt; (stdout)&gt;
2007-09-08 14:43:24,060 INFO exited: listener_00 (exit status 2; not expected)
2007-09-08 14:43:24,061 DEBG received SIGCHLD indicating a child quit
</pre>
<p>The activity log &quot;level&quot; is configured in the config file via the <b>loglevel</b> parameter in the <b>[supervisord]</b> ini file section. When <b>loglevel</b> is set, messages of the specified priority, plus those with any higher priority are logged to the activity log. For example, if <b>loglevel</b> is <b>error</b>, messages of <b>error</b> and <b>critical</b> priority will be logged. However, if loglevel is <b>warn</b>, messages of <b>warn</b>, <b>error</b>, and <b>critical</b> will be logged.</p> <h3>Activity Log Levels</h3>
<p>The below table describes the logging levels in more detail, ordered in highest priority to lowest. The &quot;Config File Value&quot; is the string provided to the <b>loglevel</b> parameter in the <b>[supervisord]</b> section of configuration file and the &quot;Output Code&quot; is the code that shows up in activity log output lines.</p>
<table style="border-top-style: solid;"> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">Config File Value</td> <td style="border-right-style: solid;">Output Code</td> <td style="border-right-style: solid;">Description</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">critical</td> <td style="border-right-style: solid;">CRIT</td> <td style="border-right-style: solid;">Messages that indicate a condition that requires immediate user attention, a supervisor state change, or an error in supervisor itself.</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">error</td> <td style="border-right-style: solid;">ERRO</td> <td style="border-right-style: solid;">Messages that indicate a potentially ignorable error condition (e.g. unable to clear a log directory).</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">warn</td> <td style="border-right-style: solid;">WARN</td> <td style="border-right-style: solid;">Messages that indicate an anomalous condition which isn't an error.</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">info</td> <td style="border-right-style: solid;">INFO</td> <td style="border-right-style: solid;">Normal informational output. This is the default log level if none is explicitly configured.</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">debug</td> <td style="border-right-style: solid;">DEBG</td> <td style="border-right-style: solid;">Messages useful for users trying to debug process configuration and communications behavior (process output, listener state changes, event notifications).</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">trace</td> <td style="border-right-style: solid;">TRAC</td> <td style="border-right-style: solid;">Messages useful for developers trying to debug supervisor plugins, and information about HTTP and RPC requests and responses.</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">blather</td> <td style="border-right-style: solid;">BLAT</td> <td style="border-right-style: solid;">Messages useful for developers trying to debug supervisor itself.</td> </tr>
</table> <h3>Activity Log Rotation</h3>
<p>The activity log is &quot;rotated&quot; by <b>supervisord</b> based on the combination of the <b>logfile_maxbytes</b> and the <b>logfile_backups</b> parameters in the <b>[supervisord]</b> section of the configuration file. When the activity log reaches <b>logfile_maxbytes</b> bytes, the current log file is moved to a backup file and a new activity log file is created. When this happens, if the number of existing backup files is greater than or equal to <b>logfile_backups</b>, the oldest backup file is removed and the backup files are renamed accordingly. If the file being written to is named <b>supervisord.log</b>, when it exceeds <b>logfile_maxbytes</b>, it is closed and renamed to <b>supervisord.log.1</b>, and if files <b>supervisord.log.1</b>, <b>supervisord.log.2</b> etc. exist, then they are renamed to <b>supervisord.log.2</b>, <b>supervisord.log.3</b> etc. respectively. If <b>logfile_maxbytes</b> is 0, the logfile is never rotated (and thus backups are never made). If <b>logfile_backups</b> is 0, no backups will be kept.</p> <h3>Child Process Logs</h3>
<p>The stdout of child processes spawned by supervisor, by default, is captured for redisplay to users of <b>supervisorctl</b> and other clients. If no specific logfile-related configuration is performed in a <b>[program:x]</b>, <b>[fcgi-program:x]</b>, or <b>[eventlistener:x]</b> section in the configuration file, the following is true:</p> <ul> <li><b>supervisord</b> will capture the child process' stdout and stderr output into temporary files. Each stream is captured to a separate file. This is known as <b>AUTO</b> log mode.</li> <li><b>AUTO</b> log files are named automatically and placed in the directory configured as <b>childlogdir</b> of the <b>[supervisord]</b> section of the config file.</li> <li>The size of each <b>AUTO</b> log file is bounded by the <b>{streamname}_logfile_maxbytes</b> value of the program section (where {streamname} is &quot;stdout&quot; or &quot;stderr&quot;). When it reaches that number, it is rotated (like the activity log), based on the <b>{streamname}_logfile_backups</b>.</li>
</ul><p>The configuration keys that influence child process logging in <b>[program:x]</b> and <b>[fcgi-program:x]</b> sections are these:</p>
<p><b>redirect_stderr</b>, <b>stdout_logfile</b>, <b>stdout_logfile_maxbytes</b>, <b>stdout_logfile_backups</b>, <b>stdout_capture_maxbytes</b>, <b>stderr_logfile</b>, <b>stderr_logfile_maxbytes</b>, <b>stderr_logfile_backups</b> and <b>stderr_capture_maxbytes</b>.</p>
<p>One may set <b>stdout_logfile</b> or <b>stderr_logfile</b> to the special string &quot;syslog&quot;. In this case, logs will be routed to the syslog service instead of being saved to files.</p>
<p><b>[eventlistener:x]</b> sections may not specify <b>redirect_stderr</b>, <b>stdout_capture_maxbytes</b>, or <b>stderr_capture_maxbytes</b>, but otherwise they accept the same values.</p>
<p>The configuration keys that influence child process logging in the <b>[supervisord]</b> config file section are these: <b>childlogdir</b>, and <b>nocleanup</b>.</p> <h3>Capture Mode</h3>
<p>Capture mode is an advanced feature of Supervisor. You needn't understand capture mode unless you want to take actions based on data parsed from subprocess output.</p>
<p>If a <b>[program:x]</b> section in the configuration file defines a non-zero <b>stdout_capture_maxbytes</b> or <b>stderr_capture_maxbytes</b> parameter, each process represented by the program section may emit special tokens on its stdout or stderr stream (respectively) which will effectively cause supervisor to emit a <b>PROCESS_COMMUNICATION</b> event (see events for a description of events).</p>
<p>The process communications protocol relies on two tags, one which commands supervisor to enter &quot;capture mode&quot; for the stream and one which commands it to exit. When a process stream enters &quot;capture mode&quot;, data sent to the stream will be sent to a separate buffer in memory, the &quot;capture buffer&quot;, which is allowed to contain a maximum of <b>capture_maxbytes</b> bytes. During capture mode, when the buffer's length exceeds <b>capture_maxbytes</b> bytes, the earliest data in the buffer is discarded to make room for new data. When a process stream exits capture mode, a <b>PROCESS_COMMUNICATION</b> event subtype is emitted by supervisor, which may be intercepted by event listeners.</p>
<p>The tag to begin &quot;capture mode&quot; in a process stream is <b>&lt;!--XSUPERVISOR:BEGIN--&gt;</b>. The tag to exit capture mode is <b>&lt;!--XSUPERVISOR:END--&gt;</b>. The data between these tags may be arbitrary, and forms the payload of the <b>PROCESS_COMMUNICATION</b> event. For example, if a program is set up with a <b>stdout_capture_maxbytes</b> of &quot;1MB&quot;, and it emits the following on its stdout stream:</p> 
<pre>&lt;!--XSUPERVISOR:BEGIN--&gt;Hello!&lt;!--XSUPERVISOR:END--&gt;
</pre>
<p>In this circumstance, <b>supervisord</b> will emit a <b>PROCESS_COMMUNICATIONS_STDOUT</b> event with data in the payload of &quot;Hello!&quot;.</p>
<p>An example of a script (written in Python) which emits a process communication event is in the <b>scripts</b> directory of the supervisor package, named <b>sample_commevent.py</b>.</p>
<p>The output of processes specified as &quot;event listeners&quot; (<b>[eventlistener:x]</b> sections) is not processed this way. Output from these processes cannot enter capture mode.</p> <h3>Extending Supervisor's XML-RPC API</h3>
<p>Supervisor can be extended with new XML-RPC APIs. Several third-party plugins already exist that can be wired into your Supervisor configuration. You may additionally write your own. Extensible XML-RPC interfaces is an advanced feature, introduced in version 3.0. You needn't understand it unless you wish to use an existing third-party RPC interface plugin or if you wish to write your own RPC interface plugin.</p> <h3>Configuring XML-RPC Interface Factories</h3>
<p>An additional RPC interface is configured into a supervisor installation by adding a <b>[rpcinterface:x]</b> section in the Supervisor configuration file.</p>
<p>In the sample config file, there is a section which is named <b>[rpcinterface:supervisor]</b>. By default it looks like this:</p> 
<pre>[rpcinterface:supervisor]
supervisor.rpcinterface_factory = supervisor.rpcinterface:make_main_rpcinterface
</pre>
<p>This section <i>must</i> remain in the configuration for the standard setup of supervisor to work properly. If you don't want supervisor to do anything it doesn't already do out of the box, this is all you need to know about this type of section.</p>
<p>However, if you wish to add additional XML-RPC interface namespaces to a configuration of supervisor, you may add additional <b>[rpcinterface:foo]</b> sections, where &quot;foo&quot; represents the namespace of the interface (from the web root), and the value named by <b>supervisor.rpcinterface_factory</b> is a factory callable written in Python which should have a function signature that accepts a single positional argument <b>supervisord</b> and as many keyword arguments as required to perform configuration. Any key/value pairs defined within the <b>rpcinterface:foo</b> section will be passed as keyword arguments to the factory. Here's an example of a factory function, created in the package <b>my.package</b>.</p> 
<pre>def make_another_rpcinterface(supervisord, **config):
    retries = int(config.get('retries', 0))
    another_rpc_interface = AnotherRPCInterface(supervisord, retries)
    return another_rpc_interface
</pre>
<p>And a section in the config file meant to configure it.</p> 
<pre>[rpcinterface:another]
supervisor.rpcinterface_factory = my.package:make_another_rpcinterface
retries = 1
</pre>
<h3>Glossary</h3> <dl> 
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
</dl><h2>API DOCUMENTATION</h2> <h3>XML-RPC API Documentation</h3>
<p>To use the XML-RPC interface, connect to supervisor's HTTP port with any XML-RPC client library and run commands against it. An example of doing this using Python's <b>xmlrpclib</b> client library is as follows.</p> 
<pre>import xmlrpclib
server = xmlrpclib.Server('http://localhost:9001/RPC2')
</pre>
<p>You may call methods against <b>supervisord</b> and its subprocesses by using the <b>supervisor</b> namespace. An example is provided below.</p> 
<pre>server.supervisor.getState()
</pre>
<p>You can get a list of methods supported by the <b>supervisord</b> XML-RPC interface by using the XML-RPC <b>system.listMethods</b> API:</p> 
<pre>server.system.listMethods()
</pre>
<p>You can see help on a method by using the <b>system.methodHelp</b> API against the method:</p> 
<pre>server.system.methodHelp('supervisor.shutdown')
</pre>
<p>The <b>supervisord</b> XML-RPC interface also supports the <i>XML-RPC multicall API</i>.</p>
<p>You can extend <b>supervisord</b> functionality with new XML-RPC API methods by adding new top-level RPC interfaces as necessary. See rpcinterface_factories.</p>
<p><b>NOTE:</b></p> <p>Any XML-RPC method call may result in a fault response. This includes errors caused by the client such as bad arguments, and any errors that make <b>supervisord</b> unable to fulfill the request. Many XML-RPC client programs will raise an exception when a fault response is encountered.</p><h3>Status and Control</h3> <dl> 
<dt><b>class supervisor.rpcinterface.SupervisorNamespaceRPCInterface(supervisord)</b></dt> 

</dl> <dl> 
<dt><b>getAPIVersion()</b></dt> 
<dd>Return the version of the RPC API used by supervisord <p>@return string version version id</p> <p>This API is versioned separately from Supervisor itself. The API version returned by <b>getAPIVersion</b> only changes when the API changes. Its purpose is to help the client identify with which version of the Supervisor API it is communicating.</p> <p>When writing software that communicates with this API, it is highly recommended that you first test the API version for compatibility before making method calls.</p> <p><b>NOTE:</b></p> </dd>
</dl> <p>The <b>getAPIVersion</b> method replaces <b>getVersion</b> found in Supervisor versions prior to 3.0a1. It is aliased for compatibility but getVersion() is deprecated and support will be dropped from Supervisor in a future version.</p>
<dl> 
<dt><b>getSupervisorVersion()</b></dt> 
<dd>Return the version of the supervisor package in use by supervisord <p>@return string version version id</p> </dd>
</dl>

<dl> 
<dt><b>getIdentification()</b></dt> 
<dd>Return identifiying string of supervisord <p>@return string identifier identifying string</p> <p>This method allows the client to identify with which Supervisor instance it is communicating in the case of environments where multiple Supervisors may be running.</p> <p>The identification is a string that must be set in Supervisor’s configuration file. This method simply returns that value back to the client.</p> </dd>
</dl>

<dl> 
<dt><b>getState()</b></dt> 
<dd>Return current state of supervisord as a struct <p>@return struct A struct with keys int statecode, string statename</p> <p>This is an internal value maintained by Supervisor that determines what Supervisor believes to be its current operational state.</p> <p>Some method calls can alter the current state of the Supervisor. For example, calling the method supervisor.shutdown() while the station is in the RUNNING state places the Supervisor in the SHUTDOWN state while it is shutting down.</p> <p>The supervisor.getState() method provides a means for the client to check Supervisor's state, both for informational purposes and to ensure that the methods it intends to call will be permitted.</p> <p>The return value is a struct:</p> </dd>
</dl> 
<pre>{'statecode': 1,
 'statename': 'RUNNING'}
</pre>
<p>The possible return values are:</p>
<table style="border-top-style: solid;"> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">statecode</td> <td style="border-right-style: solid;">statename</td> <td style="border-right-style: solid;">Description</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td style="border-right-style: solid;">FATAL</td> <td style="border-right-style: solid;">Supervisor has experienced a serious error.</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td style="border-right-style: solid;">RUNNING</td> <td style="border-right-style: solid;">Supervisor is working normally.</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td style="border-right-style: solid;">RESTARTING</td> <td style="border-right-style: solid;">Supervisor is in the process of restarting.</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">-1</td> <td style="border-right-style: solid;">SHUTDOWN</td> <td style="border-right-style: solid;">Supervisor is in the process of shutting down.</td> </tr>
</table>
<p>The <b>FATAL</b> state reports unrecoverable errors, such as internal errors inside Supervisor or system runaway conditions. Once set to <b>FATAL</b>, the Supervisor can never return to any other state without being restarted.</p>
<p>In the <b>FATAL</b> state, all future methods except supervisor.shutdown() and supervisor.restart() will automatically fail without being called and the fault <b>FATAL_STATE</b> will be raised.</p>
<p>In the <b>SHUTDOWN</b> or <b>RESTARTING</b> states, all method calls are ignored and their possible return values are undefined.</p>

<dl> 
<dt><b>getPID()</b></dt> 
<dd>Return the PID of supervisord <p>@return int PID</p> </dd>
</dl>

<dl> 
<dt><b>readLog(offset, length)</b></dt> 
<dd>Read length bytes from the main log starting at offset <p>@param int offset offset to start reading from. @param int length number of bytes to read from the log. @return string result Bytes of log</p> <p>It can either return the entire log, a number of characters from the tail of the log, or a slice of the log specified by the offset and length parameters:</p> <table style="border-top-style: solid;"> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">Offset</td> <td style="border-right-style: solid;">Length</td> <td style="border-right-style: solid;">Behavior of <b>readProcessLog</b></td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">Negative</td> <td style="border-right-style: solid;">Not Zero</td> <td style="border-right-style: solid;">Bad arguments. This will raise the fault <b>BAD_ARGUMENTS</b>.</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">Negative</td> <td style="border-right-style: solid;">Zero</td> <td style="border-right-style: solid;">This will return the tail of the log, or offset number of characters from the end of the log. For example, if <b>offset</b> = -4 and <b>length</b> = 0, then the last four characters will be returned from the end of the log.</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">Zero or Positive</td> <td style="border-right-style: solid;">Negative</td> <td style="border-right-style: solid;">Bad arguments. This will raise the fault <b>BAD_ARGUMENTS</b>.</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">Zero or Positive</td> <td style="border-right-style: solid;">Zero</td> <td style="border-right-style: solid;">All characters will be returned from the <b>offset</b> specified.</td> </tr> <tr style="border-left-style: solid; border-bottom-style: solid;"> <td style="border-right-style: solid;">Zero or Positive</td> <td style="border-right-style: solid;">Positive</td> <td style="border-right-style: solid;">A number of characters length will be returned from the <b>offset</b>.</td> </tr> </table> <p>If the log is empty and the entire log is requested, an empty string is returned.</p> <p>If either offset or length is out of range, the fault <b>BAD_ARGUMENTS</b> will be returned.</p> <p>If the log cannot be read, this method will raise either the <b>NO_FILE</b> error if the file does not exist or the <b>FAILED</b> error if any other problem was encountered.</p> <p><b>NOTE:</b></p> </dd>
</dl> <p>The readLog() method replaces readMainLog() found in Supervisor versions prior to 2.1. It is aliased for compatibility but readMainLog() is deprecated and support will be dropped from Supervisor in a future version.</p>
<dl> 
<dt><b>clearLog()</b></dt> 
<dd>Clear the main log. <p>@return boolean result always returns True unless error</p> <p>If the log cannot be cleared because the log file does not exist, the fault <b>NO_FILE</b> will be raised. If the log cannot be cleared for any other reason, the fault <b>FAILED</b> will be raised.</p> </dd>
</dl>

<dl> 
<dt><b>shutdown()</b></dt> 
<dd>Shut down the supervisor process <p>@return boolean result always returns True unless error</p> <p>This method shuts down the Supervisor daemon. If any processes are running, they are automatically killed without warning.</p> <p>Unlike most other methods, if Supervisor is in the <b>FATAL</b> state, this method will still function.</p> </dd>
</dl>

<dl> 
<dt><b>restart()</b></dt> 
<dd>Restart the supervisor process <p>@return boolean result always return True unless error</p> <p>This method soft restarts the Supervisor daemon. If any processes are running, they are automatically killed without warning. Note that the actual UNIX process for Supervisor cannot restart; only Supervisor’s main program loop. This has the effect of resetting the internal states of Supervisor.</p> <p>Unlike most other methods, if Supervisor is in the <b>FATAL</b> state, this method will still function.</p> </dd>
</dl>
<h3>Process Control</h3> <dl> 
<dt><b>class supervisor.rpcinterface.SupervisorNamespaceRPCInterface(supervisord)</b></dt> 

</dl> <dl> 
<dt><b>getProcessInfo(name)</b></dt> 
<dd>Get info about a process named name <p>@param string name The name of the process (or 'group:name') @return struct result A structure containing data about the process</p> <p>The return value is a struct:</p> </dd>
</dl> 
<pre>{'name':           'process name',
 'group':          'group name',
 'description':    'pid 18806, uptime 0:03:12'
 'start':          1200361776,
 'stop':           0,
 'now':            1200361812,
 'state':          1,
 'statename':      'RUNNING',
 'spawnerr':       '',
 'exitstatus':     0,
 'logfile':        '/path/to/stdout-log', # deprecated, b/c only
 'stdout_logfile': '/path/to/stdout-log',
 'stderr_logfile': '/path/to/stderr-log',
 'pid':            1}
</pre>

<dl> 
<dt><b>name</b></dt> 
<dd>Name of the process</dd>
</dl>

<dl> 
<dt><b>group</b></dt> 
<dd>Name of the process' group</dd>
</dl>

<dl> 
<dt><b>description</b></dt> 
<dd>If process state is running description's value is process_id and uptime. Example &quot;pid 18806, uptime 0:03:12 &quot;. If process state is stopped description's value is stop time. Example:&quot;Jun 5 03:16 PM &quot;.</dd>
</dl>

<dl> 
<dt><b>start</b></dt> 
<dd>UNIX timestamp of when the process was started</dd>
</dl>

<dl> 
<dt><b>stop</b></dt> 
<dd>UNIX timestamp of when the process last ended, or 0 if the process has never been stopped.</dd>
</dl>

<dl> 
<dt><b>now</b></dt> 
<dd>UNIX timestamp of the current time, which can be used to calculate process up-time.</dd>
</dl>

<dl> 
<dt><b>state</b></dt> 
<dd>State code, see process_states.</dd>
</dl>

<dl> 
<dt><b>statename</b></dt> 
<dd>String description of <i>state</i>, see process_states.</dd>
</dl>

<dl> 
<dt><b>logfile</b></dt> 
<dd>Deprecated alias for <b>stdout_logfile</b>. This is provided only for compatibility with clients written for Supervisor 2.x and may be removed in the future. Use <b>stdout_logfile</b> instead.</dd>
</dl>

<dl> 
<dt><b>stdout_logfile</b></dt> 
<dd>Absolute path and filename to the STDOUT logfile</dd>
</dl>

<dl> 
<dt><b>stderr_logfile</b></dt> 
<dd>Absolute path and filename to the STDOUT logfile</dd>
</dl>

<dl> 
<dt><b>spawnerr</b></dt> 
<dd>Description of error that occurred during spawn, or empty string if none.</dd>
</dl>

<dl> 
<dt><b>exitstatus</b></dt> 
<dd>Exit status (errorlevel) of process, or 0 if the process is still running.</dd>
</dl>

<dl> 
<dt><b>pid</b></dt> 
<dd>UNIX process ID (PID) of the process, or 0 if the process is not running.</dd>
</dl>

<dl> 
<dt><b>getAllProcessInfo()</b></dt> 
<dd>Get info about all processes <p>@return array result An array of process status results</p> <p>Each element contains a struct, and this struct contains the exact same elements as the struct returned by <b>getProcessInfo</b>. If the process table is empty, an empty array is returned.</p> </dd>
</dl>

<dl> 
<dt><b>startProcess(name, wait=True)</b></dt> 
<dd>Start a process <p>@param string name Process name (or <b>group:name</b>, or <b>group:*</b>) @param boolean wait Wait for process to be fully started @return boolean result Always true unless error</p> </dd>
</dl>

<dl> 
<dt><b>startAllProcesses(wait=True)</b></dt> 
<dd>Start all processes listed in the configuration file <p>@param boolean wait Wait for each process to be fully started @return array result An array of process status info structs</p> </dd>
</dl>

<dl> 
<dt><b>startProcessGroup(name, wait=True)</b></dt> 
<dd>Start all processes in the group named 'name' <p>@param string name The group name @param boolean wait Wait for each process to be fully started @return array result An array of process status info structs</p> </dd>
</dl>

<dl> 
<dt><b>stopProcess(name, wait=True)</b></dt> 
<dd>Stop a process named by name <p>@param string name The name of the process to stop (or 'group:name') @param boolean wait Wait for the process to be fully stopped @return boolean result Always return True unless error</p> </dd>
</dl>

<dl> 
<dt><b>stopProcessGroup(name, wait=True)</b></dt> 
<dd>Stop all processes in the process group named 'name' <p>@param string name The group name @param boolean wait Wait for each process to be fully stopped @return array result An array of process status info structs</p> </dd>
</dl>

<dl> 
<dt><b>stopAllProcesses(wait=True)</b></dt> 
<dd>Stop all processes in the process list <p>@param boolean wait Wait for each process to be fully stopped @return array result An array of process status info structs</p> </dd>
</dl>

<dl> 
<dt><b>sendProcessStdin(name, chars)</b></dt> 
<dd>Send a string of chars to the stdin of the process name. If non-7-bit data is sent (unicode), it is encoded to utf-8 before being sent to the process' stdin. If chars is not a string or is not unicode, raise INCORRECT_PARAMETERS. If the process is not running, raise NOT_RUNNING. If the process' stdin cannot accept input (e.g. it was closed by the child process), raise NO_FILE. <p>@param string name The process name to send to (or 'group:name') @param string chars The character data to send to the process @return boolean result Always return True unless error</p> </dd>
</dl>

<dl> 
<dt><b>sendRemoteCommEvent(type, data)</b></dt> 
<dd>Send an event that will be received by event listener subprocesses subscribing to the RemoteCommunicationEvent. <p>@param string type String for the &quot;type&quot; key in the event header @param string data Data for the event body @return boolean Always return True unless error</p> </dd>
</dl>

<dl> 
<dt><b>reloadConfig()</b></dt> 
<dd>Reload configuration <p>@return boolean result always return True unless error</p> </dd>
</dl>

<dl> 
<dt><b>addProcessGroup(name)</b></dt> 
<dd>Update the config for a running process from config file. <p>@param string name name of process group to add @return boolean result true if successful</p> </dd>
</dl>

<dl> 
<dt><b>removeProcessGroup(name)</b></dt> 
<dd>Remove a stopped process from the active configuration. <p>@param string name name of process group to remove @return boolean result Indicates whether the removal was successful</p> </dd>
</dl>
<h3>Process Logging</h3> <dl> 
<dt><b>class supervisor.rpcinterface.SupervisorNamespaceRPCInterface(supervisord)</b></dt> 

</dl> <dl> 
<dt><b>readProcessStdoutLog(name, offset, length)</b></dt> 
<dd>Read length bytes from name's stdout log starting at offset <p>@param string name the name of the process (or 'group:name') @param int offset offset to start reading from. @param int length number of bytes to read from the log. @return string result Bytes of log</p> </dd>
</dl>

<dl> 
<dt><b>readProcessStderrLog(name, offset, length)</b></dt> 
<dd>Read length bytes from name's stderr log starting at offset <p>@param string name the name of the process (or 'group:name') @param int offset offset to start reading from. @param int length number of bytes to read from the log. @return string result Bytes of log</p> </dd>
</dl>

<dl> 
<dt><b>tailProcessStdoutLog(name, offset, length)</b></dt> 
<dd>Provides a more efficient way to tail the (stdout) log than readProcessStdoutLog(). Use readProcessStdoutLog() to read chunks and tailProcessStdoutLog() to tail. <p>Requests (length) bytes from the (name)'s log, starting at (offset). If the total log size is greater than (offset + length), the overflow flag is set and the (offset) is automatically increased to position the buffer at the end of the log. If less than (length) bytes are available, the maximum number of available bytes will be returned. (offset) returned is always the last offset in the log +1.</p> <p>@param string name the name of the process (or 'group:name') @param int offset offset to start reading from @param int length maximum number of bytes to return @return array result [string bytes, int offset, bool overflow]</p> </dd>
</dl>

<dl> 
<dt><b>tailProcessStderrLog(name, offset, length)</b></dt> 
<dd>Provides a more efficient way to tail the (stderr) log than readProcessStderrLog(). Use readProcessStderrLog() to read chunks and tailProcessStderrLog() to tail. <p>Requests (length) bytes from the (name)'s log, starting at (offset). If the total log size is greater than (offset + length), the overflow flag is set and the (offset) is automatically increased to position the buffer at the end of the log. If less than (length) bytes are available, the maximum number of available bytes will be returned. (offset) returned is always the last offset in the log +1.</p> <p>@param string name the name of the process (or 'group:name') @param int offset offset to start reading from @param int length maximum number of bytes to return @return array result [string bytes, int offset, bool overflow]</p> </dd>
</dl>

<dl> 
<dt><b>clearProcessLogs(name)</b></dt> 
<dd>Clear the stdout and stderr logs for the named process and reopen them. <p>@param string name The name of the process (or 'group:name') @return boolean result Always True unless error</p> </dd>
</dl>

<dl> 
<dt><b>clearAllProcessLogs()</b></dt> 
<dd>Clear all process log files <p>@return array result An array of process status info structs</p> </dd>
</dl>
<h3>System Methods</h3> <dl> 
<dt><b>class supervisor.xmlrpc.SystemNamespaceRPCInterface(namespaces)</b></dt> 

</dl> <dl> 
<dt><b>listMethods()</b></dt> 
<dd>Return an array listing the available method names <p>@return array result An array of method names available (strings).</p> </dd>
</dl>

<dl> 
<dt><b>methodHelp(name)</b></dt> 
<dd>Return a string showing the method's documentation <p>@param string name The name of the method. @return string result The documentation for the method name.</p> </dd>
</dl>

<dl> 
<dt><b>methodSignature(name)</b></dt> 
<dd>Return an array describing the method signature in the form [rtype, ptype, ptype...] where rtype is the return data type of the method, and ptypes are the parameter data types that the method accepts in method argument order. <p>@param string name The name of the method. @return array result The result.</p> </dd>
</dl>

<dl> 
<dt><b>multicall(calls)</b></dt> 
<dd>Process an array of calls, and return an array of results. Calls should be structs of the form {'methodName': string, 'params': array}. Each result will either be a single-item array containing the result value, or a struct of the form {'faultCode': int, 'faultString': string}. This is useful when you need to make lots of small calls without lots of round trips. <p>@param array calls An array of call requests @return array result An array of results</p> </dd>
</dl>
 <h2>INDICES AND TABLES</h2> <ul> <li>genindex</li> <li>modindex</li> <li>search</li>
</ul><h2>AUTHOR</h2>
<p>This man page was created by Orestis Ioannou &lt;orestis@oioannou.com&gt; using the official documentation.</p> <h2>COPYRIGHT</h2>
<p>2004-2015, Agendaless Consulting and Contributors</p>
