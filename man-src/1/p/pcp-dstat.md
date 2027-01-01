---
title: "pcp-dstat(1)"
name: "pcp-dstat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-dstat/"
description: "pcp-dstat – versatile tool for generating system resource statistics"
---

<p><b>pcp-dstat</b> - versatile tool for generating system resource statistics</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] dstat [-acdfghilmnpqrstuvVy?] [-C cpus] [-G gpus] [-D disks] [-L DM devices] [-M MD devices] [-P partitions] [-I interrupts] [-N interfaces] [-o output-file] [-S swap-devices] [--bits] [--bw] [--color] [--float] [--integer] [--nocolor] [--noheaders] [--nomissed] [--noupdate] [--list] [--pidfile pid-file] [--plugin] [--all-plugins] [delay [count]]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp-dstat</b> is a general performance analysis tool allowing you to view multiple system resources instantly, for example you can compare disk usage in combination with interrupts from a disk controller, or compare the network bandwidth numbers directly with the disk throughput (in the same interval).</p>
<p>It also cleverly gives you the most detailed information in columns and clearly indicates in what magnitude and unit the output is being displayed. Less confusion, fewer mistakes, more efficient.</p>
<p>The <i>delay</i> is the delay in seconds between each update, and the <i>count</i> is the number of updates to display before exiting. The default <i>delay</i> is 1 second and <i>count</i> is unspecified (run until interrupted or end of archive is reached).</p>
<p>This latest generation of Dstat, <b>pcp-dstat</b>, allows for analysis of historical performance data (in the PCP archive format created by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1)), as well as distributed systems analysis of live performance data from remote hosts running the <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) process.</p>
<p>The original Dstat notion of ``plugins'' is replaced by use of named metrics in a Performance Metric Name Space (<b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)) supplied by Performance Metric Domain Agents (PMDAs). Metrics and other formatting information is now specified as plugin configuration files in <b>pcp-dstat</b>(5) format. This new style of plugin is either built-in (time-related reporting only), or sourced from the system-wide location (<b>$PCP_SYSCONF_DIR/dstat</b>) and/or sourced from an individual users set of personal plugins (<b>$HOME/.pcp/dstat</b>).</p>
<p>The list of all available plugins can be seen using the <b>--list</b> dstat command line option.</p> <h2>OPTIONS</h2>
<p>When invoked via the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) command, the <b>-h</b>/<b>--host</b>, <b>-a</b>/<b>--archive</b>, <b>-O</b>/<b>--origin</b>, <b>-Z</b>/<b>--timezone</b> and several other <i>pcp options</i> become indirectly available; refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of these options.</p>
<p>The additional command line options available for <b>pcp-dstat</b> are:</p>
<dl> 
<dt><b>--list</b></dt> 
<dd>list all available plugin names</dd> 
<dt><b>--plugin-name</b></dt> 
<dd>enable any plugin by name</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>equals <b>-cdngy</b> (default plugin set)</dd> 
<dt><b>-c</b>, <b>--cpu</b></dt> 
<dd>enable CPU stats (system, user, idle, wait); for more CPU related stats also see <b>--cpu-adv</b> and <b>--cpu-use</b></dd> 
<dt><b>-C</b> <i>0,3,total</i></dt> 
<dd>include CPU0, CPU3 and total (when using <b>-c</b>/<b>--cpu</b>); use <i>all</i> to show all CPUs</dd> 
<dt><b>--amd-gpu</b>, <b>--nvidia-gpu</b></dt> 
<dd>enable stats for the specific GPU architecture (utilization, memory use)</dd> 
<dt><b>-G</b> <i>0,3</i></dt> 
<dd>include GPU0 and GPU3 (when using <b>--amd-gpu</b> or <b>--nvidia-gpu</b>)</dd> 
<dt><b>-d</b>, <b>--disk</b></dt> 
<dd>enable disk stats (read, write); for more disk related stats look into the other <b>--disk</b> plugins</dd> 
<dt><b>-D</b> <i>total,hda</i></dt> 
<dd>include <i>total</i> and <i>hda</i> (when using <b>-d</b>/<b>--disk</b> or <b>--disk-tps</b> plugin)</dd> 
<dt><b>--dm</b>, <b>--device-mapper</b></dt> 
<dd>enable device mapper stats (read, write); for more device-mapper related stats look into the other <b>--dm</b> plugins</dd> 
<dt><b>--L</b> <i>total,root,home</i></dt> 
<dd>include <i>total</i>, <i>root</i> and <i>home</i> (when using <b>--dm</b>/<b>--device-mapper</b> or <b>--dm-tps</b> plugin)</dd> 
<dt><b>--md</b>, <b>--multi-device</b></dt> 
<dd>enable multi-device driver stats (read, write); for more multi-device driver related stats look into the other <b>--md</b> plugins</dd> 
<dt><b>--M</b> <i>total,md-0</i></dt> 
<dd>include <i>total</i> and <i>md-0</i> (when using <b>--md</b>/<b>--multi-device</b> or <b>--md-tps</b> plugin)</dd> 
<dt><b>--part</b>, <b>--partition</b></dt> 
<dd>enable disk partition stats (read, write); for more partition related stats look into the other <b>--part</b> plugins</dd> 
<dt><b>--P</b> <i>total,sda2</i></dt> 
<dd>include <i>total</i> and <i>sda2</i> (when using <b>--part</b>/<b>--partition</b> or <b>--part-tps</b> plugin)</dd> 
<dt><b>-g</b>, <b>--page</b></dt> 
<dd>enable page stats (page in, page out)</dd> 
<dt><b>-i</b>, <b>--int</b></dt> 
<dd>enable interrupt stats</dd> 
<dt><b>-I</b> <i>5,10</i></dt> 
<dd>include interrupt 5 and 10 (when using <b>-i</b>/<b>--int</b>)</dd> 
<dt><b>-l</b>, <b>--load</b></dt> 
<dd>enable load average stats (1 min, 5 mins, 15 mins)</dd> 
<dt><b>-m</b>, <b>--mem</b></dt> 
<dd>enable memory stats (used, buffers, cache, free); for more memory related stats also try <b>--mem-adv</b> and <b>--swap</b></dd> 
<dt><b>-n</b>, <b>--net</b></dt> 
<dd>enable network stats (receive, send)</dd> 
<dt><b>-N</b> <i>eth1,total</i></dt> 
<dd>include <i>eth1</i> and <i>total</i> (when using <b>-n</b>/<b>--net</b>)</dd> 
<dt><b>--net-packets</b></dt> 
<dd>show the number of packets received and transmitted</dd> 
<dt><b>-p</b>, <b>--proc</b></dt> 
<dd>enable process stats (runnable, uninterruptible, new)</dd> 
<dt><b>--proc-count</b></dt> 
<dd>show total number of processes</dd> 
<dt><b>-r</b>, <b>--io</b></dt> 
<dd>enable I/O request stats (read, write requests)</dd> 
<dt><b>-s</b>, <b>--swap</b></dt> 
<dd>enable swap stats (used, free)</dd> 
<dt><b>-S</b> <i>swap1,total</i></dt> 
<dd>include swap1 and total (when using <b>-s</b>/<b>--swap</b>)</dd>
</dl>
<p><b>--snooze</b> show time spent between updates in seconds</p>
<dl> 
<dt><b>-t</b>, <b>--time</b></dt> 
<dd>enable time/date output (try <b>--time-adv</b> for millisecond precision, or <b>--times</b> for a minimal hours:minutes:seconds form)</dd> 
<dt><b>-T</b>, <b>--epoch</b></dt> 
<dd>enable time counter (seconds since epoch, or millisecond precision from the <b>--epoch-adv</b> plugin)</dd> 
<dt><b>-u</b>, <b>--times</b></dt> 
<dd>enable a short-format system time reporting column (hours:minutes:seconds)</dd> 
<dt><b>-y</b>, <b>--sys</b></dt> 
<dd>enable system stats (interrupts, context switches)</dd> 
<dt><b>--aio</b></dt> 
<dd>enable aio stats (asynchronous I/O)</dd> 
<dt><b>--cpu-adv</b></dt> 
<dd>enable advanced CPU stats</dd> 
<dt><b>--cpu-use</b></dt> 
<dd>enable only CPU usage stats</dd> 
<dt><b>--disk-avgqu</b></dt> 
<dd>average queue length of the requests that were issued to the device</dd> 
<dt><b>--disk-avgrq</b></dt> 
<dd>average size (in sectors) of the requests that were issued to the device</dd> 
<dt><b>--disk-svctm</b></dt> 
<dd>average service time (in milliseconds) for I/O requests that were issued to the device</dd> 
<dt><b>--disk-tps</b></dt> 
<dd>number of transfers per second that were issued to the device</dd> 
<dt><b>--disk-util</b></dt> 
<dd>percentage of CPU time during which I/O requests were issued to the device (bandwidth utilization for the device)</dd> 
<dt><b>--disk-wait</b></dt> 
<dd>average time (in milliseconds) for I/O requests issued to the device to be served</dd> 
<dt><b>--fs</b>, <b>--filesystem</b></dt> 
<dd>enable filesystem stats (open files, inodes)</dd> 
<dt><b>--freespace</b></dt> 
<dd>per filesystem used and available space</dd> 
<dt><b>--ipc</b></dt> 
<dd>enable ipc stats (message queue, semaphores, shared memory)</dd> 
<dt><b>--lock</b></dt> 
<dd>enable file lock stats (posix, flock, read, write)</dd> 
<dt><b>--mem-adv</b></dt> 
<dd>enable advanced memory stats</dd> 
<dt><b>--raw</b></dt> 
<dd>enable raw stats (raw sockets)</dd> 
<dt><b>--socket</b></dt> 
<dd>enable socket stats (total, tcp, udp, raw, ip-fragments)</dd> 
<dt><b>--tcp</b></dt> 
<dd>enable tcp stats (listen, established, syn, time_wait, close)</dd> 
<dt><b>--udp</b></dt> 
<dd>enable udp stats (listen, active)</dd> 
<dt><b>--unix</b></dt> 
<dd>enable unix stats (datagram, stream, listen, active)</dd> 
<dt><b>--utmp</b></dt> 
<dd>shows login information from <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5)</dd> 
<dt><b>--vm</b></dt> 
<dd>enable virtual memory stats (hard pagefaults, soft pagefaults, allocated, free)</dd> 
<dt><b>--vm-adv</b></dt> 
<dd>enable advance virtual memory stats (steal, scanK, scanD, pgoru, astll)</dd> 
<dt><b>--nfs3</b></dt> 
<dd>show NFS v3 client operations</dd> 
<dt><b>--nfs3-ops</b></dt> 
<dd>show extended NFS v3 client operations</dd> 
<dt><b>--nfsd3</b></dt> 
<dd>show NFS v3 server operations</dd> 
<dt><b>--nfsd3-ops</b></dt> 
<dd>show extended NFS v3 server operations</dd> 
<dt><b>--nfsd4-ops</b></dt> 
<dd>show extended NFS v4 server operations</dd> 
<dt><b>--nfsstat4</b></dt> 
<dd>show NFS v4 stats</dd> 
<dt><b>--rpc</b></dt> 
<dd>show remote procedure call (RPC) client calls stats</dd> 
<dt><b>--rpcd</b></dt> 
<dd>show remote procedure call (RPC) server calls stats</dd> 
<dt><b>--top-bio</b></dt> 
<dd>show most expensive block I/O process</dd> 
<dt><b>--top-bio-adv</b></dt> 
<dd>show most expensive block I/O process (incl. PID and other stats)</dd> 
<dt><b>--top-childwait</b></dt> 
<dd>show process waiting for child the most</dd> 
<dt><b>--top-cpu</b></dt> 
<dd>show most expensive CPU process</dd> 
<dt><b>--top-cpu-adv</b></dt> 
<dd>show most expensive CPU process (incl. PID and other stats)</dd> 
<dt><b>--top-cputime</b></dt> 
<dd>show process using the most CPU time (in milliseconds)</dd> 
<dt><b>--top-cputime-avg</b></dt> 
<dd>show process with the highest average timeslice (in milliseconds)</dd> 
<dt><b>--top-io</b></dt> 
<dd>show most expensive I/O process</dd> 
<dt><b>--top-io-adv</b></dt> 
<dd>show most expensive I/O process (incl. PID and other stats)</dd> 
<dt><b>--top-latency</b></dt> 
<dd>show process with highest total latency (in milliseconds)</dd> 
<dt><b>--top-latency-avg</b></dt> 
<dd>show process with the highest average latency (in milliseconds)</dd> 
<dt><b>--top-mem</b></dt> 
<dd>show process using the most memory</dd> 
<dt><b>--top-oom</b></dt> 
<dd>show process that will be killed by the out-of-memory (OOM) killer the first</dd> 
<dt><b>-f</b>, <b>--full</b></dt> 
<dd>expand <b>-C</b>, <b>-D</b>, <b>-I</b>, <b>-N</b> and <b>-S</b> discovery lists</dd> 
<dt><b>-v</b>, <b>--vmstat</b></dt> 
<dd>equals <b>-pmgdsc -D</b> <i>total</i></dd> 
<dt><b>--bits</b></dt> 
<dd>force bits for values expressed in bytes</dd> 
<dt><b>--float</b></dt> 
<dd>force float values on screen (mutually exclusive with <b>--integer</b>)</dd> 
<dt><b>--integer</b></dt> 
<dd>force integer values on screen (mutually exclusive with <b>--float</b>)</dd> 
<dt><b>--bw</b>, <b>--blackonwhite</b></dt> 
<dd>change colors for white background terminal</dd> 
<dt><b>--nocolor</b></dt> 
<dd>disable colors</dd> 
<dt><b>--noheaders</b></dt> 
<dd>disable repetitive headers</dd> 
<dt><b>--nomissed</b></dt> 
<dd>disable missed ticks warnings for intermediate samples.</dd> 
<dt><b>--noupdate</b></dt> 
<dd>disable intermediate updates when <i>delay</i> greater than 1.</dd> 
<dt><b>-o</b> <i>file</i>, <b>--output</b>=<i>file</i></dt> 
<dd>write CSV (Comma-Separated Value) format output to a <i>file</i>.</dd> 
<dt><b>-p</b> <i>file</i>, <b>--pidfile</b>=<i>file</i></dt> 
<dd>write the process identifier to a given <i>file</i>.</dd>
</dl> <h2>OPTIONAL METRICS PLUGINS</h2>
<p>Some <b>pcp-dstat</b> configuration files require the installation of optional Performance Metric Domain Agents, above and beyond the default installed set.</p>
<dl> 
<dt><b>--battery</b></dt> 
<dd>remaining battery charge in percentage (needs the Denki PMDA)</dd> 
<dt><b>--gpfs</b></dt> 
<dd>GPFS read/write I/O (needs the GPFS PMDA)</dd> 
<dt><b>--gpfs-ops</b></dt> 
<dd>GPFS filesystem operations (needs the GPFS PMDA)</dd> 
<dt><b>--innodb-buffer</b></dt> 
<dd>show innodb buffer stats (needs the MySQL PMDA)</dd> 
<dt><b>--innodb-io</b></dt> 
<dd>show innodb I/O stats (needs the MySQL PMDA)</dd> 
<dt><b>--innodb-ops</b></dt> 
<dd>show innodb operations counters (needs the MySQL PMDA)</dd> 
<dt><b>--lustre</b></dt> 
<dd>show lustre I/O throughput (needs the Lustre PMDA)</dd> 
<dt><b>--memcache-hits</b></dt> 
<dd>show the number of hits and misses from memcache (needs the Memcached PMDA)</dd> 
<dt><b>--mysql5-cmds</b></dt> 
<dd>show the MySQL5 command stats (needs the MySQL PMDA)</dd> 
<dt><b>--mysql5-conn</b></dt> 
<dd>show the MySQL5 connection stats (needs the MySQL PMDA)</dd> 
<dt><b>--mysql5-innodb</b></dt> 
<dd>show the MySQL5 innodb stats (needs the MySQL PMDA)</dd> 
<dt><b>--mysql5-io</b></dt> 
<dd>show the MySQL5 I/O stats (needs the MySQL PMDA)</dd> 
<dt><b>--mysql5-keys</b></dt> 
<dd>show the MySQL5 keys stats (needs the MySQL PMDA)</dd> 
<dt><b>--mysql-io</b></dt> 
<dd>show the MySQL I/O stats (needs the MySQL PMDA)</dd> 
<dt><b>--mysql-keys</b></dt> 
<dd>show the MySQL keys stats (needs the MySQL PMDA)</dd> 
<dt><b>--postfix</b></dt> 
<dd>show postfix queue sizes (needs the Postfix PMDA)</dd> 
<dt><b>--redis</b></dt> 
<dd>show Redis stats (needs the Redis PMDA)</dd> 
<dt><b>--sendmail</b></dt> 
<dd>show sendmail queue size (needs the Sendmail PMDA)</dd> 
<dt><b>--zfs-arc</b></dt> 
<dd>show ZFS arc stats (needs the ZFS PMDA)</dd> 
<dt><b>--zfs-l2arc</b></dt> 
<dd>show ZFS l2arc stats (needs the ZFS PMDA)</dd> 
<dt><b>--zfs-zil</b></dt> 
<dd>show ZFS zil stats (needs the ZFS PMDA)</dd>
</dl> <h2>HISTORICAL METRICS PLUGINS</h2>
<p>Anyone can create additional, custom <b>pcp-dstat</b> plugin configuration files, for any metrics - the list of available metrics can be produced by either the <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1) or <b><a href="/docs/linux/man/1-pmprobe/">pmprobe</a></b>(1) command.</p>
<p>The following do not yet have metrics backing them, but have been included from the original Dstat utility. Please contact <i>&lt;pcp@groups.io&gt;</i> if you need or implement any of these, and we'll work with you to get them included.</p>
<dl> 
<dt><b>--battery-remain</b></dt> 
<dd>battery remaining in hours, minutes (needs an ACPI PMDA)</dd> 
<dt><b>--cpufreq</b></dt> 
<dd>CPU frequency in percentage (needs an ACPI PMDA)</dd> 
<dt><b>--dbus</b></dt> 
<dd>number of dbus connections (needs a python-dbus PMDA)</dd> 
<dt><b>--fan</b></dt> 
<dd>fan speed (needs an ACPI PMDA)</dd> 
<dt><b>--md-status</b></dt> 
<dd>show software raid (MD driver) progress and speed (needs new <i>disk.md</i> metrics)</dd> 
<dt><b>--power</b></dt> 
<dd>show power usage (needs an ACPI PMDA)</dd> 
<dt><b>--qmail</b></dt> 
<dd>show qmail queue sizes (needs qmail)</dd> 
<dt><b>--squid</b></dt> 
<dd>show squid usage statistics (needs a Squid PMDA)</dd> 
<dt><b>--thermal</b></dt> 
<dd>system temperature sensors (needs an ACPI PMDA)</dd> 
<dt><b>--vm-cpu</b></dt> 
<dd>show VMware CPU stats from hypervisor (needs a VMware PMDA)</dd> 
<dt><b>--vm-mem</b></dt> 
<dd>show VMware memory stats from hypervisor (needs a VMware PMDA)</dd> 
<dt><b>--vm-mem-adv</b></dt> 
<dd>show advanced VMware memory stats from hypervisor (needs a VMware PMDA)</dd> 
<dt><b>--vmk-hba</b></dt> 
<dd>show VMware ESX kernel vmhba stats (needs a VMware PMDA)</dd> 
<dt><b>--vmk-int</b></dt> 
<dd>show VMware ESX kernel interrupt stats (needs a VMware PMDA)</dd> 
<dt><b>--vmk-nic</b></dt> 
<dd>show VMware ESX kernel port stats (needs a VMware PMDA)</dd> 
<dt><b>--vz-cpu</b></dt> 
<dd>show CPU usage per OpenVZ guest (needs an OpenVZ PMDA)</dd> 
<dt><b>--vz-io</b></dt> 
<dd>show I/O usage per OpenVZ guest (needs an OpenVZ PMDA)</dd> 
<dt><b>--vz-ubc</b></dt> 
<dd>show OpenVZ user beancounters (needs an OpenVZ PMDA)</dd> 
<dt><b>--wifi</b></dt> 
<dd>wireless link quality and signal to noise ratio (needs Linux PMDA metrics)</dd>
</dl> <h2>INTERMEDIATE UPDATES</h2>
<p>When invoking <b>pcp-dstat</b> with a <i>delay</i> greater than 1 second and without the <b>--noupdate</b> option, it will show intermediate updates, i.e., the first time a 1 second average, the second update a 2 second average, etc. until the <i>delay</i> has been reached.</p>
<p>So in case you specified a delay of 10, <b>the 9 intermediate updates are NOT snapshots</b>, they are averages over the time that passed since the last final update. The end result is that you get a 10 second average on a new line, just like with <b>vmstat</b>(1).</p> <h2>EXAMPLES</h2>
<p>Using <b>pcp-dstat</b> to relate disk-throughput with network-usage (eth0), total CPU-usage and system counters: <br/>
</p>

