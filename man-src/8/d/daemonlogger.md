---
title: "daemonlogger(8)"
name: "daemonlogger"
section: "8"
letter: "d"
url: "/docs/linux/man/8-daemonlogger/"
description: "daemonlogger – program capture packets from an interface and log or rewrite them"
---

<p>daemonlogger – program capture packets from an interface and log or rewrite them</p> <h2>SYNOPSIS</h2>
<pre><code>daemonlogger [-c count] [-d] [-f bdf file] [-F] [-g group name] [-i interface] [-l path] [-m count] [-m count] [-M pct] [-n name] [-o out interface] [-p pidfile] [-P pidpath] [-r] [-R pcap file] [-s bytes] [-S snaplen] [-t time] [-u user name] [-T chroot path] [bdf filter]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>daemonlogger</b>.</p>
<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>
<p><b>daemonlogger</b> is a simple packet logging and software tapping program that can be run both in foreground or in daemon mode.</p>
<p><b>daemonlogger</b> can be used in two different (and mutually exclusive) ways:</p>
<dl> 
<dt>Sniffing mode</dt> 
<dd>In this mode, <b>daemonlogger</b> will read (sniff) packets from a network interface and spool them straight to disk. It will automatically roll over the capture file when it reaches a specific size.  </dd> 
<dt>Software tap</dt> 
<dd>In this mode, <b>daemonlogger</b> will read packets from an input interface and rewrite them to a second (output) interface, acting as a software tap.  </dd>
</dl> <h2>OPTIONS</h2>
<p>You can specify packet filter commands after the command line switches just like in tcpdump or Snort. If no filter is defined it will capture all packets coming to the interface.</p>
<p>A summary of available options is included below.</p>
<dl> 
<dt><b>-h</b> </dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v</b> </dt> 
<dd>Show version of program.</dd> 
<dt><b>-c </b><i>count</i><i> </i></dt> 
<dd>Log <i>count</i> packets and exit.</dd> 
<dt><b>-d</b> </dt> 
<dd>Daemonize at startup.</dd> 
<dt><b>-f </b><i>bdf file</i><i></i></dt> 
<dd>Load the BPF filter to use from <i>bdf file</i>.</dd> 
<dt><b>-F</b></dt> 
<dd>Flush the pcap buffer for each packet. As each packet is saved, it will be written to the output file rather than being written only when the output buffer fills.</dd> 
<dt><b>-g </b><i>group name</i><i></i></dt> 
<dd>Set the group ID of the process running the program to <i>group name</i>.</dd> 
<dt><b>-i </b><i>interface</i><i></i></dt> 
<dd>Grab packets from the interface <i>interface</i>.</dd> 
<dt><b>-l </b><i>path</i><i></i></dt> 
<dd>Log all the pcap log files to directory <i>path</i>.</dd> 
<dt><b>-m </b><i>count</i><i></i></dt> 
<dd>Generate <i>count</i> log files and exit. If using Ringbufer mode then write files and delete the oldest file in the set when you exceed log files written. The program will not exit when in this mode.</dd> 
<dt><b>-M </b><i>pct</i><i></i></dt> 
<dd>Used in concert with the <b>-r</b> ringbuffer switch this option will write log files to the disk until it is at <i>pct</i> utilization and then roll over and delete the oldest log file. For example, &quot;-M 90&quot; would write files to the disk until it is 90% utilized and then roll over and delete the oldest file in the logging directory. If the <b>-s</b> &quot;size&quot; switch is not set then the default log file size is 2GB.</dd> 
<dt><b>-n </b><i>name</i><i></i></dt> 
<dd>Set output filename prefix to <i>name</i>. The default is daemonlogger.pcap.</dd> 
<dt><b>-o </b><i>out interface</i><i></i></dt> 
<dd>Act as a software tap: disable logging and retransmit all data from <i>interface</i> to <i>out interface</i>.</dd> 
<dt><b>-p </b><i>pidfile</i><i></i></dt> 
<dd>When running in daemon mode, use <i>pidfile</i> for the name of the PID file created. The default is daemonlogger.pid.</dd> 
<dt><b>-P </b><i>pidpath</i><i> </i></dt> 
<dd>When running in daemon mode, use <i>pidpath</i> as the directory where PID files will be created. The default is /var/run.</dd> 
<dt><b>-r</b></dt> 
<dd>Activate ringbuffer mode.</dd> 
<dt><b>-R </b><i>pcap file</i><i> </i></dt> 
<dd>Read packets from <i>pcap file</i> instead of using an input interface.</dd> 
<dt><b>-s </b><i>bytes</i><i></i></dt> 
<dd>Rollover the log file every <i>bytes</i> bytes. By default the rollover occurs every 2 GB. The parameter <i>bytes</i> can be appended with &quot;k&quot; (for KiloBytes), &quot;m&quot; (for MegaBytes), &quot;g&quot; (for Gigabytes) and &quot;t&quot; (for TeraBytes).</dd> 
<dt><b>-S </b><i>snaplen</i><i> </i></dt> 
<dd>Capture <i>snaplen</i> bytes per packet. If not defined, all the contents of the packets will be captured (which is equivalent to setting <i>snaplen</i> to 65535 bytes.</dd> 
<dt><b>-t </b><i>time</i><i></i></dt> 
<dd>Rollover the log file on specific time intervals. The time interval can be appended with &quot;m&quot; (for minutes), &quot;h&quot; (for hours) or &quot;d&quot; (for days). If no interval selector is used then the default rollover interval is in seconds. For example, &quot;-t 60&quot; rolls the log file over every 60 seconds and &quot;-t 2h&quot; rolls the log file over every two hours at the top of the hour. In the case of minute/hour/day-based rollovers, the will round to the next highest hour. For example, if the program is told to rollover every 2 hours and is started 38 minutes into the current hour it will add 2 to the current hour and rollover as scheduled at the top of the hour at + 2. If the program was started at 13:38 it would roll over the logfile at 15:00.</dd> 
<dt><b>-u </b><i>user name</i><i></i></dt> 
<dd>When daemonized, the process' user ID will be set to <i>user name</i>.</dd> 
<dt><b>-T </b><i>chroot path</i><i></i></dt> 
<dd>Chroot directory to <i>chroot path</i>.</dd> 
<dt><b>-z</b></dt> 
<dd>Select log file pruning behavior. Omitting this switch results in the default mode being used where the oldest log file in the logging directory is pruned. Setting the <b>-z</b> switch changes the behavior so that daemonlogger will prune the oldest file from its current instantiation and leave files from older runs in the same logging directory alone.</dd>
</dl> <h2>SEE ALSO</h2>
<p>tcpdump (8).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Javier Fernandez-Sanguino Pen~a jfs@debian.org for the <b>Debian</b> system (and may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
