---
title: "md-mx-ctrl(8)"
name: "md-mx-ctrl"
section: "8"
letter: "m"
url: "/docs/linux/man/8-md-mx-ctrl/"
description: "md-mx-ctrl – Control mimedefang-multiplexor"
---

<p>md-mx-ctrl – Control mimedefang-multiplexor</p> <h2>SYNOPSIS</h2>
<pre><code>md-mx-ctrl [options] command</code></pre><h2>DESCRIPTION</h2>
<p><b>md-mx-ctrl</b> is a command-line tool for communicating with <b><a href="/docs/linux/man/8-mimedefang-multiplexor/">mimedefang-multiplexor</a></b>(8).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Displays usage information.  </dd> 
<dt><b>-s <i>path</i></b></dt> 
<dd>Specifies the path to the <b>mimedefang-multiplexor</b> socket. If not specified, defaults to /var/spool/MIMEDefang/mimedefang-multiplexor.sock.  </dd> 
<dt><b>-i</b></dt> 
<dd>This flag causes <b>md-mx-ctrl</b> to sit in a loop, reading commands on standard input and printing results to standard output. It is intended for use by a monitoring program such as <b>watch-mimedefang</b>.  </dd>
</dl> <h2>COMMANDS</h2>
<p>The following commands are available:</p>

<dl> 
<dt><b>status</b></dt> 
<dd>Prints the status of all worker Perl processes in human-readable format.  </dd> 
<dt><b>rawstatus</b></dt> 
<dd>Prints the status of all worker Perl processes in a format easy to parse by computer. The result is a single line with six words on it. The words are separated by a single space character. <p>Each character in the first word corresponds to a worker, and is &quot;I&quot; for an idle worker, &quot;B&quot; for a busy worker, &quot;S&quot; for a worker which is not running, and &quot;K&quot; for a worker which has been killed, but has not yet exited. A worker is &quot;idle&quot; if there is a running Perl process waiting to do work. &quot;Busy&quot; means the Perl process is currently filtering a message. &quot;S&quot; means there is no associated Perl process with the worker, but one can be started if the load warrants. Finally, &quot;K&quot; means the worker Perl process has been killed, but has yet to terminate.</p> <p>The second word is the total number of messages processed since the multiplexor started up. The third word is the total number of workers which have been activated since the multiplexor started up. (That is, it's a count of the number of times the multiplexor has forked and exec'd the Perl filter.)</p> <p>The fourth word is the size of the queue for request queuing, and the fifth word is the actual number of requests in the queue. The sixth word is the number of seconds elapsed since the multiplexor was started.</p>  </dd> 
<dt><b>barstatus</b></dt> 
<dd>Prints the status of busy workers and queued requests in a nice &quot;bar chart&quot; format. This lets you keep an eye on things with a script like this:  <pre>	while true ; do
		md-mx-ctrl barstatus
		sleep 1
	done</pre>  </dd> 
<dt><b>jsonstatus</b></dt> 
<dd>Prints the status of all worker Perl processes in JSON format.  </dd> 
<dt><b>histo</b></dt> 
<dd>Prints a histogram showing the number of workers that were busy each time a request was processed. A single line is printed for the numbers from 1 up to the maximum number of workers. Each line contains the count of busy workers (1, 2, 3 up to MX_MAXIMUM), a space, and the number of times that many workers were busy when a request was processed.  </dd> 
<dt><b>load</b></dt> 
<dd>Prints a table showing &quot;load averages&quot; for the last 10 seconds, 1 minute, 5 minutes and 10 minutes. <p>Each row in the table corresponds to a time interval, displayed in the first column. The remaining columns in the table are:</p> <p><b>Msgs:</b> The number of messages scanned within the row's time interval.</p> <p><b>Msgs/Sec:</b> The average number of messages scanned per second within the row's time interval.</p> <p><b>Avg Busy Workers:</b> The average number of busy workers whenever a message was scanned. (If you are processing any mail at all, this number will be at least 1, because there is always 1 busy worker when a message is scanned.)</p> <p>If you have the <b><a href="/docs/linux/man/1-watch/">watch</a></b>(1) command on your system, you can keep an eye on the load with this command:</p>  <pre>	watch -n 10 md-mx-ctrl load</pre> <p>If you do not have <b>watch</b>, the following shell script is a less fancy equivalent:</p>  <pre>	#!/bin/sh
	while true; do
		clear
		date
		md-mx-ctrl load
		sleep 10
	done</pre>  </dd> 
