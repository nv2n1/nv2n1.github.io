---
title: "tlog-rec-session(8)"
name: "tlog-rec-session"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tlog-rec-session/"
description: "tlog-rec-session – start a shell and log terminal I/O"
---

<p>tlog-rec-session – start a shell and log terminal I/O</p>
 <h2>SYNOPSIS</h2>
<pre><code>tlog-rec-session [OPTION...] [CMD_FILE [CMD_ARG...]]
tlog-rec-session -c [OPTION...] CMD_STRING [CMD_NAME [CMD_ARG...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>Tlog-rec-session</b> is a terminal session I/O logging program, intended for use as the login shell for a user. The actual user shell to start is retrieved from configuration or environment. Tlog-rec-session starts the actual shell under a pseudo-TTY, connects it to the actual terminal and logs whatever passes between them including user input, program output, and terminal window size changes.</p>
<p>Tlog-rec-session will not start recording if another process with the same audit session ID (as seen in /proc/PID/sessionid) is already being recorded. Instead, it will simply start the shell.</p>
<p>If no &quot;-c&quot; option is specified, then the first non-option argument CMD_FILE specifies the location of a shell script the shell should read and the following arguments (CMD_ARG) specify its arguments.</p>
<p>If the &quot;-c&quot; option is specified, then a non-option argument CMD_STRING is required and should contain shell commands to execute, the following arguments can specify first the script name (CMD_NAME, i.e. argv[0]) and then its arguments (CMD_ARG).</p>
<p>If no non-option arguments are encountered, or the &quot;-i&quot; option is specified then the shell is started interactively.</p>
<p>If tlog-rec-session is invoked under a name beginning with a dash (i.e. argv[0] beginning with '-'), then the executed shell name is also prepended with a dash. This passes the &quot;login shell&quot; status to the recorded shell and is equivalent to using the &quot;-l&quot; option.</p>
<p>If tlog-rec-session is invoked under a name containing &quot;-shell-&quot;, then the rest of the name after that string is considered an encoded absolute path to the shell to execute for the recorded session. The path is expected to be encoded by replacing all forward slashes '/' with dashes '-' and any characters to be preserved as is prepended with a backslash '\'. E.g. to have tlog-rec-session execute /bin/dash as the shell, invoke it with the name &quot;tlog-rec-session-shell-bin-dash&quot;.</p>
<p>This is normally done by making a symlink with that name pointing to tlog-rec-session, and then executing the link. Such links can be assigned to users as their shells to have specific shells started under recording for specific users.</p>
<p><b>Tlog-rec-session</b> loads its parameters first from the system-wide configuration file /etc/tlog/tlog-rec-session.conf, then from the file pointed at by TLOG_REC_SESSION_CONF_FILE environment variable (if set), then from the contents of the TLOG_REC_SESSION_CONF_TEXT environment variable (if set), and then from command-line options. Parameters from each of these sources override the previous one in turn.</p>
 <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Output a command-line usage message and exit.    </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Output version information and exit.    </dd> 
<dt><b>--configuration</b></dt> 
<dd>Output program configuration in JSON and exit.    </dd> 
<dt><b>-l, --login</b></dt> 
<dd>Make the shell a login shell. <p>If specified, the shell is signalled to act as a login shell. This is done by prepending argv[0] of the shell with a dash character.</p>  </dd> 
<dt><b>-i, --interactive</b></dt> 
<dd>Make the shell an interactive shell. <p>If specified, tlog-rec-session passes the -i option to the shell.</p>  </dd> 
<dt><b>-c, --command</b></dt> 
<dd>Execute shell commands. <p>If specified, tlog-rec-session passes the -c option to the shell, followed by all the positional arguments, which specify the shell commands to execute along with command name and its arguments.</p>    </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>TLOG_REC_SESSION_CONF_FILE</dt> 
<dd>Specifies the location of a configuration file to be read. The configuration parameters in this file override the ones in the system-wide configuration file /etc/tlog/tlog-rec-session.conf.  </dd> 
<dt>TLOG_REC_SESSION_CONF_TEXT</dt> 
<dd>Specifies the configuration text to be read. The configuration parameters in this variable override the ones in the file specified with TLOG_REC_SESSION_CONF_FILE.  </dd> 
<dt>TLOG_REC_SESSION_SHELL</dt> 
<dd>Specifies the shell to spawn. Overrides configuration specified with TLOG_REC_SESSION_CONF_TEXT. Can be overridden by invoking tlog-rec-session under a special name (see above).  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/tlog/tlog-rec-session.conf</dt> 
<dd>The system-wide configuration file  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Start recording a login shell:</dt> 
<dd><b>tlog-rec-session -l</b>  </dd> 
<dt>Ask the recorded shell to execute a command:</dt> 
<dd><b>tlog-rec-session -c whoami</b>  </dd>
</dl> <h2>SEE ALSO</h2>
<p>tlog-rec-session.conf(5), tlog-rec(8), tlog-play(8)</p>
 <h2>AUTHOR</h2>
<p>Nikolai Kondrashov &lt;spbnick@gmail.com&gt;</p>
