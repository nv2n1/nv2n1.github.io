---
title: "ifpps(8)"
name: "ifpps"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifpps/"
description: "ifpps – top-like networking and system statistics"
---

<p>ifpps – top-like networking and system statistics</p> <h2>SYNOPSIS</h2>
<pre><code>ifpps { [options] | [device] }</code></pre><h2>DESCRIPTION</h2>
<p>ifpps is a small utility which periodically provides top-like networking and system statistics from the kernel. ifpps gathers its data directly from procfs files and does not make use of any user space monitoring libraries which would falsify statistics under high load.</p>
<p>For instance, consider the following scenario: two directly connected Linux machines with Intel Core 2 Quad Q6600 2.40GHz CPUs, 4 GB RAM, and an Intel 82566DC-2 Gigabit Ethernet NIC are used for performance evaluation. One machine generates 64 byte network packets by using the kernel space packet generator pktgen with a maximum possible packet rate. The other machine displays statistics about incoming network packets by using i) <b><a href="/docs/linux/man/8-iptraf/">iptraf</a></b>(8) and ii) ifpps.</p>
<p>iptraf which incorporates <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) shows an average packet rate of 246,000 pps while on the other hand ifpps shows an average packet rate of 1,378,000 pps. Hence, due to packet copies and deferring statistics creation into user space, a measurement error of approximately 460 percent occurs. Tools like iptraf might display much more information such as TCP per flow statistics (hence the use of the pcap library). This is not possible with ifpps, because overall networking statistics are its focus; statistics, which are also fairly reliable under high packet load.</p>
<p>ifpps also periodically displays CPU load, interrupt, software interrupt data per sample interval as well as total interrupts, all per CPU. In case the number of CPUs exceeds 5 or the number specified by the user with the <b>-n</b> command line option, ifpps will only display this number top heavy hitters. The topmost heavy hitter CPU will be marked with “+”. The least heavy hitter will always be displayed and is marked with “-”. In addition, the average for all the above per-CPU data is shown. Optionally the median values can be displayed using the <b>-m</b> command line option.</p>
<p>ifpps also supports directly the <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></b>(1) data sample format. This facilitates creation of gnuplot figures from ifpps time series.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d &lt;netdev&gt;, --dev &lt;netdev&gt;</b></dt> 
<dd>Networking device to fetch statistics from, for example eth0, wlan0.</dd> 
<dt><b>-n, --num-cpus</b></dt> 
<dd>Set maximum number of top hitter CPUs (in terms of time spent in system/user mode) to display in ncurses mode, default is 10.</dd> 
<dt><b>-t &lt;time&gt;, --interval &lt;time&gt;</b></dt> 
<dd>Statistics refresh interval in milliseconds, default is 1000ms.</dd> 
<dt><b>-c, --csv</b></dt> 
<dd>Output (once) the ncurses data to the terminal as <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></b>(1)-ready data.</dd> 
<dt><b>-l, --loop</b></dt> 
<dd>Continuously output the terminal data after a refresh interval. This option is only available if option <b>-c</b> is given. For <b>-l</b> it is usually recommended to redirect the output into a file that is to be processed later with <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></b>(1).</dd> 
<dt><b>-m, --median</b></dt> 
<dd>Show median values across all CPUs for CPU load, interrupts (per interval and absolute) and software interrupts.</dd> 
<dt><b>-o, --omit-header</b></dt> 
<dd>Omit printing the CSV header. This option is only available if <b>-c</b> is given.</dd> 
<dt><b>-p, --promisc</b></dt> 
<dd>Turn on promiscuous mode for the given networking device.</dd> 
<dt><b>-P, --percentage</b></dt> 
<dd>Show percentage of current throughput in relation to theoretical line rate.</dd> 
<dt><b>-W, --no-warn</b></dt> 
<dd>Suppress possible warnings in the ncurses output, e.g. about a too low sampling interval that could cause performance regression.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show user help.</dd>
</dl> <h2>USAGE EXAMPLE</h2>
<dl> 
<dt><b>ifpps eth0</b></dt> 
<dd>Default ncurses output for the eth0 device.</dd> 
<dt><b>ifpps -pd eth0</b></dt> 
<dd>Ncurses output for the eth0 device in promiscuous mode.</dd> 
<dt><b>ifpps -lpcd wlan0 &gt; plot.dat</b></dt> 
<dd>Continuous terminal output for the wlan0 device in promiscuous mode.</dd>
</dl> <h2>NOTE</h2>
<p>On 10Gbit/s cards or higher, receive and transmit statistics are usually accumulated at a higher duration interval than 1 second. Thus, it might be advisable to alter the timing to a higher accumulation interval for such cards.</p> <h2>LEGAL</h2>
<p>ifpps is licensed under the GNU GPL version 2.0.</p> <h2>HISTORY</h2>
<p><b>ifpps</b> was originally written for the netsniff-ng toolkit by Daniel Borkmann. It is currently maintained by Tobias Klauser &lt;tklauser@distanz.ch&gt; and Daniel Borkmann &lt;dborkma@tik.ee.ethz.ch&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-netsniff-ng/">netsniff-ng</a></b>(8), <b><a href="/docs/linux/man/8-trafgen/">trafgen</a></b>(8), <b>mausezahn</b>(8), <b><a href="/docs/linux/man/8-bpfc/">bpfc</a></b>(8), <b>flowtop</b>(8), <b><a href="/docs/linux/man/8-astraceroute/">astraceroute</a></b>(8), <b>curvetun</b>(8)</p> <h2>AUTHOR</h2>
<p>Manpage was written by Daniel Borkmann.</p> <h2>COLOPHON</h2>
<p>This page is part of the Linux netsniff-ng toolkit project. A description of the project, and information about reporting bugs, can be found at http://netsniff-ng.org/.</p>
