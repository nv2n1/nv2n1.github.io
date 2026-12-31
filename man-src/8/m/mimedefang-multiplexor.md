---
title: "mimedefang-multiplexor(8)"
name: "mimedefang-multiplexor"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mimedefang-multiplexor/"
description: "mimedefang-multiplexor – Process pool controller for mail filters."
---

<p>mimedefang-multiplexor – Process pool controller for mail filters.</p> <h2>SYNOPSIS</h2>
<pre><code>mimedefang-multiplexor [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mimedefang-multiplexor</b> manages a pool of Perl processes for scanning e-mail. It is designed to work in conjunction with <b><a href="/docs/linux/man/8-mimedefang/">mimedefang</a></b>(8) and <b><a href="/docs/linux/man/8-mimedefang-pl/">mimedefang.pl</a></b>(8).</p>
<p><b>mimedefang-multiplexor</b> opens a UNIX-domain socket and listens for requests for work from <b>mimedefang</b>. As requests come in, <b>mimedefang-multiplexor</b> creates Perl processes as needed to scan mail. The Perl processes are not killed when scanning is completed, but continue to run in a loop. Perl processes are re-used for subsequent e-mail messages. This eliminates the large overhead of starting a new Perl process for each incoming message.</p>
<p>To avoid memory leaks, the Perl processes are killed after they have handled some number of scans.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-U <i>user</i></b></dt> 
<dd>Runs the multiplexor as <i>user</i> rather than <i>root</i>. This option is mandatory, and must match the <b>-U</b> option supplied to <b>mimedefang</b>.  </dd> 
<dt><b>-m <i>minWorkers</i></b></dt> 
<dd>The minimum number of Perl processes to keep running at all times. The default is zero.  </dd> 
<dt><b>-x <i>maxWorkers</i></b></dt> 
<dd>The maximum number of Perl processes to run simultaneously. If a request comes in and all processes are busy, a temporary failure is signalled to the SMTP peer. The default is 2.  </dd> 
<dt><b>-r <i>maxRequests</i></b></dt> 
<dd>The maximum number of requests a given process handles before it is killed and a replacement started. The default is 500.  </dd> 
<dt><b>-i <i>idleTime</i></b></dt> 
<dd>The idle time in seconds after which to kill of excess Perl processes. That is, if the process is idle for longer than this time, and there are more than <i>minWorkers</i> running, the process is killed. Note that this is implemented as a timer which ticks every <i>idleTime</i> seconds; therefore, processes may be idle for up to twice this time before they are killed. The default for <i>idleTime</i> is 300 seconds.  </dd> 
<dt><b>-V <i>maxLifetime</i></b></dt> 
<dd>The maximum lifetime in seconds of a worker before it is killed and a replacement started. The default is -1, which signifies no maximum lifetime. Note that the lifetime check is done only when a worker becomes idle after a request, or every time the idle-timeout check is made. On a very quiet system, workers may live for longer than <i>maxLifetime</i> by as much as <i>idleTime</i>. Note also that the lifetime is measured not from when the worker started running, but from when it was assigned its very first request. A completely-idle worker that has never processed any requests will not be terminated by the <i>maxLifetime</i> setting.  </dd> 
<dt><b>-b <i>busyTime</i></b></dt> 
<dd>The longest a Perl process is allowed to spend scanning an e-mail before it is declared hung up and killed. The default is 120 seconds.  </dd> 
<dt><b>-Z</b></dt> 
<dd>This option specifies that the multiplexor should accept and process &quot;status updates&quot; from busy workers. Note that this consumes one extra file descriptor per worker, plus a small amount of CPU time per status update.  </dd> 
<dt><b>-c <i>cmdTime</i></b></dt> 
<dd>The timeout for communication between <b>mimedefang-multiplexor</b> and <b>mimedefang</b>, or between <b>mimedefang-multiplexor</b> and a Perl scanning process. The default is 10 seconds. This timeout should be kept quite short.  </dd> 
<dt><b>-w <i>waitTime</i></b></dt> 
<dd>When <b>mimedefang-multiplexor</b> starts the initial workers, or needs to bring the number of running workers up to the number defined by the <b>-m</b> option, it does not start all the workers at once, because this could overload your server. Instead, it starts one worker every <i>waitTime</i> seconds. The default value for <i>waitTime</i> is 3.  </dd> 
<dt><b>-W <i>waitTime</i></b></dt> 
<dd>If you use this option, <b>mimedefang-multiplexor</b> will <i>never</i> activate a worker until <i>waitTime</i> seconds have elapsed since the last worker activation. This could result in mail being tempfailed if worker activations do not keep pace with incoming mail. However, it may be preferable to tempfail mail rather than allow the load on your server to spike up too quickly. The default value for this option is 0, meaning that <b>mimedefang-multiplexor</b> will start workers as quickly as necessary to keep up with incoming mail.  </dd> 
<dt><b>-z <i>spooldir</i></b></dt> 
<dd>Set the spool directory to <i>spooldir</i>. If this option is omitted, the spool directory defaults to /var/spool/MIMEDefang.  </dd> 
<dt><b>-s <i>pathName</i></b></dt> 
<dd>The UNIX-domain socket on which <b>mimedefang-multiplexor</b> listens for requests. This should be specified as an absolute pathname. If this option is not supplied, it defaults to mimedefang-multiplexor.sock under the spool directory.  </dd> 
<dt><b>-a <i>socket</i></b></dt> 
<dd>A socket for listening for requests. This is similar to the <b>-s</b> socket, except that a restricted set of requests are processed. On this socket, the multiplexor will only process requests asking for status; it will not accept any commands to do scanning or that would consume a worker. See the SOCKET SPECIFICATION section for the format of <i>socket</i>.  </dd> 
<dt><b>-p <i>fileName</i></b></dt> 
<dd>Causes <b>mimedefang-multiplexor</b> to write its process-ID (after becoming a daemon) to the specified file. The file will be owned by root.  </dd> 
<dt><b>-o <i>fileName</i></b></dt> 
<dd>Causes mimedefang-multiplexor to use <i>fileName</i> as a lock file to avoid multiple instances from running. If you supply <b>-p</b> but not <b>-o</b>, then mimedefang-multiplexor constructs a lock file by appending &quot;.lock&quot; to the pid file. However, this is less secure than having a root-owned pid file in a root-owned directory and a lock file writable by the user named by the <b>-U</b> option. (The lock file must be writable by the <b>-U</b> user.)  </dd> 
<dt><b>-f <i>filter_path</i></b></dt> 
<dd>Normally, <b>mimedefang-multiplexor</b> executes a Perl filter script called <b>mimedefang.pl</b> to scan the e-mail. However, you can have it execute any program you like by specifying the full path to the program with the <b>-f</b> option. This program must obey the protocol documented in <b><a href="/docs/linux/man/7-mimedefang-protocol/">mimedefang-protocol</a></b>(7); see that manual page for details. <p>Note that the <b>-f</b> option does <i>not</i> specify the &quot;filter&quot; to use with <b>mimedefang.pl</b>; instead, it specifies the program for <b>mimedefang-multiplexor</b> to execute. You almost certainly should <i>not</i> use this option unless you wish to replace <b>mimedefang.pl</b> with your own program.</p>  </dd> 
<dt><b>-F <i>rules_path</i></b></dt> 
<dd>Specifies the path to the filter rules. By default, <b>/etc/mimedefang-filter</b> is used. If you use the <b>-F</b> option, its value is passed to the underlying Perl filter program using <b>-f</b>.  </dd> 
<dt><b>-l</b></dt> 
<dd>Log certain events, including the output of the Perl workers' standard-error, using syslog. Normally, the multiplexor does not log much information.  </dd> 
<dt><b>-d</b></dt> 
<dd>Write debugging information about event-handling code in /var/log/mimedefang-event-debug.log. This is only of use to people debugging <b>mimedefang-multiplexor</b>.  </dd> 
<dt><b>-R <i>kbytes</i></b></dt> 
<dd>Limits the resident-set size of the worker filter processes to <i>kbytes</i> kilobytes. This limit is not supported on all operating systems; it is known to work on Linux.  </dd> 
<dt><b>-M <i>kbytes</i></b></dt> 
<dd>Limits the total memory space of worker filter processes to <i>kbytes</i> kilobytes. This limit is supported on all operating systems which support the <a href="/docs/linux/man/2-setrlimit/">setrlimit</a>(2) system call. This should include most modern UNIX systems. <p>We recommend that you monitor your worker filter processes and get a feel for how much memory they use. You should then limit the memory to two or three times the worst-case that you have observed. This can help mitigate denial-of-service attacks which use complicated MIME messages to force <b>mimedefang.pl</b> to consume lots of memory.</p>  </dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><b>-t <i>filename</i></b></dt> 
<dd>Log statistical information to <i>filename</i>. See the section STATISTICS for more information.  </dd> 
<dt><b>-T</b></dt> 
<dd>Log statistical information using <b><a href="/docs/linux/man/2-syslog/">syslog</a></b>(2). You may use any <b>-t</b> and <b>-T</b> together, in which case statistical information is logged in a file and using <b>syslog</b>.  </dd> 
<dt><b>-u</b></dt> 
<dd>Flush the statistics file after every write. Normally, <b>mimedefang-multiplexor</b> does not flush the file; this is the best choice for minimizing disk I/O on a busy mail server. However, if you wish to watch statistics entries in real-time, you should enable flushing.  </dd> 
<dt><b>-D</b></dt> 
<dd>Do not fork into the background and become a daemon. Instead, stay in the foreground. Useful mainly for debugging or if you have a supervisory process managing <b>mimedefang-multiplexor</b>.  </dd> 
<dt><b>-q <i>queue_size</i></b></dt> 
<dd>Normally, if all workers are busy and <b>mimedefang-multiplexor</b> receives another request, it fails it with the error &quot;No free workers.&quot; However, if you use the <b>-q</b> option, then up to <i>queue_size</i> requests will be queued. As soon as a worker becomes free, the queued requests will be handed off in FIFO order. If the queue is full and another request comes in, then the request is failed with &quot;No free workers&quot;.  </dd> 
<dt><b>-Q <i>queue_timeout</i></b></dt> 
<dd>Queued requests should not stay on the queue indefinitely. If a queued request cannot be processed within <i>queue_timeout</i> (default 30) seconds of being placed on the queue, it is failed with a &quot;Queued request timed out&quot; message. See the section &quot;QUEUEING REQUESTS&quot; for more discussion.  </dd> 
<dt><b>-O <i>sock</i></b></dt> 
<dd>Listen on a <i>notification socket</i> for connections from <i>listeners</i>. <b>mimedefang-multiplexor</b> can inform external programs of state changes by sending messages over a notification socket. The external programs connect to this socket and then listen for notifications. See the section SOCKET SPECIFICATION for the format of <i>sock</i>. <p>See the <b><a href="/docs/linux/man/7-mimedefang-notify/">mimedefang-notify</a></b>(7) man page for details of the notification protocol.</p>  </dd> 
<dt><b>-N <i>map_sock</i></b></dt> 
<dd>Listen on a <i>map socket</i> for Sendmail SOCKETMAP connections. As of Sendmail 8.13, you can define a Sendmail map type that talks to a daemon over a socket. <b>mimedefang-multiplexor</b> implements that protocol; consult the <b><a href="/docs/linux/man/5-mimedefang-filter/">mimedefang-filter</a></b>(5) man page for detils (see the SOCKET MAPS section). <p>See the section SOCKET SPECIFICATION for the format of <i>map_sock</i>.</p>    </dd> 
<dt><b>-I <i>backlog</i></b></dt> 
<dd>When <b>mimedefang-multiplexor</b> creates a listening socket, it calculates the &quot;backlog&quot; argument to <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2) based on the maximum number of workers. However, you can explicitly set this backlog with the <b>-I</b> option. Setting the backlog to a high value (around 30-50) may help on a very busy server. If you see mail log messages saying &quot;MXCommand: socket: Connection refused&quot; during busy periods, then that's an indication you need a higher listen backlog.  </dd> 
<dt><b>-L <i>interval</i></b></dt> 
<dd>Log the worker status every <i>interval</i> seconds. This logs a line using syslog; the line looks like this:  </dd> 
<dt>Worker status: Stopped=s Idle=i Busy=b Killed=k Queued=q Msgs=m Activations=a</dt> 
<dd>  <p>Here, &quot;Stopped&quot; is the number of non-running workers, &quot;Idle&quot; is the number of idle workers, &quot;Busy&quot; is the number of busy workers, &quot;Killed&quot; is the number of killed workers yet to be reaped, &quot;Queued&quot; is the number of queued requests, &quot;Msgs&quot; is the total number of messages processed since the multiplexor began running, and &quot;Activations&quot; is the number of times a Perl process has been started since the multiplexor began running.</p> <p>If you supply an <i>interval</i> of 0 (which is the default), no periodic status logging is performed. If you supply an <i>interval</i> of less than 5 seconds, it is silently reset to 5 seconds.</p>  </dd> 
<dt><b>-S </b><i>facility</i></dt> 
<dd>Specifies the syslog facility for log messages. The default is <i>mail</i>. See <b><a href="/docs/linux/man/3-openlog/">openlog</a></b>(3) for a list of valid facilities. You can use either the short name (&quot;mail&quot;) or long name (&quot;LOG_MAIL&quot;) for the facility name.  </dd> 
<dt><b>-E</b></dt> 
<dd>Specifies that the multiplexor should create an embedded Perl interpreter. This can improve performance dramatically. But see the section &quot;EMBEDDING PERL&quot; for more information.  </dd> 
<dt><b>-X</b> <i>n</i></dt> 
<dd>Specifies that the multiplexor should initiate a &quot;tick&quot; request every <i>n</i> seconds. This causes your <i>filter_tick</i> function (if defined) to be called. Note that you have no control over which worker executes <i>filter_tick</i>. If all workers are busy when a tick occurs, that tick request is skipped and a warning message is logged.  </dd> 
<dt><b>-P</b> <i>n</i></dt> 
<dd>Specifies that the multiplexor should run <i>n</i> tick requests in parallel. Each tick is run as often as specified with the <b>-X</b> argument. (If you omit the <b>-P</b> option, then the multiplexor behaves as if <b>-P 1</b> had been specified.) <p>If you run parallel ticks, each tick is assigned an integer identifying its &quot;type&quot;. The type ranges from 0 to <i>n</i>-1. While there may be as many as <i>n</i> tick requests running at a time, only one tick of each type will be active at any time.</p>  </dd> 
<dt><b>-Y</b> <i>label</i></dt> 
<dd>Sets the tag used in the multiplexor's syslog messages to <i>label</i> instead of <b>mimedefang-multiplexor</b>.  </dd> 
<dt><b>-G</b></dt> 
<dd>Normally, <b>mimedefang-multiplexor</b> uses a umask of 027 when creating listening sockets. If you would like the sockets to be readable and writeable by the group as well as the owner, supply the <b>-G</b> option. This causes the umask to be 007 whenever UNIX-domain sockets are created.  </dd> 
<dt><b>-y</b> <i>n</i></dt> 
<dd>Limits the maximum number of concurrent <b>recipok</b> checks to <i>n</i> on a per-domain basis. The value of <i>n</i> can range from 0 (in which case no limit is applied) to <i>maxWorkers</i>, where <i>maxWorkers</i> is the argument to the <b>-x</b> option. If <i>n</i> is outside that range, it is ignored (and no limit is applied.)  </dd>
</dl> <p>The <b>recipok</b> command ultimately invokes the <b>filter_recipient</b> function in your filter. If you are doing recipient verification against servers that may be slow or unreliable, you can use the <b>-y</b> option to limit the number of concurrent recipient verifications per domain. That way, if one domain's server becomes very slow, it won't consume all available workers for recipient verification. Instead, its RCPT commands will be tempfailed and there will be workers available to handle RCPT commands for other domains.</p>  <h2>SOCKET SPECIFICATION</h2>
<p>The <b>-a</b>, <b>-N</b> and <b>-O</b> options takes a socket as an argument. The format of the socket parameter is similar to that of the Sendmail Milter library, and is one of the following:</p>

