---
title: "vrfydmn(8)"
name: "vrfydmn"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vrfydmn/"
description: "vrfydmn – reject an email message if the RFC5322 From:-address does not comply."
---

<p>vrfydmn – reject an email message if the RFC5322 From:-address does not comply.</p> <h2>SYNOPSIS</h2>
<pre><code>vrfydmn [OPTIONS] FILE</code></pre><h2>DESCRIPTION</h2>
<p>In email everyone is free to specify any RFC5322 From:-header address. Miscreants — virus authors, spammers and phishers — are aware of this fact. They forge the RFC5322 From:-header address on purpose to impersonate someone that suits their goal.</p>
<p>Average users are not aware of this fact. They tend to believe a message really was sent by the person indicated in the RFC5322 From:-header address.</p>
<p>vrfydmn verifies RFC5322 From:-headers in mail messages. It compares a messages From:-header field to a list of permitted sender domains assigned to the sender. If the address does not meet the expectations vrfydmn may either rectify the RFC5322 From:-header or reject the message.</p>
<p>This program was created to control and reject phishing abuse on SMTP submission ports. It serves also to prevent mail loss in cases, when the given address was under DMARC policy, i.e. Yahoo or AOL.</p> <h2>OPTIONS</h2>
<p><b>-u, --user</b> <i>user</i> (default: <i>milter</i>)</p>
<p>Run vrfydmn as user <i>user</i>.</p>
<p><b>-g, --group</b> <i>group</i> (default: <i>milter</i>)</p>
<p>Run vrfydmn as group <i>user</i>.</p>
<p><b>-s, --socket</b> <i>socket</i> (default: <i>inet6:30072@[::1]</i>)</p>
<p>Specifes the socket vrfydmn should listen on for incoming verification requests. The socket consists of three parts - <i>protocol</i>, <i>port</i> and <i>address</i>.</p>
<p><i>protocol</i></p>
<p>Use <i>inet</i> as prefix to indicate an IPv4 socket e.g. <i>inet:10000@127.0.0.1</i> or <i>inet6</i> as prefix to indicate an IPv6 socket e.g. <i>inet6:30072@[::1]</i>.</p>
<p><i>port</i></p>
<p>Use numbers to indicate the port vrfydmn should establish its socket on e.g. <i>30072</i>.</p>
<p><i>address</i></p>
<p>Specify an IP address. The address type must correspond to the <i>protocol</i> choosen. IPv6 addresses must be enclosed in square brackets e.g. <i>[address]</i>.</p>
<p><b>-p, --pid</b> <i>pidfile</i> (default: none)</p>
<p>Specifies the name of a file in which vrfydmn should note its process id.</p>
<p><b>-f, --file</b> <i>file</i> (default: none)</p>
<p>This file typically is a postfix(8) map, i.e. relay_domains file. It should be a map with 2 columns. First column is the domain (the key) and the second column represents some value. The value is totally ignored in vrfydmn! If a flat file was given, the file can be refreshed during runtime by sending the SIGHUP signal and the result can be dumped to syslog (or standard out, if -d, --debug was given) with the SIGUSR1 signal.</p>
<p><b>-l, --ldap</b> <i>file</i> (default: none)</p>
<p>Specifies the path to a configuration file. The file holds options for LDAP queries. If specified vrfydmn will establish a persistent LDAP connection. See vrfydmn_ldap(5) for details.</p>
<p><b>-m, --memcached</b> <i>socket</i> (default: none)</p>
<p>Specifies a TCP socket to a memcache server. If enabled LDAP query results will be cached in the memcache. The socket must be specified as <i>address</i> and <i>port</i> separated by a colon e.g. <i>127.0.0.1:11211</i>.</p>
<p><b>-f, --fix</b></p>
<p>If specified vrfydmn will not reject messages with RFC5322 From:-headers that fail verification. Instead it will attempt to fix them. It will copy the erroneous header to a Reply-To:-header (only if none already exists). Then it will replace the existing From:-header with the envelope-sender address (MAIL From). This option is recommended for web servers.</p>
<p><b>-d, --debug</b></p>
<p>This option is mainly for debugging and development purposes. If specified vrfydmn will not detach. It will run in foreground and output its activities to stdout.</p> <h2>SEE ALSO</h2>
<p>vrfydmn_ldap(5)</p> <h2>BUGS</h2>
<p>There are no known bugs so far. Please submit bugs to https://github.com/croessner/vrfydmn/issues.</p> <h2>AUTHOR</h2>
<p>Christian Roessner &lt;c@roessner.co&gt; wrote the program.</p>
<p>Patrick Ben Koetter &lt;p@sys4.de&gt; wrote this man page.</p> <h2>RESOURCES</h2>
<p>vrfydmn’s home is at https://github.com/croessner/vrfydmn.</p> <h2>COPYING</h2>
<p>Copyright (C) 2014-2015 Christian Roessner. Free use of this software is granted under the terms of the GNU General Public License (GPL).</p>
