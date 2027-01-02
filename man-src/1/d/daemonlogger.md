---
title: "daemonlogger(1)"
name: "daemonlogger"
section: "1"
letter: "d"
url: "/docs/linux/man/1-daemonlogger/"
description: "daemonlogger – simple network logger and soft tap daemon"
---

<p>daemonlogger – simple network logger and soft tap daemon</p> <h2>SYNOPSIS</h2>
<pre><code>daemonlogger [Options]</code></pre><h2>DESCRIPTION</h2>
<p>daemonlogger is a simple network packet logger and soft tap daemon. It is able to log packets to file or mirror to another interface.</p> <h2>OPTIONS</h2> <h3>--help</h3>
<p>Show summary of options.</p> <h3>-v</h3>
<p>Show version of program.</p> <h3>-c &lt;count&gt;</h3>
<p>Log &lt;count&gt; packets and exit.</p> <h3>-d</h3>
<p>Run as a daemon.</p> <h3>-f &lt;bpf file&gt;</h3>
<p>Load bpf filter from file.</p> <h3>-F</h3>
<p>Flush the pcap buffer for each packet.</p> <h3>-g &lt;group id&gt;</h3>
<p>Set group to &lt;group id&gt;.</p> <h3>-u &lt;user name&gt;</h3>
<p>Set user to &lt;user name&gt;.</p> <h3>-i &lt;interface&gt;</h3>
<p>Set interface to grab data from to &lt;interface&gt;.</p> <h3>-l &lt;path&gt;</h3>
<p>Set log directory to &lt;path&gt;.</p> <h3>-m &lt;count&gt;</h3>
<p>Generate &lt;count&gt; number of log files and exit.</p> <h3>-n &lt;name&gt;</h3>
<p>Set output file prefix to &lt;name&gt;.</p> <h3>-o &lt;interface&gt;</h3>
<p>Disable logging, instead mirror traffic from -i &lt;interface&gt; to -o &lt;interface&gt;.</p> <h3>-p &lt;pidfile&gt;</h3>
<p>Set PID filename to &lt;pidfile&gt;.</p> <h3>-P &lt;path&gt;</h3>
<p>Set PID path to &lt;path&gt;.</p> <h3>-r</h3>
<p>Activate ringbuffer mode.</p> <h3>-R &lt;pcap file&gt;</h3>
<p>Read packets from &lt;pcap file&gt;</p> <h3>-s &lt;bytes&gt;</h3>
<p>Automatically roll over the log file after &lt;bytes&gt;.</p> <h3>-S &lt;snaplen&gt;</h3>
<p>Set number of bytes per packet to capture to &lt;snaplen&gt;.</p> <h3>-t &lt;seconds&gt;</h3>
<p>Rollover the log file on time intervals. Append an 'm' to rollover on minute boundaries, 'h' to rollover on hour boundaries and 'd' to rollover on day boundaries. If no interval selector is used then the default rollover interval is in seconds. For example, &quot;-t 60&quot; rolls the log file over every 60 seconds and &quot;-t 2h&quot; rolls the log file over every two hours at the top of the hour. In the case of minute/hour/day-based rollovers, the will round to the next highest hour. For example, if the program is told to rollover every 2 hours and is started 38 minutes into the current hour it will add 2 to the current hour and rollover as scheduled at the top of the hour at &lt;current hour&gt; + 2. If the program was started at 13:38 it would roll over the logfile at 15:00.</p> <h3>-T &lt;chroot dir&gt;</h3>
<p>Chroot daemonlogger to &lt;chroot dir&gt;</p> <h3>-z</h3>
<p>Select log file pruning behavior. Omitting this switch results in the default mode being used where the oldest log file in the logging directory is pruned. Setting the -z switch changes the behavior so that Daemonlogger will prune the oldest file from its current instantiation and leave files from older runs in the same logging directory alone</p> <h2>RESOURCES</h2>
<p>The daemonlogger README can be found at /usr/share/doc/daemonlogger/README.gz <br/> The daemonlogger homepage can be found at &lt;http://www.snort.org/users/roesch/Site/Daemonlogger/Daemonlogger.html&gt;</p> <h2>AUTHOR</h2>
<p>daemonlogger was written by Martin Roesch &lt;roesch@sourcefire.com&gt;.</p>
<p>This manual page was written by Chris Taylor &lt;ctaylor@debian.org&gt;, for the Debian project (but may be used by others).</p>