<dl> 
<dt><b>/path/to/socket</b></dt> 
<dd>A UNIX-domain socket  </dd> 
<dt><b>inet:portnum</b></dt> 
<dd>A TCP socket bound to port <i>portnum</i>, but which accepts connections only from the IPv4 loopback address (127.0.0.1).  </dd> 
<dt><b>inet_any:portnum</b></dt> 
<dd>A TCP socket bound to port <i>portnum</i> which will accept connections from any address. <i>Use inet_any with caution!</i>  </dd> 
<dt><b>inet6:portnum</b></dt> 
<dd>A TCP socket bound to port <i>portnum</i> listening on the IPv6 loopback address.  </dd> 
<dt><b>inet6_any:portnum</b></dt> 
<dd>A TCP socket bound to port <i>portnum</i> listening on the IPv6 wildcard address.  </dd>
</dl> <h2>QUEUEING REQUESTS</h2>
<p>Normally, if all workers are busy, any additional requests are failed immediately. However, the <b>-q</b> and <b>-Q</b> options allow you to queue requests for a short amount of time. This facility is intended to gracefully handle a temporary overload; most of the time, your queue should be empty.</p>
<p>Because <b>mimedefang</b> checks the number of free workers when a connection is opened and fails the connection if there are no free workers, the intent of the queue is to allow SMTP transactions that are already underway to continue if there is a slight overload. Any new connections will be failed if all workers are busy, but existing connections are allowed to continue. Queuing requests may improve throughput on extremely busy servers.</p>
<p>Note that if you supply the <b>-q</b> option to <b>mimedefang</b>, then even new connections are allowed to queue. This may improve throughput by keeping the worker utilization higher.</p>
<p>The <b>-R</b> option to <b>mimedefang</b> can be used to reserve a specified number of workers for connections from the loopback address. Using the <b>-R</b> option has the side-effect of permitting new connections from the loopback address to queue.</p>
 <h2>EMBEDDING PERL</h2>
