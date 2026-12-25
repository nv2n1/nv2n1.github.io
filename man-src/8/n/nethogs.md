---
title: "nethogs(8)"
name: "nethogs"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nethogs/"
description: "nethogs – Net top tool grouping bandwidth per process"
---

<p>nethogs – Net top tool grouping bandwidth per process</p> <h2>SYNOPSIS</h2>
<pre><code>nethogs [-V] [-h] [-x] [-d
    seconds] [-v mode] [-c count] [-t] [-p]
    [-s] [-a] [-l] [-f filter] [-C]
    [-b] [-g period] [-P pid] [device(s)]</code></pre><h2>DESCRIPTION</h2>
<p>NetHogs is a small 'net top' tool. Instead of breaking the traffic down per protocol or per subnet, like most such tools do, it groups bandwidth by process - and does not rely on a special kernel module to be loaded. So if there's suddenly a lot of network traffic, you can fire up NetHogs and immediately see which PID is causing this, and if it's some kind of spinning process, kill it.</p>
 <h3>Options</h3>
<dl> 
<dt><b>-V</b></dt> 
<dd>prints version.</dd> 
<dt><b>-h</b></dt> 
<dd>prints available commands usage.</dd> 
<dt><b>-x</b></dt> 
<dd>bughunt mode - implies tracemode.</dd> 
<dt><b>-d</b></dt> 
<dd>delay for update refresh rate in seconds. default is 1.</dd> 
<dt><b>-v</b></dt> 
<dd>view mode (0 = kB/s, 1 = total kB, 2 = total bytes, 3 = total MB, 4 = MB/s, 5 = GB/s). default is 0. <p>kB: 2e10 bytes, MB: 2e20 bytes, GB: 2e30 bytes</p> </dd> 
<dt><b>-c</b></dt> 
<dd>number of updates. default is 0 (unlimited).</dd> 
<dt><b>-t</b></dt> 
<dd>tracemode.</dd> 
<dt><b>-p</b></dt> 
<dd>sniff in promiscuous mode (not recommended).</dd> 
<dt><b>-s</b></dt> 
<dd>sort output by sent column.</dd> 
<dt><b>-l</b></dt> 
<dd>display command line.</dd> 
<dt><b>-a</b></dt> 
<dd>monitor all devices, even loopback/stopped ones.</dd> 
<dt><b>-C</b></dt> 
<dd>capture TCP and UDP.</dd> 
<dt><b>-b</b></dt> 
<dd>Display the program basename.</dd> 
<dt><b>-g</b></dt> 
<dd>garbage collection period in number of refresh. default is 50.</dd> 
<dt><b>-P</b></dt> 
<dd>Show only processes with the specified pid(s).</dd> 
<dt><b>-f</b></dt> 
<dd>EXPERIMENTAL: specify string pcap filter (like tcpdump). This may be removed or changed in a future version.</dd>
</dl>
<p><i>device(s)</i> to monitor. default is all interfaces up and running excluding loopback</p>
 <h2>INTERACTIVE CONTROL</h2>
<dl> 
<dt>q</dt> 
<dd>quit</dd> 
<dt>s</dt> 
<dd>sort by SENT traffic</dd> 
<dt>r</dt> 
<dd>sort by RECEIVED traffic</dd> 
<dt>l</dt> 
<dd>display command line</dd> 
<dt>b</dt> 
<dd>display the program basename</dd> 
<dt>m</dt> 
<dd>switch between total (KB, B, MB) and throughput (KB/s, MB/s, GB/s) mode</dd>
</dl>
 <h2>RUNNING WITHOUT ROOT</h2>
<p>In order to be run by an unprivileged user, <b>nethogs</b> needs the <i>cap_net_admin</i> and <i>cap_net_raw</i> capabilities. Additionally, to display process names, <i>cap_dac_read_search</i> and <i>cap_sys_ptrace</i> capabilities are required. These can be set on the executable by using the <b><a href="/docs/linux/man/8-setcap/">setcap</a></b>(8) command, as follows:</p>

<pre>sudo setcap &quot;cap_net_admin,cap_net_raw,cap_dac_read_search,cap_sys_ptrace+pe&quot; /usr/local/sbin/nethogs
</pre><h2>Notes</h2>
<p>1. When using the -P &lt;pid&gt; option, in a case where a process exited (normally or abruptly), Nethogs does not track that it exited. So, the operating system might create a new process (for another program) with the same pid. In this case, this new process will be shown by Nethogs.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-netstat/">netstat</a>(8) tcpdump(1) pcap(3)</i></p> <h2>AUTHOR</h2>
<pre>Written by Arnout Engelen &lt;arnouten@bzzt.net&gt;.</pre>