<dt><b>rawload</b></dt> 
<dd> <p>Prints the load averages in computer-readable format. The format consists of twenty-nine space-separated numbers:</p> <p>The first four are integers representing the number of messages scanned in the last 10 seconds, 1 minute, 5 minutes and 10 minutes.</p> <p>The second four are floating-point numbers representing the average number of busy workers in the last 10 seconds, 1 minute, 5 minutes and 10 minutes.</p> <p>The third four are floating-point numbers representing the average time per scan in milliseconds over the last 10 seconds, 1 minute, 5 minutes and 10 minutes.</p> <p>The fourth four are the number of worker activations (new workers started) over the last 10 seconds, 1 minute, 5 minutes and 10 minutes.</p> <p>The fifth four are the number of workers reaped (workers that have exited) over the last 10 seconds, 1 minute, 5 minutes and 10 minutes.</p> <p>The sixth four are the number of busy, idle, stopped and killed workers.</p> <p>The seventh four are the number of messages processed, the number of worker activations, the size of the request queue, and the number of requests actually on the queue.</p> <p>The final number is the number of seconds since the multiplexor was started.</p>  </dd> 
<dt><b>load-relayok</b></dt> 
<dd>Similar to <b>load</b>, but shows timings for <b>filter_relay</b> calls.  </dd> 
<dt><b>load-senderok</b></dt> 
<dd>Similar to <b>load</b>, but shows timings for <b>filter_sender</b> calls.  </dd> 
<dt><b>load-recipok</b></dt> 
<dd>Similar to <b>load</b>, but shows timings for <b>filter_recipient</b> calls.  </dd> 
<dt><b>rawload-relayok</b></dt> 
<dd>Similar to <b>rawload</b>, but shows timings for <b>filter_relay</b> calls. Note that the worker activation and reap statistics are present, but always 0. They are only valid in a <b>rawload</b> command.  </dd> 
<dt><b>rawload-senderok</b></dt> 
<dd>Similar to <b>rawload</b>, but shows timings for <b>filter_sender</b> calls. Note that the worker activation and reap statistics are present, but always 0. They are only valid in a <b>rawload</b> command.  </dd> 
<dt><b>rawload-recipok</b></dt> 
<dd>Similar to <b>rawload</b>, but shows timings for <b>filter_recipient</b> calls. Note that the worker activation and reap statistics are present, but always 0. They are only valid in a <b>rawload</b> command.  </dd> 
<dt><b>load1 <i>nsecs</i></b></dt> 
<dd>The <b>load1</b> command displays the load for various commands over the last <i>nsecs</i> seconds, where <i>nsecs</i> is an integer from 10 to 600. The <b>load1</b> command combines the output of <b>load</b>, <b>load-relayok</b>, <b>load-senderokf</b> and <b>load-recipok</b> into one display. <p>You might use the command like this:</p>  <pre>	watch -n 10 md-mx-ctrl load1 60</pre>  </dd> 
<dt><b>rawload1 <i>nsecs</i></b></dt> 
<dd>Returns the <b>load1</b> data in human-readable format. The result is a line containing twenty-six space-separated numbers: <p>The first three numbers are the number of scans performed in the last <i>nsecs</i> seconds, the average number of busy workers when a scan was initiated and the average number of milliseconds per scan.</p> <p>The second three are the same measurements for <b>filter_relay</b> calls.</p> <p>The third three are the same measurements for <b>filter_sender</b> calls.</p> <p>The fourth three are the same measurements for <b>filter_relay</b> calls.</p> <p>The thirteenth through sixteenth numbers are the number of busy, idle, stopped and killed workers, respectively.</p> <p>The seventeenth number is the number of scans since <b>mimedefang-multiplexor</b> was started.</p> <p>The eighteenth number is the number of times a new worker has been activated since program startup.</p> <p>The nineteenth number is the size of the request queue and the twentieth number is the actual number of queued requests.</p> <p>The twenty-first number is the time since program startup and the twenty-second number is a copy of <i>nsecs</i> for convenience.</p> <p>The twenty-third through twenty-sixth numbers are the number of workers currently executing a scan, relayok, senderok and recipok command respectively.</p>  </dd> 
<dt><b>jsonload1 <i>nsecs</i></b></dt> 
<dd>Returns the <b>load1</b> data in JSON format.  </dd> 
<dt><b>workers</b></dt> 
<dd>Displays a list of workers and their process IDs. Each line of output consists of a worker number, a status (I, B, K, or S), and for idle or busy workers, the process-ID of the worker. For busy workers, the line may contain additional information about what the worker is doing. The command <b>slaves</b> is a deprecated synonym for this command.  </dd> 
<dt><b>busyworkers</b></dt> 
<dd>Similar to <b>workers</b>, but only outputs a line for each busy worker. The command <b>busyslaves</b> is a deprecated synonym for this command.  </dd> 
<dt><b>workerinfo <i>n</i></b></dt> 
<dd>Displays information about worker number <i>n</i>. The command <b>slaveinfo</b> is a deprecated synonym for this command.  </dd> 
<dt><b>reread</b></dt> 
<dd>Forces <b>mimedefang-multiplexor</b> to kill all idle workers, and terminate and restart busy workers when they become idle. This forces a reread of filter rules.  </dd> 
<dt><b>msgs</b></dt> 
<dd>Prints the total number of messages scanned since the multiplexor started.  </dd>
</dl> <h2>ADDITIONAL COMMANDS</h2>
<p>You can supply any other command and arguments to <b>md-mx-ctrl</b>. It percent-encodes each command-line argument, glues the encoded arguments together with a single space between each, and sends the result to the multiplexor as a command. This allows you to send arbitrary commands to your Perl workers. See the section &quot;EXTENDING MIMEDEFANG&quot; in <b><a href="/docs/linux/man/5-mimedefang-filter/">mimedefang-filter</a></b>(5) for additional details.</p>
 <h2>PERMISSIONS</h2>
<p><b>md-mx-ctrl</b> uses the multiplexor's socket; therefore, it probably needs to be run as <i>root</i> or the same user as <b>mimedefang-multiplexor</b>.</p>
 <h2>AUTHOR</h2>
<p><b>md-mx-ctrl</b> was written by Dianne Skoll &lt;dfs@roaringpenguin.com&gt;. The <b>mimedefang</b> home page is <i>https://www.mimedefang.org/</i>.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mimedefang-pl/">mimedefang.pl</a>(8), <a href="/docs/linux/man/5-mimedefang-filter/">mimedefang-filter</a>(5), <a href="/docs/linux/man/8-mimedefang/">mimedefang</a>(8), <a href="/docs/linux/man/7-mimedefang-protocol/">mimedefang-protocol</a>(7), <a href="/docs/linux/man/8-watch-mimedefang/">watch-mimedefang</a>(8)</p>