<p>Normally, when <b>mimedefang-multiplexor</b> activates a worker, it forks and execs <b>mimedefang.pl</b>. However, if the multiplexor was compiled with embedded Perl support, and you supply the <b>-E</b> command-line option, the multiplexor works like this:</p>

<dl> 
<dt>1</dt> 
<dd>It creates an embedded Perl interpreter, and sources <b>mimedefang.pl</b> with a special command-line argument telling it to read the filter, but not to enter the main loop.  </dd> 
<dt>2</dt> 
<dd>Each time a worker is activated, the multiplexor calls fork() and runs the <b>mimedefang.pl</b> main loop. This invokes <b>filter_initialize</b> and then runs the main loop.  </dd>
</dl>
<p>On some platforms (for example, Red Hat Linux 7.3 with Perl 5.6.1), it is not safe to destroy and recreate a Perl interpreter without causing a memory leak. On those platforms, if you attempt to reread the filter file (by sending the multiplexor a HUP signal or reread command), the filter will <i>not</i> be re-read, and a message will be logged to syslog. On those platforms, you must kill and restart MIMEDefang if you change the filter file.</p>

<p>On most platforms, however, a filter reread is accomplished by destroying and re-creating the embedded interpreter, re-sourcing <b>mimedefang.pl</b> and killing workers as soon as they are idle.</p>
 <h2>STATISTICS</h2>
