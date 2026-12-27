---
title: "run_erl(1)"
name: "run_erl"
section: "1"
letter: "r"
url: "/docs/linux/man/1-run_erl/"
description: "run_erl – Redirect Erlang input and output streams on Unix systems"
---

<p>run_erl – Redirect Erlang input and output streams on Unix systems</p> <h2>DESCRIPTION</h2>
<p>The <i>run_erl</i> program is specific to Unix systems. This program redirects the standard input and standard output streams so that all output can be logged. It also lets the program <i>to_erl</i> connect to the Erlang console, making it possible to monitor and debug an embedded system remotely.</p>

<p>For more information about the use, see the Embedded System User's Guide in System Documentation.</p>

<dl> 
 
<dd> <pre>run_erl [-daemon] pipe_dir/ log_dir &quot;exec command arg1 arg2 ...&quot;
    </pre>  </dd>
</dl>
<p>Arguments:</p>
<p>-daemon</p>
<p>This option is highly recommended. It makes <i>run_erl</i> run in the background completely detached from any controlling terminal and the command returns to the caller immediately. Without this option, <i>run_erl</i> must be started using several tricks in the shell to detach it completely from the terminal in use when starting it. The option must be the first argument to <i>run_erl</i> on the command line.</p> <p>pipe_dir</p>
<p>The named pipe, usually <i>/tmp/</i>. It must be suffixed by a <i>/</i> (slash), that is, <i>/tmp/epipes/</i>, not <i>/tmp/epipes</i>.</p> <p>log_dir</p>
<p>The log files, that is:</p>

<p>•One log file, <i>run_erl.log</i>, which logs progress and warnings from the <i>run_erl</i> program itself.</p> 

<p>•Up to five log files at maximum 100 KB each with the content of the standard streams from and to the command. (Both the number of logs and sizes can be changed by environment variables, see section Environment Variables below.)</p>
<p>When the logs are full, <i>run_erl</i> deletes and reuses the oldest log file.</p>
 
 <p>&quot;exec command arg1 arg2 ...&quot;</p>
<p>A space-separated string specifying the program to be executed. The second field is typically a command name such as <i>erl</i>.</p>  <h3>Notes concerning the Log Files</h3>
<p>While running, <i>run_erl</i> sends all output, uninterpreted, to a log file. The file is named <i>erlang.log.N</i>, where <i>N</i> is an integer. When the log is &quot;full&quot; (default log size is 100 KB), <i>run_erl</i> starts to log in file <i>erlang.log.(N+1)</i>, until <i>N</i> reaches a certain number (default 5), whereupon <i>N</i> starts at 1 again and the oldest files start getting overwritten.</p>

<p>If no output comes from the Erlang shell, but the Erlang machine still seems to be alive, an &quot;ALIVE&quot; message is written to the log; it is a time stamp and is written, by default, after 15 minutes of inactivity. Also, if output from Erlang is logged, but more than 5 minutes (default) has passed since last time we got anything from Erlang, a time stamp is written in the log. The &quot;ALIVE&quot; messages look as follows:</p>

<dl> 
 
<dd> <pre>===== ALIVE &lt;date-time-string&gt;
    </pre>  </dd>
</dl>
<p>The other time stamps look as follows:</p>

<dl> 
 
<dd> <pre>===== &lt;date-time-string&gt;
    </pre>  </dd>
</dl>
<p><i>date-time-string</i> is the date and time the message is written, default in local time (can be changed to UTC if needed). It is formatted with the ANSI-C function <i>strftime</i> using the format string <i>%a %b %e %T %Z %Y</i>, which produces messages like <i>===== ALIVE Thu May 15 10:13:36 MEST 2003</i>; this can be changed, see the next section.</p>
 <h3>Environment Variables</h3>
<p>The following environment variables are recognized by <i>run_erl</i> and change the logging behavior. For more information, see the previous section.</p>
<p>RUN_ERL_LOG_ALIVE_MINUTES</p>
<p>How long to wait for output (in minutes) before writing an &quot;ALIVE&quot; message to the log. Defaults to 15, minimum is 1.</p>
 <p>RUN_ERL_LOG_ACTIVITY_MINUTES</p>
<p>How long Erlang needs to be inactive before output is preceded with a time stamp. Defaults to <i>RUN_ERL_LOG_ALIVE_MINUTES div 3</i>, minimum is 1.</p> <p>RUN_ERL_LOG_ALIVE_FORMAT</p>
<p>Specifies another format string to be used in the <i>strftime</i> C library call. That is, specifying this to <i>&quot;%e-%b-%Y, %T %Z&quot;</i> gives log messages with time stamps like <i>15-May-2003, 10:23:04 MET</i>. For more information, see the documentation for the C library function <i>strftime</i>. Defaults to <i>&quot;%a %b %e %T %Z %Y&quot;</i>.</p> <p>RUN_ERL_LOG_ALIVE_IN_UTC</p>
<p>If set to anything else than <i>0</i>, it makes all times displayed by <i>run_erl</i> to be in UTC (GMT, CET, MET, without Daylight Saving Time), rather than in local time. This does not affect data coming from Erlang, only the logs output directly by <i>run_erl</i>. Application SASL can be modified accordingly by setting the Erlang application variable <i>utc_log</i> to <i>true</i>.</p> <p>RUN_ERL_LOG_GENERATIONS</p>
<p>Controls the number of log files written before older files are reused. Defaults to 5, minimum is 2, maximum is 1000.</p>
<p>Note that, as a way to indicate the newest file, <i>run_erl</i> will delete the oldest log file to maintain a &quot;hole&quot; in the file sequences. For example, if log files #1, #2, #4 and #5 exists, that means #2 is the latest and #4 is the oldest. You will therefore at most get one less log file than the value set by <i>RUN_ERL_LOG_GENERATIONS</i>.</p>

 <p>RUN_ERL_LOG_MAXSIZE</p>
<p>The size, in bytes, of a log file before switching to a new log file. Defaults to 100000, minimum is 1000, maximum is about 2^30.</p>
 <p>RUN_ERL_DISABLE_FLOWCNTRL</p>
<p>If defined, disables input and output flow control for the pty opend by <i>run_erl</i>. Useful if you want to remove any risk of accidentally blocking the flow control by using Ctrl-S (instead of Ctrl-D to detach), which can result in blocking of the entire Beam process, and in the case of running heart as supervisor even the heart process becomes blocked when writing log message to terminal, leaving the heart process unable to do its work.</p>  <h3>See Also</h3>
<p><i>start_embedded(1)</i>, <i>start_erl(1)</i></p>
