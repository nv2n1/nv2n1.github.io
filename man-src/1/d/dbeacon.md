---
title: "dbeacon(1)"
name: "dbeacon"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbeacon/"
description: "dbeacon – Distributed IPv4/IPv6 multicast beacon"
---

<p>dbeacon – Distributed IPv4/IPv6 multicast beacon</p> <h2>SYNOPSYS</h2>
<p><b>dbeacon</b> <b>-a </b><i>MAIL</i> <b>-b </b><i>BEACON_ADDR</i>[/<i>PORT</i>] [<b>-i</b> <i>INTFNAME</i>] [<b>-n</b> <i>NAME</i>] [<b>-S</b> [<i>GROUP_ADDR</i>[/<i>PORT</i>]] [<b>-s</b> <i>ADDR</i>] [<b>-d</b> [<i>FILE</i>]] [<b>-I</b> <i>NUMBER</i>] [<b>-W</b> <i>type$url</i>] [<b>-L </b><i>program</i>] [<b>-C</b> <i>CC</i>] [<b>-4</b>] [<b>-6</b>] [<b>-v</b>] [<b>-P</b>] [<b>-U</b>] [<b>-V</b>] [<b>-F</b> <i>flag</i>] [<b>-O</b>] [<b>-B</b> <i>ADDR</i>]</p> <h2>DESCRIPTION</h2>
<p><b>dbeacon</b> is a network level management tool aiming at getting various statistics about multicast connectivity. Its first usage is to check out if you can send/receive toward/from an IPv4/IPv6 multicast network. Its second usage is to gather various statistics by using a known multicast ASM group, for example TTL between each multicast peers, loss or jitter figures. Theses statistics are kept internally but can be dumped periodically in a file in xml format for latter processing. Statistics gathering is completetly distributed and rely on the powerful nature of ASM. No server is required, but maybe a http server for accessing the statistics and build an adjacency matrix of the peers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b> <i>NAME</i>, <b>-name</b> <i>NAME</i></dt> 
<dd>The name identifying you on the dbeacon session. If not specified, dbeacon will use the hostname of the running machine.</dd> 
<dt><b>-a</b> <i>MAIL</i></dt> 
<dd>Administrative contact. This is an e-mail used for join you, for example to notify you that something is wrong is your multicast connectivity</dd> 
<dt><b>-i</b> <i>IN</i>, <b>-interface</b> <i>IN</i></dt> 
<dd>Use IN instead of the default interface for multicast.</dd> 
<dt><b>-b</b> <i>BEACON_ADDR</i>/<i>PORT</i></dt> 
<dd>This is the IPv4/IPv6 address of the ASM group used by dbeacon to gather statistics. It can be specified as a DNS name too.</dd> 
<dt><b>-S</b> <i>GROUP_ADDR</i>/<i>PORT</i></dt> 
<dd>Enables SSM reception/sending on optional GROUP_ADDR/PORT</dd> 
<dt><b>-O</b></dt> 
<dd>This option enable SSM data sending in addition to ASM data. It can be used to check if people can reach you via SSM.</dd> 
<dt><b>-B</b> <i>ADDR</i></dt> 
<dd>This allows you to bootstrap from an ADDR that is already in the matrix. This option is useful when you ASM connectivity is broken but SSM connectivity works.</dd> 
<dt><b>-P</b>, <b>-ssmping</b></dt> 
<dd>Enable SSM Ping server capability.</dd> 
<dt><b>-s</b> <i>ADDR</i></dt> 
<dd>Bind to local address. This allow you to specify the multicast source of the packets sent by your beacon.</dd> 
<dt><b>-d</b> <i>FILE</i></dt> 
<dd>Dump periodic reports to dump.xml or specified file. This file may be latter processed by any XML compliant script. On a http server, you can process the dump to create a nice adjacency matrix.</dd> 
<dt><b>-I</b> <i>NUMBER</i>, <b>-interval</b> <i>NUMBER</i></dt> 
<dd>Interval between refresh of the dump file. Defaults to 5 secs if not specified</dd> 
<dt><b>-W</b> <i>URL</i>, <b>-website</b> <i>URL</i></dt> 
<dd>Specify a website to announce.</dd> 
<dt><b>-Wm</b> <i>URL</i>, <b>-matrix</b> <i>URL</i></dt> 
<dd>Specify your matrix URL.</dd> 
<dt><b>-Wl</b> <i>URL</i>, <b>-lg</b> <i>URL</i></dt> 
<dd>Specify your looking glass URL.</dd> 
<dt><b>-C</b> <i>CC</i></dt> 
<dd>Specify your two letter Country Code.</dd> 
<dt><b>-L</b> <i>program</i></dt> 
<dd>Launch program after each dump. The first argument will be the dump filename.</dd> 
<dt><b>-F</b> <i>flag</i></dt> 
<dd>Specify a flag to announce. For example to announce that your host is running a ssmpingd deamon, use 'ssmping' as a flag.</dd> 
<dt><b>-4</b>, <b>-ipv4</b></dt> 
<dd>Force IPv4 usage (Default is IPv6).</dd> 
<dt><b>-6</b>, <b>-ipv6</b></dt> 
<dd>Force IPv6 usage</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode (use several for more verbosity)</dd> 
<dt><b>-U</b></dt> 
<dd>Dump periodic bandwidth usage reports to stdout</dd> 
<dt><b>-D</b>, <b>-daemon</b></dt> 
<dd>fork to the background (daemonize)</dd> 
<dt><b>-pidfile</b> <i>FILE</i></dt> 
<dd>Path to the PID file to write to.</dd> 
<dt><b>-syslog</b></dt> 
<dd>Outputs using syslog facility.</dd> 
<dt><b>-c</b> <i>FILE</i></dt> 
<dd>Specifies the configuration file to use. Each of the above command-line parameters can be defined there.</dd> 
<dt><b>-V</b>, <b>-version</b></dt> 
<dd>Outputs version information and leaves</dd>
</dl> <h2>BUGS</h2>
<p>Should be reported to the core developer Hugo Santos &lt;hugo@fivebits.net&gt;.</p> <h2>HISTORY</h2>
<p><b>dbeacon</b> is a joint work of Hugo Santos, Sebastien Chaumontet and Mickael Hoerdt. It has been done in the early days of the m6bone, when nobody knew if the SPTs or RPTs were being used between hosts and also to evaluate the performance and deployment of SSM.</p>
