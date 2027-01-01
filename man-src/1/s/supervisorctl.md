---
title: "supervisorctl(1)"
name: "supervisorctl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-supervisorctl/"
description: "supervisorctl – supervisorctl Documentation"
---

<p>supervisorctl – supervisorctl Documentation</p>
<p>Supervisor is a client/server system that allows its users to monitor and control a number of processes on UNIX-like operating systems.</p>
<p>It shares some of the same goals of programs like launchd, daemontools, and runit. Unlike some of these programs, it is not meant to be run as a substitute for <b>init</b> as &quot;process id 1&quot;. Instead it is meant to be used to control processes related to a project or a customer, and is meant to start like any other program at boot time.</p> <h2>DOCUMENTATION</h2> <h3>Supervisor Components</h3>
<p><b>supervisorctl</b></p> <p>The command-line client piece of the supervisor is named <b>supervisorctl</b>. It provides a shell-like interface to the features provided by <b>supervisord</b>. From <b>supervisorctl</b>, a user can connect to different <b>supervisord</b> processes, get status on the subprocesses controlled by, stop and start subprocesses of, and get lists of running processes of a <b>supervisord</b>.</p><p>The command-line client talks to the server across a UNIX domain socket or an internet (TCP) socket. The server can assert that the user of a client should present authentication credentials before it allows him to perform commands. The client process typically uses the same configuration file as the server but any configuration file with a <b>[supervisorctl]</b> section in it will work.</p>
<h3>Running Supervisor</h3>
<p>This section makes reference to a <b>BINDIR</b> when explaining how to run the <b>supervisord</b> and <b>supervisorctl</b> commands. This is the &quot;bindir&quot; directory that your Python installation has been configured with. For example, for an installation of Python installed via <b>./configure</b> <b>--prefix=/usr/local/py; make; make install</b>, <b>BINDIR</b> would be <b>/usr/local/py/bin</b>. Python interpreters on different platforms use a different <b>BINDIR</b>. Look at the output of <b>setup.py install</b> if you can't figure out where yours is.</p> <h3><b>supervisorctl</b> Command-Line Options</h3> <dl> 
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
<p>If <b>supervisorctl</b> is invoked in interactive mode against a <b>supervisord</b> that requires authentication, you will be asked for authentication credentials.</p> <h3>Glossary</h3> <dl> 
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
</dl><h2>AUTHOR</h2>
<p>This man page was created by Orestis Ioannou &lt;orestis@oioannou.com&gt; using the official documentation.</p> <h2>COPYRIGHT</h2>
<p>2004-2015, Agendaless Consulting and Contributors</p>
