---
title: "fwlw_respond(8)"
name: "fwlw_respond"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fwlw_respond/"
description: "fwlogwatch – a firewall log analyzer and realtime response agent"
---

<p>fwlogwatch – a firewall log analyzer and realtime response agent</p>
 <h2>SYNOPSIS</h2>
<pre><code>fwlogwatch [options] [input_files]</code></pre><h2>DESCRIPTION</h2>
<p><b>fwlogwatch</b> produces Linux ipchains, Linux netfilter/iptables, Solaris/BSD/IRIX/HP-UX ipfilter, ipfw, Cisco IOS, Cisco PIX/ASA, NetScreen, Elsa Lancom router and Snort IDS log summary reports in plain text and HTML form and has a lot of options to analyze and display relevant patterns. It also can run as daemon (with web interface) doing realtime log monitoring and reporting anomalies or starting attack countermeasures.</p>
 <h2>GENERAL OPTIONS</h2>
<p>These options are independent from the main modes of operation.</p>
<dl> 
<dt>-h</dt> 
<dd>Show the available options.</dd> 
<dt>-L</dt> 
<dd>Show time of the first and the last log entry. The input file(s) can be compressed or plain log file(s). Summary mode will show the time of the first and last packet log entry, this log times mode will show the time of the first and last entry overall.</dd> 
<dt>-V</dt> 
<dd>Show version and copyright information and the options used to compile fwlogwatch.  </dd>
</dl> <h2>GLOBAL OPTIONS</h2>
<p>The global options for all modes are:</p>
<dl> 
<dt>-b</dt> 
<dd>Show the amount of data in bytes this entry represents, this is the sum of total packet lengths of packets matching this rule (obviously only available for log formats that contain this information).</dd> 
<dt>-c <i>config</i></dt> 
<dd>Use the alternate configuration file <i>config</i> instead of the default configuration file <b>/etc/fwlogwatch/fwlogwatch.config</b> (which does not need to exist). Only options not specified in the files can be overridden by command line options.</dd> 
<dt>-D</dt> 
<dd>Do not differentiate destination IP addresses. Useful for finding scans in whole subnets.</dd> 
<dt>-d</dt> 
<dd>Differentiate destination ports.</dd> 
<dt>-E <i>format</i></dt> 
<dd>Specific hosts, ports, chains and branches (targets) can be selected or excluded, selections an exclusions can be added and combined. The <i>format</i> is composed of one of the functions <i>i</i> include or <i>e</i> exclude, then one of the parameters <i>h</i> host, <i>p</i> port, <i>c</i> chain or <i>b</i> branch. In case of a host or port a third parameter for <i>s</i> source or <i>d</i> destination is needed. Finally, the object is directly appended, in case of a host this is an IP address (networks can be specified in CIDR format), port is a number and chain and branch are strings. To show entries with destination port 25 you would use <b>-Eipd25</b> and to exclude entries which have the class C network 192.168.1.0 as source or belong to the chain INPUT: <b>-Eehs192.168.1.0/24 -EecINPUT</b></dd> 
<dt>-i <i>file</i></dt> 
<dd>If your logs contain private IP addresses that are not resolvable through DNS but you want reports with meaningful host names or you have any other reason to influence the host names in reports you can initialize the DNS cache with your own list of IP/name pairs. The file should be in the same format as /etc/hosts and will not be modified.</dd> 
<dt>-M <i>number</i></dt> 
<dd>If you only want to see a fixed maximum amount of entries (e.g. the &quot;top 20&quot;) this option will trim the output for you.</dd> 
<dt>-m <i>count</i></dt> 
<dd>When analyzing large amounts of data you usually aren't interested in entries that have a small count. You can hide entries below a certain threshold with this option.</dd> 
<dt>-N</dt> 
<dd>Enable service lookups. The service name for a specific port number and protocol will be looked up in /etc/services.</dd> 
<dt>-n</dt> 
<dd>Enable DNS lookups. Host names will be resolved (reverse and forward lookup with a warning if they don't match). If this makes summary generation very slow (this happens when a lot of different hosts appear in the log file) you should use a version of fwlogwatch compiled with GNU adns support. Resolved host names are cached in memory for as long as fwlogwatch is running, the DNS cache can be initialized with the -i option.</dd> 
<dt>-O <i>order</i></dt> 
<dd>This is the sort order of the summary and packet cache. Since entries often are equal in certain fields you can sort by several fields one after another (the sort algorithm is stable, so equal entries will remain sorted in the order they were sorted before). The sort string can be composed of up to 11 fields of the form <b>ab</b> where <b>a</b> is the sort criteria: <i>c</i> count, <i>t</i> start time, <i>e</i> end time, <i>z</i> duration, <i>n</i> target name, <i>p</i> protocol, <i>b</i> byte count (sum of total packet lengths), <i>S</i> source host, <i>s</i> source port, <i>D</i> destination host and <i>d</i> destination port. <b>b</b> is the direction: <i>a</i> ascending and <i>d</i> descending. Sorting is done in the order specified, so the last option is the primary criteria. The default in summary mode is <i>tacd</i> (start with the highest count, if two counts match list the one earlier in time first) of which <i>ta</i> is built in, so if you specify an empty sort string or everything else is equal entries will be sorted ascending by time. The realtime response mode default is <i>cd</i> ( <i>ta</i> is not built in).</dd> 
<dt>-P <i>format</i></dt> 
<dd>Only use certain parsers, where the log <i>format</i> can be one or a combination of: <i>i</i> ipchains, <i>n</i> netfilter, <i>f</i> ipfilter, <i>b</i> ipfw, <i>c</i> Cisco IOS, <i>p</i> Cisco PIX/ASA, <i>e</i> NetScreen, <i>l</i> Elsa Lancom and <i>s</i> Snort. The default is to use all parsers except the ones for NetScreen, Elsa Lancom and Snort logs.</dd> 
<dt>-p</dt> 
<dd>Differentiate protocols. This is activated automatically if you differentiate source and/or destination ports.</dd> 
<dt>-s</dt> 
<dd>Differentiate source ports.</dd> 
<dt>-U <i>title</i></dt> 
<dd>Set <i>title</i> as title of the report and status page.</dd> 
<dt>-v</dt> 
<dd>Be verbose. You can specify it twice for more information. In very verbose mode while parsing the log file you will see &quot;.&quot; for relevant packet filter log entries, &quot;r&quot; for 'last message repeated' entries concerning packet filter logs, &quot;o&quot; for packet filter log entries that are too old and &quot;_&quot; for entries that are not packet filter logs.</dd> 
<dt>-y</dt> 
<dd>Differentiate TCP options. All packets with a SYN are listed separately, other TCP flags are shown in full format if they are available (ipchains does not log them, netfilter and ipfilter do, Cisco IOS doesn't even log SYNs).  </dd>
</dl> <h2>LOG SUMMARY MODE</h2>
<p>This are additional options that are only available in log summary mode:</p>
<dl> 
<dt>-C <i>email</i></dt> 
<dd>A carbon copy of the summary will be sent by email to this address.</dd> 
<dt>-e</dt> 
<dd>Show timestamp of the last packet logged for this entry. End times are only available if there is more than one packet log entry with unique characteristics.</dd> 
<dt>-F <i>email</i></dt> 
<dd>Set the sender address of the email.</dd> 
<dt>-l <i>time</i></dt> 
<dd>Process recent events only. See <b>TIME FORMAT</b> below for the time options.</dd> 
<dt>-o <i>file</i></dt> 
<dd>Specify an output file.</dd> 
<dt>-S</dt> 
<dd>Do not differentiate source IP addresses.</dd> 
<dt>-T <i>email</i></dt> 
<dd>The summary will be sent by email to this address. If HTML output is selected the report will be embedded as attachment so HTML-aware mail clients can show it directly.</dd> 
<dt>-t</dt> 
<dd>Show timestamp of the first packet logged for this entry.</dd> 
<dt>-W</dt> 
<dd>Look up information about the source addresses in the whois database. This is slow, please don't stress the registry with too many queries.</dd> 
<dt>-w</dt> 
<dd>Produce output in HTML format (XHTML 1.1 with CSS).</dd> 
<dt>-z</dt> 
<dd>Show time interval between start and end time of packet log entries. This is only available if there is more than one packet log entry with unique characteristics.  </dd>
</dl> <h2>REALTIME RESPONSE MODE</h2>
<dl> 
<dt>-R</dt> 
<dd>Enter realtime response mode. This means: detach and run as daemon until the TERM signal (kill) is received. The HUP signal forces a reload of the configuration file, the USR1 signal forces fwlogwatch to reopen and read the input file from the beginning (useful e.g. for log rotation). All output can be followed in the system log.</dd> 
<dt>-a <i>count</i></dt> 
<dd>Alert threshold. Notify or start countermeasures if this limit is reached. Defaults to 5.</dd> 
<dt>-l <i>time</i></dt> 
<dd>Forget events that happened this long ago (defaults to 1 day). See <b>TIME FORMAT</b> below for the time options.</dd> 
<dt>-k <i>IP/net</i></dt> 
<dd>This option defines a host or network in CIDR notation that will never be blocked or other actions taken against. To specify more than one, use the -k parameter again for each IP address or network you want to add.</dd> 
<dt>-A</dt> 
<dd>The notification script is invoked when the threshold is reached. A few examples of possible notifications are included in fwlw_notify, you can add your own ones as you see fit.</dd> 
<dt>-B</dt> 
<dd>The response script is invoked when the threshold is reached. Using the example script fwlw_respond this will block the attacking host with a new firewall rule. A new chain for fwlogwatch actions is inserted in the input chain and block rules added as needed. The chain and its content is removed if fwlogwatch is terminated normally. The example scripts contain actions for ipchains and netfilter, you can modify them or add others as you like.</dd> 
<dt>-X <i>port</i></dt> 
<dd>Activate the internal web server to monitor and control the current status of the daemon. It listens on the specified <i>port</i> and by default only allows connections from localhost. The default user name is <b>admin</b> and the default password is <b>fwlogwat</b> (since DES can only encrypt 8 characters). All options related to the status web server can be changed in the configuration file.  </dd>
</dl> <h2>INPUT FILES</h2>
<p>You can specify one or more input files (if none is given it defaults to <b>/var/log/messages</b> ). Relevant entries are automatically detected so combined log files (e.g. from a log host) are no problem. Compressed files are supported (except in realtime response mode where they don't make sense anyway). The '-' sign may be used for reading from standard input (stdin). In realtime response mode the file needs to be specified with an absolute path since the daemon uses the file system root (/) as working directory.</p>
 <h2>TIME FORMAT</h2>
<p>Time is specified as <b>nx</b> where <b>n</b> is a natural number and <b>x</b> is one of the following: <i>s</i> for seconds (this is the default), <i>m</i> for minutes, <i>h</i> for hours, <i>d</i> for days, <i>w</i> for weeks, <i>M</i> for months and <i>y</i> for years.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/etc/fwlogwatch/fwlogwatch.config</b></dt> 
<dd>Default configuration file.</dd> 
<dt><b>/var/log/messages</b></dt> 
<dd>Default input log file.</dd> 
<dt><b>/run/fwlogwatch.pid</b></dt> 
<dd>Default PID file generated by the daemon in realtime response mode if configured to do so.  </dd>
</dl> <h2>FEATURES ONLY IN CONFIGURATION FILE</h2>
<p>The following features are only available in the configuration file and not on the command line, they are presented and explained in more detail in the sample configuration file.</p>
<dl> 
<dt>HTML colors and stylesheet</dt> 
<dd>The colors of the HTML output and status page can be customized, an external cascading stylesheet can be referenced.</dd> 
<dt>Realtime response options</dt> 
<dd>Verification of ipchains rules, PID file handling, the user fwlogwatch should run as, the location of the notification and response scripts, which address the status web server listens on, which host can connect, the refresh interval of the status page and the admin name and password can be configured.  </dd>
</dl> <h2>SECURITY</h2>
<p>Since fwlogwatch is a security tool special care was taken to make it secure. You can and should run it with user permissions for most functions, you can make it setgid for a group /var/log/messages is in if all you need is to be able to read this file. Only the realtime response mode with activated ipchains rule analysis needs superuser permissions but you might also need them to write the PID file, for actions in the response script and for binding the default status port. However, you can configure fwlogwatch to drop root privileges as soon as possible after allocating these resources (the notification and response scripts will still be executed with user privileges and log rotation might not work).</p>
 <h2>AUTHOR</h2>
<p>Boris Wesslowski &lt;bw@inside-security.de&gt;</p>
