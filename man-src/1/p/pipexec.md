---
title: "pipexec(1)"
name: "pipexec"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pipexec/"
description: "pipexec – create a directed graph of processes and pipes"
---

<p>pipexec – create a directed graph of processes and pipes</p> <h2>SYNOPSIS</h2>
<pre><code>pipexec [OPTION]... [PROCESS DESCRIPTION]... [PIPE DESCRIPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>pipexec</b> creates an arbitrary network (directed graph) of processes and pipes in between - even cycles are possible. It overcomes the shortcomings of shells that are typically only able to create non cyclic trees.</p>
<p><b>pipexec</b> also monitors all it's child processes and is able to restart the whole network of processes and pipes if one crashes. Therefore <b>pipexec</b> can be used in SYSV-init or systemd configuration to run a network of processes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>print help and version information</dd> 
<dt><b>-l logfd</b></dt> 
<dd>use the given file descriptor for text logging. If a 's' is specified, syslog is used. Example: Specifying '2' means log to stderr.</dd> 
<dt><b>-j logfd</b></dt> 
<dd>use the given file descriptor for json logging. If a 's' is specified, syslog is used. Example: Specifying '2' means log to stderr. As this is meant to be parsed by other programs, this is an official and supported interface which is described in the JSON LOGGING chapter.</dd> 
<dt><b>-p pidfile</b></dt> 
<dd>with <b>pipexec</b> it is possible to handle pipes within SYSV-init scripts. In some environments (e.g. RHEL6, Debian7) the start and stop routines need a pid file. If this option is given, pipexec writes its own pid into the file shortly after start of pipexec.</dd> 
<dt><b>-k</b></dt> 
<dd>if one sub-process (child) gets killed and this options is given, all other sub-processes are also killed. Afterwards all processes are restarted.</dd> 
<dt><b>-s sleep_time</b></dt> 
<dd>the time interval in seconds before a restart. This option makes only sense when also the '-k' option is specified.</dd>
</dl> <h2>BACKGROUND</h2>
<p>Inside a shell it is possible to start processes and redirect the output to other processes.</p>
<p>Example:</p>
<pre>    cat Chap1.txt Chap2.txt | grep bird | wc -l</pre>
<p>Three processes are created: the standard output (file descriptor (fd) 1) of the 'cat' process is connected to the standard input (fd 0) of the 'grep' command, and the standard output of the 'grep' command is connected to the standard input (fd 0) of the 'wc' process.</p>
<p>Please note that the assignment between names and file descriptor number is pure historical and has no technical background.</p>
<p>Example:</p>
<pre>    find / 1&gt; &gt;(grep .txt) 2&gt; &gt;(wc &gt;/tmp/w.log)</pre>
<p>In this more complex example, the fd 1 of the 'find' process is connected to fd 0 of 'grep' and fd 2 is connected to fd 0 of 'wc'.</p>
<p>The limitation using this way of specifying processes and pipes is, that it is not possible to have any cycles. It is impossible to e.g. pass a fd of 'wc' either to 'grep' or to 'find'.</p>
<p><b>pipexec</b> overcomes these limitations. It makes it possible to link any two arbitrary file descriptors in a set of processes.</p> <h2>USAGE</h2>
<p>When building up a network of processes and pipes, there is the need to specify each element separately.</p>
<p>The processes will be the nodes in the network (directed graph), the connections of the file descriptors between to processes are the edges. Each node (process) has a unique name assigned to it. This makes it possible to differentiate between using the same command more than once.</p>
<p>The format of specifying a process is</p>
<pre>    [ NAME /path/to/command arg1 arg2 ... argN ]</pre>
<p>The first parameter 'NAME' must be a unique name. The second parameter must be the full path of the command to execute. Please note that always the full path must be specified, there is no PATH environment variable handling (execv(2) is used internally to span new processes). The following parameters are the parameters passed to the command.</p>
<p>The whole definition must be enclosed in square brackets. The square brackets must be given separately - before and after them must be a space.</p>
<p>The format of specifying a pipe between processes is</p>
<pre>    {NAME_1:FD1&gt;NAME_2:FD2}</pre>
<p>Example</p>
<pre>    {LS:1&gt;GREP:0}</pre>
<p>The names are the names of the processes, the numbers are the number of the file descriptor that should be used to build the pipe in between. When using pipexec from a shell (like bash) there is the need to escape the brackets or use quotation marks.</p> <h2>JSON LOGGING</h2>
<p><b>pipexec</b> can log in JSON format. This is an official supported interface which is defined in this chapter. This can be seen as stable as no changes will be made during small version upgrades. Of course additions will be made also within minor upgrades, but this should be fine because of the underlaying JSON format.</p>
<p>Each JSON log object (e.g. line) will be in a separate line.</p>
<p>The following keys are always present:</p>
<dl> 
<dt><b>timestamp</b></dt> 
<dd>The timestamp is the time(0) (seconds since epoch) when the log in generated.</dd> 
<dt><b>pipexec_pid</b></dt> 
<dd>The pid of the pipexec process.</dd> 
<dt><b>id</b></dt> 
<dd>An id that specifies defined log objects.</dd> 
<dt><b>type</b></dt> 
<dd>An indicator in which internal module this log was generated.</dd> 
<dt><b>serverity</b></dt> 
<dd>One of debug, info, warning, error.</dd> 
<dt><b>message</b></dt> 
<dd>A short message describing the event.</dd>
</dl>
<p>Depending on the id there might be additional fields which are described in the next section.</p>
<dl> 
<dt><b>id = 0</b></dt> 
<dd>id of 0 is a special case: this is used for internal logs only. The logs are not documented and may change at any time. The information can be used to get an idea what currently happens in pipexec.</dd> 
<dt><b>id = 1</b></dt> 
<dd>This gives information about the process ids (pids) of the commands. The field <b>command</b> contains the command (i.e. the part in the command before the colon. The field <b>command_pid</b> contains the pid of the command.</dd> 
<dt><b>id = 2</b></dt> 
<dd>This log message is emitted when a child (command) exits. It contains some information about the exit status and termination reason of the command. The field <b>command_pid</b> contains the pid of the command which just terminated. The field <b>status</b> is the value which is set by <b><a href="/docs/linux/man/2-waitpid/">waitpid</a>(2)</b>. <b>normal_exit</b>, <b>child_status</b> and <b>child_signaled</b> are <b>WIFEXITED</b>, <b>WEXITSTATUS</b> and <b>WIFSIGNALED</b> of the status respectively.</dd>
</dl> <h2>RETURN</h2>
<p>pipexec returns 1 if any of the child processes fails else 0 is returned.</p> <h2>EXAMPLES</h2>
<p>The shell command</p>
<pre>    cat Chap1.txt Chap2.txt | grep bird | wc -l</pre>
<p>is equivalent to</p>
<pre>    pipexec [ CAT /bin/cat Chap1.txt Chap2.txt ] \
      [ GREP /usr/bin/grep bird ] [ WC /usr/bin/wc -l ] \
      &quot;{CAT:1&gt;GREP:0}&quot; &quot;{GREP:1&gt;WC:0}&quot;</pre>
<p>The pipexec equivalent is longer and more complex in this example. But pipexec can build cycles that are impossible within a shell:</p>
<pre>    pipexec [ A /bin/cmd1 ] [ B /bin/cmd2 ] &quot;{A:1&gt;B:0}&quot; &quot;{B:1&gt;A:0}&quot;</pre>
<p>When using json log, you get output like:</p>
<pre>{&quot;timestamp&quot;:1655706460,&quot;pipexec_pid&quot;:42850,&quot;id&quot;:1,&quot;type&quot;:&quot;exec&quot;,&quot;serverity&quot;:&quot;info&quot;,&quot;message&quot;:&quot;New child forked&quot;,&quot;command&quot;:&quot;A&quot;,&quot;command_pid&quot;:&quot;42851&quot;}
{&quot;timestamp&quot;:1655706886,&quot;pipexec_pid&quot;:42869,&quot;id&quot;:2,&quot;type&quot;:&quot;tracing&quot;,&quot;serverity&quot;:&quot;info&quot;,&quot;message&quot;:&quot;child exit&quot;,&quot;command_pid&quot;:&quot;42870&quot;,&quot;status&quot;:&quot;1&quot;,&quot;normal_exit&quot;:&quot;1&quot;,&quot;child_status&quot;:&quot;1&quot;,&quot;child_signaled&quot;:&quot;0&quot;}</pre>
<p>For more examples see the ptee(1) and peet(1) man pages.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bash/">bash</a>(1),</b> <b>ptee(1),</b> <b>peet(1),</b> <b>execv(2)</b></p> <h2>AUTHOR</h2>
<p>Written by Andreas Florath (andreas@florath.net)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2015,2022 by Andreas Florath (andreas@florath.net). License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl.html&gt;.</p>
