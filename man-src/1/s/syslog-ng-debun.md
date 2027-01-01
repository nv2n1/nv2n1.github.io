---
title: "syslog-ng-debun(1)"
name: "syslog-ng-debun"
section: "1"
letter: "s"
url: "/docs/linux/man/1-syslog-ng-debun/"
description: "syslog-ng-debun – syslog-ng DEBUg buNdle generator"
---

<p>syslog-ng-debun – syslog-ng DEBUg buNdle generator</p> <h2>SYNOPSIS</h2>
<pre><code>syslog-ng-debun [options]</code></pre><h2>DESCRIPTION</h2>
<p>NOTE: The <b>syslog-ng-debun</b> application is distributed with the system logging application, and is usually part of the package. The latest version of the application is available at .</p>
<p>This manual page is only an abstract, for the complete documentation of syslog-ng, see <b>The syslog-ng Administrator Guide</b>[1].</p>
<p>The <b>syslog-ng-debun</b> tool collects and saves information about your installation, making troubleshooting easier, especially if you ask help about your related problem.</p> <h2>GENERAL OPTIONS</h2>
<p><b>-r</b></p>
<p>Run <b>syslog-ng-debun</b>. Using this option is required to actually execute the data collection with <b>syslog-ng-debun</b>. It is needed to prevent accidentally running <b>syslog-ng-debun</b>.</p>
<p><b>-h</b></p>
<p>Display the help page.</p>
<p><b>-l</b></p>
<p>Do not collect privacy-sensitive data, for example, process tree, fstab, and so on. If you use with <b>-d</b>, then the following parameters will be used for debug mode:<b>-Fev</b></p>
<p><b>-R &lt;directory&gt;</b></p>
<p>The directory where is installed instead of /opt/syslog-ng.</p>
<p><b>-W &lt;directory&gt;</b></p>
<p>Set the working directory, where the debug bundle will be saved. Default value: /tmp. The name of the created file is <b>syslog.debun.${host}.${date}.${3-random-characters-or-pid}.tgz</b></p> <h2>DEBUG MODE OPTIONS</h2>
<p><b>-d</b></p>
<p>Start in debug mode, using the <b>-Fedv --enable-core</b> options.</p><p>Warning! Using this option under high message load may increase disk I/O during the debug, and the resulting debug bundle can be huge. To exit debug mode, press Enter.</p> <p><b>-D &lt;options&gt;</b></p>
<p>Start in debug mode, using the specified command-line options. To exit debug mode, press Enter. For details on the available options, see ???.</p>
<p><b>-t &lt;seconds&gt;</b></p>
<p>Run in noninteractive debug mode for &lt;seconds&gt;, and automatically exit debug mode after the specified number of seconds.</p>
<p><b>-w &lt;seconds&gt;</b></p>
<p>Wait &lt;seconds&gt; seconds before starting debug mode.</p> <h2>SYSTEM CALL TRACING</h2>
<p><b>-s</b></p>
<p>Enable syscall tracing (<b>strace -f</b> or <b>truss -f</b>). Note that using <b>-s</b> itself does not enable debug mode, only traces the system calls of an already running process. To trace system calls in debug mode, use both the <b>-s</b> and <b>-d</b> options.</p> <h2>PACKET CAPTURE OPTIONS</h2>
<p>Capturing packets requires a packet capture tool on the host. The <b>syslog-ng-debun</b> tool attempts to use <b>tcpdump</b> on most platforms, except for Solaris, where it uses <b>snoop</b>.</p>
<p><b>-i &lt;interface&gt;</b></p>
<p>Capture packets only on the specified interface, for example, <b>eth0</b>.</p>
<p><b>-p</b></p>
<p>Capture incoming packets using the following filter: <b>port 514 or port 601 or port 53</b></p>
<p><b>-P &lt;options&gt;</b></p>
<p>Capture incoming packets using the specified filter.</p>
<p><b>-t &lt;seconds&gt;</b></p>
<p>Run in noninteractive debug mode for &lt;seconds&gt;, and automatically exit debug mode after the specified number of seconds.</p> <h2>EXAMPLES</h2> <pre>syslog-ng-debun -r</pre> <p>Create a simple debug bundle, collecting information about your environment, for example, list packages containing the word: syslog, ldd of your syslog-binary, and so on.</p>
 <pre>syslog-ng-debun -r -l</pre> <p>Similar to <b>syslog-ng-debun -r</b>, but without privacy-sensitive information. For example, the following is NOT collected: fstab, df output, mount info, ip / network interface configuration, DNS resolv info, and process tree.</p>
 <pre>syslog-ng-debun -r -d</pre> <p>Similar to <b>syslog-ng-debun -r</b>, but it also stops syslog-ng, then restarts it in debug mode (<b>-Fedv --enable-core</b>). To stop debug mode, press Enter. The output of the debug mode collected into a separate file, and also added to the debug bundle.</p>
 <pre>syslog-ng-debun -r -s</pre> <p>Trace the system calls (using <b>strace</b> or <b>truss</b>) of an already running process.</p>
 <pre>syslog-ng-debun -r -d -s</pre> <p>Restart in debug mode, and also trace the system calls (using <b>strace</b> or <b>truss</b>) of the process.</p>
 <pre>syslog-ng-debun -r -p</pre> <p>Run packet capture (pcap) with the filter: <b>port 514 or port 601 or port 53</b> Also waits for pressing Enter, like debug mode.</p>
 <pre>syslog-ng-debun -r -p -t 10</pre> <p>Noninteractive debug mode: Similar to <b>syslog-ng-debun -r -p</b>, but automatically exit after 10 seconds.</p>
 <pre>syslog-ng-debun -r -P &quot;host 1.2.3.4&quot;  -D &quot;-Fev --enable-core&quot;</pre> <p>Change the packet-capturing filter from the default to <b>host 1.2.3.4</b>. Also change debugging parameters from the default to <b>-Fev --enable-core</b>. Since a timeout (<b>-t</b>) is not given, waits for pressing Enter.</p>
 <pre>syslog-ng-debun -r -p -d -w 5 -t 10</pre> <p>Collect pcap and debug mode output following this scenario:</p>