<pre>$ pcp dstat -dnyc -N eth0 -C total -f 5</pre>
<p> <br/> Using the time plugin together with cpu, net, disk, system, load and proc plugins: <br/>
</p>

<pre>$ pcp dstat -tcndylp</pre>
<p> <br/> This is identical to: <br/>
</p>

<pre>$ pcp dstat --time --cpu --net --disk --sys --load --proc</pre>
<p> <br/> Using <b>pcp-dstat</b> to report 10 samples from metrics recorded in a PCP archive <i>20180729</i> from 2:30 AM:</p> <pre>$ pcp --origin '@02:30' -a 20180729 dstat --time --cpu-adv --sys 1 10</pre> <p>Examine the same metrics live from a remote host: <br/>
</p>

<pre>$ pcp --host www.acme.com dstat --time --cpu-adv --sys 1 10</pre>
 <h2>FILES</h2>
<dl> 
<dt><i>$HOME/.pcp/dstat/</i></dt> 
<dd>private per-user configuration files</dd> 
<dt><i>$PCP_SYSCONF_DIR/dstat/</i></dt> 
<dd>system-wide configuration files</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Internal plugins behaviour can be changed through environment variables.</p>
<dl> 
<dt><i>DSTAT_TIMEFMT</i></dt> 
<dd><b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) format string for reporting time (see <b>--time</b>)</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>AUTHORS</h2>
<p>The Dstat utility was initially written by Dag Wieers <i>&lt;dag@wieers.com&gt;</i>.</p>
<p>The Dstat homepage is at <b>http://dag.wieers.com/home-made/dstat/</b>.</p>
<p>This manpage was initially written by Andrew Pollock <i>&lt;apollock@debian.org&gt;</i> for the Debian GNU/Linux system.</p>
<p>The <b>pcp-dstat</b> utility is written and maintained by the PCP developers <i>&lt;pcp@groups.io&gt;</i>.</p>
<p>The PCP homepage is at <b>https://pcp.io/</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmprobe/">pmprobe</a></b>(1), <b>vmstat</b>(1), <b>pmGetOptions</b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b>pcp-dstat</b>(5) and <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5).</p>
