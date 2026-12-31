---
title: "watch-multiple-mimedefangs(8)"
name: "watch-multiple-mimedefangs"
section: "8"
letter: "w"
url: "/docs/linux/man/8-watch-multiple-mimedefangs/"
description: "watch-multiple-mimdefangs.tcl – Keep an eye on a cluster of MIMEDefang machines"
---

<p>watch-multiple-mimdefangs.tcl – Keep an eye on a cluster of MIMEDefang machines</p> <h2>SYNOPSIS</h2>
<pre><code>watch-multiple-mimdefangs.tcl [-n] [-r] [-s] [-t] [-archive] machine-1 machine-2 ... machine-N</code></pre><h2>DESCRIPTION</h2>
<p><b>watch-multiple-mimdefangs.tcl</b> is a Tk script that graphically displays the status of <b><a href="/docs/linux/man/8-mimedefang-multiplexor/">mimedefang-multiplexor</a></b>(8) on a cluster of machines. Note that Tcl/Tk 8.4 or higher is required to run <b>watch-multiple-mimdefangs.tcl</b>.</p>
<p>If you supply the <b>-archive</b> command-line option, then <b>watch-multiple-mimdefangs.tcl</b> logs the output of <b>md-mx-ctrl rawload</b> for each machine. The output for <i>machine_name</i> is logged in:</p>
<p>$HOME/.watch-multiple-mimedefangs/<i>machine_name</i>/data.</p>
<p>If you supply any of <b>-n</b>, <b>-r</b>, <b>-s</b> or <b>-t</b> options, then <b>watch-multiple-mimdefangs.tcl</b> uses the <b>rawload1</b> command rather than <b>rawload</b> command to read performance data. <i>Do not use these options unless all monitored</i> <i>machines are running MIMEDefang 2.74 or newer!</i>.</p>
<p>The <b>-n</b>, <b>-r</b>, <b>-s</b>, and <b>-t</b> options enable monitoring of scan times, filter_relay times, filter_sender times and filter_recipient times, respectively.</p>
 <h2>PREREQUISITES</h2>
<p>To use <b>watch-multiple-mimdefangs.tcl</b> to monitor a cluster of machines, you need the following prerequisites:</p>

<dl> 
<dt><b>o</b></dt> 
<dd>A UNIX-like machine with Tcl/Tk 8.4, the X window system and an SSH client. You also need &quot;xterm&quot; to use some of the features.  </dd> 
<dt><b>o</b></dt> 
<dd>The ability to SSH <i>as root</i> to all of the machines you want to monitor. Ideally, you should be using the SSH agent so that you can SSH to the monitored machines as root without being prompted for a password or pass phrase.  </dd> 
<dt><b>o</b></dt> 
<dd>The program <b>md-mx-ctrl</b> on root's path on all the machines you want to monitor.  </dd>
</dl> <h2>DISPLAY</h2>
<p>For each machine specified on the command line, <b>watch-multiple-mimdefangs.tcl</b> creates a chart with five columns. The columns are:</p>

<dl> 
<dt><b>o</b></dt> 
<dd>A button with the name of the machine. Clicking the button pops up a menu that lets you take various actions, as described later. If all workers on the machine are busy, the button turns yellow.  </dd> 
<dt><b>o</b></dt> 
<dd>A label showing the number of busy workers in the form &quot;busy/total&quot;, where total is the total number of workers.  </dd> 
<dt><b>o</b></dt> 
<dd>A label showing the average number of messages per second over the last 10 seconds.  </dd> 
<dt><b>o</b></dt> 
<dd>A label showing the average number of milliseconds per scan over the last 10 seconds.  </dd> 
<dt><b>o</b></dt> 
<dd>A chart that graphs the average number of busy workers, the average number of messages per second and the average scan time in milliseconds, all averaged over the last 10 seconds.  </dd>
</dl> <h2>MACHINE MENU</h2>
<p>If you click on a machine name, a menu with three options pops up:</p>

<dl> 
<dt><b>SSH</b></dt> 
<dd>Open an xterm session and ssh as root to the machine.  </dd> 
<dt><b>Busy Workers</b></dt> 
<dd>Monitor the busy workers on the machine. If you click on the process-ID of a worker, an xterm will open up and the command &quot;strace -s 100 -t -p <i>pid</i>&quot; will be executed on the remote machine. This is Linux-specific, but you can edit <b>watch-multiple-mimdefangs.tcl</b> to replace the command with your particular system's command for tracing system calls.  </dd> 
<dt><b>Delete</b></dt> 
<dd>Remove the machine from the list of machines being monitored.  </dd>
</dl> <h2>ADDING A MACHINE</h2>
<p>If you need to add a machine to the display, simply type the name of the machine in the &quot;Add Machine:&quot; box and press Enter.</p>
 <h2>AUTHOR</h2>
<p><b>watch-multiple-mimdefangs.tcl</b> was written by Dianne Skoll.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mimedefang-pl/">mimedefang.pl</a>(8), <a href="/docs/linux/man/5-mimedefang-filter/">mimedefang-filter</a>(5), <a href="/docs/linux/man/8-mimedefang/">mimedefang</a>(8), <a href="/docs/linux/man/7-mimedefang-protocol/">mimedefang-protocol</a>(7), <a href="/docs/linux/man/8-md-mx-ctrl/">md-mx-ctrl</a>(8), <a href="/docs/linux/man/8-watch-mimedefang/">watch-mimedefang</a>(8)</p>