<p>•Start packet capture with default parameters (<b>-p</b>)</p>

<p>•Wait 5 seconds (<b>-w 5</b>)</p>

<p>•Stop syslog-ng</p>

<p>•Start syslog-ng in debug mode with default parameters (<b>-d</b>)</p>

<p>•Wait 10 seconds (<b>-t 10</b>)</p>

<p>•Stop syslog-ng debugging</p>

<p>•Start syslog-ng</p>

<p>•Stop packet capturing</p> <h2>FILES</h2>
<p>/usr/bin/loggen</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-syslog-ng-conf/">syslog-ng.conf</a></b>(5)</p>

<p><br/>
<b>Note</b>
</p><p>For the detailed documentation of see <b></b><b>The 4.8 Administrator Guide</b>[2]</p>
<p>If you experience any problems or need help with syslog-ng, visit the <b></b><b>syslog-ng mailing list</b>[3].</p>
<p>For news and notifications about of syslog-ng, visit the <b></b><b>syslog-ng blogs</b>[4].</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by the Balabit Documentation Team &lt;documentation@balabit.com&gt;.</p>  <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>The syslog-ng Administrator Guide</dd>
</dl>
<p>https://www.balabit.com/support/documentation/</p>
<dl> 
<dt> 2.</dt> 
<dd><b>The 4.8 Administrator Guide</b></dd>
</dl>
<p>https://www.balabit.com/documents/syslog-ng-ose-latest-guides/en/syslog-ng-ose-guide-admin/html/index.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b>syslog-ng mailing list</b></dd>
</dl>
<p>https://lists.balabit.hu/mailman/listinfo/syslog-ng</p>
<dl> 
<dt> 4.</dt> 
<dd><b>syslog-ng blogs</b></dd>
</dl>
<p>https://syslog-ng.org/blogs/</p>
