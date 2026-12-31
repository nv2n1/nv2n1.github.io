---
title: "watch-mimedefang(8)"
name: "watch-mimedefang"
section: "8"
letter: "w"
url: "/docs/linux/man/8-watch-mimedefang/"
description: "watch-mimedefang – Keep an eye on mimedefang-multiplexor"
---

<p>watch-mimedefang – Keep an eye on mimedefang-multiplexor</p> <h2>SYNOPSIS</h2>
<pre><code>watch-mimedefang [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>watch-mimedefang</b> is a Tk script which graphically displays the status of <b><a href="/docs/linux/man/8-mimedefang-multiplexor/">mimedefang-multiplexor</a></b>(8). Note that Tcl/Tk 8.0 or higher is required to run <b>watch-mimedefang</b>.</p>
 <h2>DISPLAY</h2>
<p><b>watch-mimedefang</b>'s display is divided into three main areas, from top to bottom:</p>

<dl> 
<dt><b>o</b></dt> 
<dd>The graph display shows six graphs representing various statistics about the multiplexor.  </dd> 
<dt><b>o</b></dt> 
<dd>The control area shows the maximum number of workers, number of busy workers, and number of idle workers. The &quot;Control Command&quot; text entry lets you monitor remote MIMEDefang servers; see &quot;REMOTE MONITORING&quot; for details. <p>The &quot;10s&quot;, &quot;1m&quot;, &quot;5m&quot; and &quot;10m&quot; checkboxes allow you to enable or disable the graphing of statistics averaged over the last 10 seconds, 1 minute, 5 minutes and 10 minutes.</p> <p>The &quot;Reread Filters&quot; button forces the multiplexor to reread filter rules. The &quot;Quit&quot; button terminates <b>watch-mimedefang</b>.</p>  </dd> 
<dt><b>o</b></dt> 
<dd>The scale at the bottom lets you change the update interval (default 500ms). Be aware that frequent updating may make <b>watch-mimedefang</b> consume a significant fraction of CPU time.  </dd>
</dl> <h2>THE GRAPH AREA</h2>
<p>The graph area contains six graphs:</p>

<dl> 
<dt><b>o Busy Workers</b></dt> 
<dd>This graph shows the number of busy workers each time the statistics are sampled.  </dd> 
<dt><b>o Workers/scan</b></dt> 
<dd>This graph shows the average number of busy workers each time a message was scanned. The red plot shows the average over the last ten seconds, the blue plot shows the average over the last minute, and the green and yellow plots show the average over the last five and ten minutes, respectively.  </dd> 
<dt><b>o Latency (ms)</b></dt> 
<dd>This graph shows the average time taken by each SCAN command over the last ten seconds, one minute, five minutes and ten minutes.  </dd> 
<dt><b>o Messages/s</b></dt> 
<dd>This graph shows the average number of messages per second that were scanned.  </dd> 
<dt><b>o Activations/s</b></dt> 
<dd>This graph shows the average number of new workers activated per second.  </dd> 
<dt><b>o Reaps/s</b></dt> 
<dd>This graph shows the average number of workers that have terminated per second. <p>If the Activations and Reaps increase significantly, it could indicate heavy load, or an error causing filters to terminate abnormally.</p> <p>If only Activations increase, then it probably indicates a sudden increase in e-mail volume.</p> <p>If only Reaps increase, then it probably indicates a quiet time just after a period of heavy mail volume.</p>  </dd>
</dl>
<p>You can enable or disable the ten second, one minute, five minute or ten minute plots by clicking on the &quot;10s&quot;, &quot;1m&quot;, &quot;5m&quot; or &quot;10m&quot; checkbox.</p>
 <h2>REMOTE MONITORING</h2>
<p>Running <b>watch-mimedefang</b> on your actual mail server poses two problems: You need Tcl/Tk and the X client libraries installed, and the CPU consumption of <b>watch-mimedefang</b> can be considerable.</p>
<p>A better method is to run <b>watch-mimedefang</b> on a desktop machine, but have it monitor the mail server with a remote session.</p>
<p>The best way to establish a remote session is via SSH. For example, if you are running MIMEDefang on &quot;mail.mydomain.net&quot;, you can type the following into the <b>Control Command</b> entry box and press enter:</p>

<pre>	ssh root@mail.mydomain.net md-mx-ctrl</pre>
<p>You <i>must</i> have a public/private key for the target machine and you must be running ssh-agent or equivalent; you cannot use an ssh command that requires entry of a password or passphrase.</p>
<p>Assuming your SSH setup is correct, <b>watch-mimedefang</b> will open an SSH connection to mail.mydomain.net and exchange low-bandwith information over that session for monitoring purposes.</p>
 <h2>COMMAND-LINE OPTIONS</h2>
<p><b>watch-mimedefang</b> accepts the following command-line options:</p>

<dl> 
<dt><b>-command <i>cmd</i></b></dt> 
<dd>Use <i>cmd</i> as the control command. You may need to quote <i>cmd</i>  </dd> 
<dt><b>-interval <i>msec</i></b></dt> 
<dd>Set the update interval to <i>msec</i> milliseconds.  </dd> 
<dt><b>-10s <i>flag</i></b></dt> 
<dd>Enable the &quot;10s&quot; graph plot if <i>flag</i> is 1, or disable it if <i>flag</i> is 0.  </dd> 
<dt><b>-1m <i>flag</i></b></dt> 
<dd>Enable the &quot;1m&quot; graph plot if <i>flag</i> is 1, or disable it if <i>flag</i> is 0.  </dd> 
<dt><b>-5m <i>flag</i></b></dt> 
<dd>Enable the &quot;5m&quot; graph plot if <i>flag</i> is 1, or disable it if <i>flag</i> is 0.  </dd> 
<dt><b>-10m <i>flag</i></b></dt> 
<dd>Enable the &quot;10m&quot; graph plot if <i>flag</i> is 1, or disable it if <i>flag</i> is 0.  </dd> 
<dt><b>-title <i>string</i></b></dt> 
<dd>Add <i>string</i> to the title of the main window.  </dd> 
<dt><b>-help</b></dt> 
<dd>Print usage information.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>As an example, to monitor MIMEDefang on the machine &quot;mail.mydomain.net&quot; updating once a second, with the 5m and 10m plots turned off, use:</p>

<pre>    watch-mimedefang -command 'ssh root@mail.mydomain.net md-mx-ctrl' \
                     -interval 1000 -5m 0 -10m 0 -title &quot;mail&quot;</pre>
 <h2>AUTHOR</h2>
<p><b>watch-mimedefang</b> was written by Dianne Skoll &lt;dfs@roaringpenguin.com&gt;. The <b>mimedefang</b> home page is <i>https://www.mimedefang.org/</i>.</p>
 <h2>PERMISSIONS</h2>
<p><b>watch-mimedefang</b> uses <b>md-mx-ctrl</b>; therefore, it probably needs to be run as <i>root</i> or the same user as <b>mimedefang-multiplexor</b>, or (if you are monitoring a remote machine), the SSH connection must be done as root or the MIMEDefang user.</p>

 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mimedefang-pl/">mimedefang.pl</a>(8), <a href="/docs/linux/man/5-mimedefang-filter/">mimedefang-filter</a>(5), <a href="/docs/linux/man/8-mimedefang/">mimedefang</a>(8), <a href="/docs/linux/man/7-mimedefang-protocol/">mimedefang-protocol</a>(7), <a href="/docs/linux/man/8-md-mx-ctrl/">md-mx-ctrl</a>(8), <a href="/docs/linux/man/8-watch-multiple-mimedefangs/">watch-multiple-mimedefangs</a>(8)</p>