<p>With the <b>-t</b> option, <b>mimedefang-multiplexor</b> logs certain events to a file. This file can be post-processed to gather statistics about the multiplexor. You can use it to tune the number of workers you run, adjust timeouts, and so on.</p>

<p>Each line of the file looks like this:</p>

<pre>	YYYY/MM/DD:HH:MM:SS timestamp event key=val key=val...</pre>
<p>Here, YYYY/MM/DD:HH:MM:SS is the local time of day. Timestamp is the number of seconds since January 1, 1970. Event is the name of an event. The valid events are:</p>

<dl> 
<dt><b>StartWorker</b></dt> 
<dd>A worker process has been started.  </dd> 
<dt><b>KillWorker</b></dt> 
<dd>A worker process has been killed.  </dd> 
<dt><b>ReapWorker</b></dt> 
<dd>A dead worker process has been reaped. It is possible to have a ReapWorker event without a previous KillWorker event if the worker process terminated abnormally.  </dd> 
<dt><b>StartFilter</b></dt> 
<dd>A worker process has begun filtering an e-mail message.  </dd> 
<dt><b>EndFilter</b></dt> 
<dd>A worker process has finished filtering an e-mail message.  </dd>
</dl>
<p>The possible keys in the key=value pairs are:</p>

<dl> 
<dt><b>worker=<i>n</i></b></dt> 
<dd>The worker involved in the event. Every worker is identified by a small integer.  </dd> 
<dt><b>nworkers=<i>n</i></b></dt> 
<dd>The total number of running workers immediately after the event happened.  </dd> 
<dt><b>nbusy=<i>n</i></b></dt> 
<dd>The number of busy workers (workers which are processing an e-mail message) immediately after the event happened.  </dd> 
<dt><b>reason=&quot;<i>string</i><b>&quot;</b></b></dt> 
<dd>The reason for a StartWorker or KillWorker event. (Present only for these events.)  </dd> 
<dt><b>numRequests=<i>n</i></b></dt> 
<dd>The number of e-mails processed by the worker. Present only for an EndFilter event.  </dd>
</dl>
<p>If you send the <b>mimedefang-multiplexor</b> process a SIGHUP signal (kill -1 <i>pid</i>), it closes and reopens the statistics file. This is useful during log file rotation.</p>

<p>If you send the <b>mimedefang-multiplexor</b> process a SIGINT signal (kill -INT <i>pid</i>), it terminates all active-but-idle workers. Also, any active-and-busy workers terminate as soon as they finish filtering the current message. This is useful to force a reread of the filter rules file without stopping and restarting Sendmail.</p>

<p>If you send the <b>mimedefang-multiplexor</b> process a SIGTERM signal (kill <i>pid</i>), it terminates all workers and exits immediately.</p>
 <h2>AUTHOR</h2>
<p><b>mimedefang-mulitplexor</b> was written by Dianne Skoll &lt;dfs@roaringpenguin.com&gt;. The <b>mimedefang</b> home page is <i>https://www.mimedefang.org/</i>.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mimedefang-pl/">mimedefang.pl</a>(8), <a href="/docs/linux/man/5-mimedefang-filter/">mimedefang-filter</a>(5), <a href="/docs/linux/man/8-mimedefang/">mimedefang</a>(8), <a href="/docs/linux/man/7-mimedefang-protocol/">mimedefang-protocol</a>(7)</p>
