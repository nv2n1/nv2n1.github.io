---
title: "courierlogger(1)"
name: "courierlogger"
section: "1"
letter: "c"
url: "/docs/linux/man/1-courierlogger/"
description: "courierlogger – Courier syslog wrapper"
---

<p>courierlogger – Courier syslog wrapper</p> <h2>SYNOPSIS</h2>
<pre><code>courierlogger [-name=title] [-facility=subsystem] [-pid=filename] [-user=user] [-group=group] [-droproot] [[[-respawn] [-start] program [argument...]] | [-stop] | [-restart]]</code></pre><h2>DESCRIPTION</h2>
<p><b>courierlogger</b> is a wrapper that captures another process's error messages, and forwards them to the system logging facility, “syslog”.</p>
<p>There are two ways to use courierlogger:</p>

<p>1.Use the shell to pipe another command's standard error, and/or its standard output, to <b>courierlogger</b>'s standard input.</p>

<p>2.Alternatively, <b>courierlogger</b> itself can start another process, and arrange to have its standard error captured.</p>
<p>In either case, each read line of text is sent as a syslog message.</p> <h2>OPTIONS</h2>
<p>-name=<i>title</i></p>
<p>Use <i>title</i> for sending messages to syslog. <i>title</i> should be the application's name.</p>
<p>-facility=<i>subsystem</i></p>
<p>Use <i>subsystem</i> for classifying messages. Your syslog facility uses <i>subsystem</i> to determine which log messages are recorded in which log files. The currently defined subsystems are:</p>
<p>•auth</p>

<p>•authpriv</p>

<p>•console</p>

<p>•cron</p>

<p>•daemon</p>

<p>•ftp</p>

<p>•kern</p>

<p>•lpr</p>

<p>•mail</p>

<p>•news</p>

<p>•security</p>

<p>•user</p>

<p>•uucp</p>

<p>•local0</p>

<p>•local1</p>

<p>•local2</p>

<p>•local3</p>

<p>•local4</p>

<p>•local5</p>

<p>•local6</p>

<p>•local7</p>

<p><br/>
<b>Note</b>
<br/>
Not all of the above facility names are implemented on every system. Check your system's syslog documentation for information on which facility names are allowed, and which log files record the corresponding messages for each facility.</p> <p>-pid=<i>filename</i></p>
<p>Save <b>courierlogger</b>'s process ID in <i>filename</i>. The <i>-pid</i> option is required when <i>-start</i>, <i>-stop</i>, <i>-restart</i> are given. If <i>-pid</i> is given without any of these, <i>-start</i> is assumed.</p>
<p>-start</p>
<p>Run as a daemon. The <b>pid</b> option is required. <b>courierlogger</b> will quietly terminate if another <b>courierlogger</b> process is already running. This is used to make sure that only one instance of program is running at the same time. Specify a different filename with <b>pid</b> to start a second copy of program.</p>
<p>-respawn</p>
<p>Restart program if it terminates. Normally <b>courierlogger</b> itself will terminate when program finishes running. Use <b>respawn</b> to restart it instead.</p>
<p>-restart</p>
<p>Send a SIGHUP signal to the courierlogger process (as determined by examining the contents of the file specified by <b>pid</b>), which will in turn send a SIGHUP to its child program. Does nothing if courierlogger is not running.</p>
<p><br/>
<b>Note</b>
<br/>
program must be originally started with the <b>respawn</b> option if sending it a SIGHUP causes it to terminate.</p>
<p>The same thing may be accomplished by sending SIGHUP to <b>courierlogger</b> itself.</p>
<p>-stop</p>
<p>Send a SIGTERM signal to courierlogger, which in turn forwards it on to program. If program does not terminate in 8 seconds, kill it with SIGKILL.</p>
<p>-user=<i>user</i>, -group=<i>group</i></p>
<p>If running as root, change credentials to the given user and/or group, which may be given as names or numeric ids.</p><p>When running a child program, it is started <i>before</i> privileges are dropped (unless the <b>-droproot</b> option is also given). This gives a means of starting a child as root so it can bind to a privileged port, but still have courierlogger run as a non-root user. For the <b>-stop</b> and <b>-restart</b> options to work, you should configure the child program to drop its privileges to the same userid too.</p> <p>-droproot</p>
<p>Drop root privileges before starting the child process. The <b>-user</b> and <b>-group</b> options specify the non-privileges userid and groupid. Without the <b>-droproot</b> option the child process remains a root process, and only the parent <b>courierlogger</b> process drops root privileges.</p>
<p><i>program</i> [ argument ] ...</p>
<p>If a program is given program will be started as a child process of <b>courierlogger</b>, capturing its standard error. Otherwise, <b>courierlogger</b> reads message from standard input, and automatically terminates when standard input is closed.</p> <h2>SEE ALSO</h2>
<p><b></b><b>couriertcpd</b>(1)[1], your syslog man page.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>couriertcpd</b>(1)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/couriertcpd.html</p>
