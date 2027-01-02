---
title: "tlog-rec(8)"
name: "tlog-rec"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tlog-rec/"
description: "tlog-rec – record terminal I/O of a program or a user shell"
---

<p>tlog-rec – record terminal I/O of a program or a user shell</p>
 <h2>SYNOPSIS</h2>
<pre><code>tlog-rec [OPTION...] [CMD_FILE [CMD_ARG...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>Tlog-rec</b> is a terminal I/O logging program. It starts a program under a pseudo-TTY, connects it to the actual terminal and logs whatever passes between them including user input, program output, and terminal window size changes.</p>
<p>CMD_FILE argument specifies the program to run and record. If CMD_FILE contains a slash (/) character, then it is assumed to contain a path to the program to run. Otherwise a program file with CMD_FILE name is searched for in directories specified with the PATH environment variable. If this variable is not set, then the current directory is searched, followed by the system-default directories output by &quot;getconf CS_PATH&quot;, which is usually &quot;/bin:/usr/bin&quot;.</p>
<p>CMD_ARG arguments are used as arguments to the program to run and record.</p>
<p>If no non-option arguments are specified, then tlog-rec starts and records a user shell specified with the SHELL environment variable, or if that is not set, it starts the shell specified in the NSS database for the user tlog-rec runs as.</p>
<p><b>Tlog-rec</b> loads its parameters first from the system-wide configuration file /etc/tlog/tlog-rec.conf, then from the file pointed at by TLOG_REC_CONF_FILE environment variable (if set), then from the contents of the TLOG_REC_CONF_TEXT environment variable (if set), and then from command-line options. Parameters from each of these sources override the previous one in turn.</p>
 <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Output a command-line usage message and exit.    </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Output version information and exit.    </dd> 
<dt><b>--configuration</b></dt> 
<dd>Output program configuration in JSON and exit.    </dd> 
<dt><b>--latency=SECONDS</b></dt> 
<dd>Cache captured data SECONDS seconds before logging. <p>SECONDS is the number of seconds to cache captured data for before logging. The encoded data which does not reach payload size stays in memory and is not logged until this number of seconds elapses.</p> <p>Value minimum: 1</p> </dd> 
<dt><b>--payload=BYTES</b></dt> 
<dd>Limit encoded data to BYTES bytes. <p>BYTES is the maximum encoded data (payload) size per message, bytes. As soon as payload exceeds this number of bytes, it is formatted into a message and logged.</p> <p>Value minimum: 32</p> </dd> 
<dt><b>-w, --writer=STRING</b></dt> 
<dd>Use STRING log writer (journal/syslog/file, default file). <p>STRING is the type of &quot;log writer&quot; to use for logging. The writer needs to be configured using its dedicated parameters.</p> <p>Value should be one of: &quot;journal&quot;, &quot;syslog&quot;, &quot;file&quot;</p> </dd> 
<dt><b>--semaphore=FILE</b></dt> 
<dd>Write &quot;READY&quot; to FILE when recording is setup. <p>FILE is a path to a &quot;semaphore&quot; file to write string &quot;READY&quot; to, when the recording setup is done, and I/O can be passed to and from the recorded program.</p>  </dd>
</dl> <h3>Logged data set options</h3>
<dl> 
<dt><b>--log-input[=BOOL]</b></dt> 
<dd>Enable/disable logging user input. <p>If specified as true, user input is logged.</p>  </dd> 
<dt><b>--log-output[=BOOL]</b></dt> 
<dd>Enable/disable logging program output. <p>If specified as true, terminal output is logged.</p>  </dd> 
<dt><b>--log-window[=BOOL]</b></dt> 
<dd>Enable/disable logging terminal window size changes. <p>If specified as true, terminal window size changes are logged.</p>  </dd>
</dl> <h3>Logging limit options</h3>
<dl> 
<dt><b>--limit-rate=NUMBER</b></dt> 
<dd>Set logging rate limit to NUMBER of message bytes/sec. <p>NUMBER is the maximum rate messages could be logged at, bytes/sec.</p> <p>Value minimum: 0</p> </dd> 
<dt><b>--limit-burst=NUMBER</b></dt> 
<dd>Set logging burst limit to NUMBER of message bytes. <p>NUMBER is the number of bytes by which logged messages are allowed to exceed the rate limit momentarily, i.e. &quot;burstiness&quot;.</p> <p>Value minimum: 0</p> </dd> 
<dt><b>--limit-action=STRING</b></dt> 
<dd>Perform STRING action above limits (pass/delay/drop). <p>STRING is the logging limit action. If set to &quot;pass&quot; no logging limits will be applied. If set to &quot;delay&quot;, logging will be throttled. If set to &quot;drop&quot;, messages exceeding limits will be dropped.</p> <p>Value should be one of: &quot;pass&quot;, &quot;delay&quot;, &quot;drop&quot;</p> </dd>
</dl> <h3>File writer options</h3>
<dl> 
<dt><b>-o, --file-path=FILE</b></dt> 
<dd>Log to FILE file. <p>FILE is the &quot;file&quot; writer log file path.</p>  </dd>
</dl> <h3>Syslog writer options</h3>
<dl> 
<dt><b>--syslog-facility=STRING</b></dt> 
<dd>Log with STRING syslog facility. <p>STRING is the syslog facility &quot;syslog&quot; writer should use for messages.</p> <p>Value should be one of: &quot;auth&quot;, &quot;authpriv&quot;, &quot;cron&quot;, &quot;daemon&quot;, &quot;ftp&quot;, &quot;kern&quot;, &quot;local0&quot;, &quot;local1&quot;, &quot;local2&quot;, &quot;local3&quot;, &quot;local4&quot;, &quot;local5&quot;, &quot;local6&quot;, &quot;local7&quot;, &quot;lpr&quot;, &quot;mail&quot;, &quot;news&quot;, &quot;syslog&quot;, &quot;user&quot;, &quot;uucp&quot;</p> </dd> 
<dt><b>--syslog-priority=STRING</b></dt> 
<dd>Log with STRING syslog priority. <p>STRING is the syslog priority &quot;syslog&quot; writer should use for messages.</p> <p>Value should be one of: &quot;emerg&quot;, &quot;alert&quot;, &quot;crit&quot;, &quot;err&quot;, &quot;warning&quot;, &quot;notice&quot;, &quot;info&quot;, &quot;debug&quot;</p> </dd>
</dl> <h3>Journal writer options</h3>
<dl> 
<dt><b>--journal-priority=STRING</b></dt> 
<dd>Log with STRING syslog-style priority. <p>STRING is the syslog-style priority &quot;journal&quot; writer should use for messages.</p> <p>Value should be one of: &quot;emerg&quot;, &quot;alert&quot;, &quot;crit&quot;, &quot;err&quot;, &quot;warning&quot;, &quot;notice&quot;, &quot;info&quot;, &quot;debug&quot;</p> </dd> 
<dt><b>--journal-augment[=BOOL]</b></dt> 
<dd>Enable/disable adding extra journal fields. <p>If specified as true, the &quot;journal&quot; writer copies the following JSON fields to Journal fields: user -&gt; TLOG_USER, session -&gt; TLOG_SESSION, rec -&gt; TLOG_REC, and id -&gt; TLOG_ID.</p>    </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>TLOG_REC_CONF_FILE</dt> 
<dd>Specifies the location of a configuration file to be read. The configuration parameters in this file override the ones in the system-wide configuration file /etc/tlog/tlog-rec.conf.  </dd> 
<dt>TLOG_REC_CONF_TEXT</dt> 
<dd>Specifies the configuration text to be read. The configuration parameters in this variable override the ones in the file specified with TLOG_REC_CONF_FILE.  </dd> 
<dt>SHELL</dt> 
<dd>Specifies the shell to run, if no positional arguments are found on the command line.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/tlog/tlog-rec.conf</dt> 
<dd>The system-wide configuration file  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Record a vim session to a file:</dt> 
<dd><b>tlog-rec -o vim.log vim</b>  </dd> 
<dt>Record user input only:</dt> 
<dd><b>tlog-rec --log-input=on --log-output=off --log-window=off</b>  </dd> 
<dt>Record with minimal latency:</dt> 
<dd><b>tlog-rec --latency=1</b>  </dd>
</dl> <h2>SEE ALSO</h2>
<p>tlog-rec.conf(5), tlog-rec-session(8), tlog-play(8)</p>
 <h2>AUTHOR</h2>
<p>Nikolai Kondrashov &lt;spbnick@gmail.com&gt;</p>
