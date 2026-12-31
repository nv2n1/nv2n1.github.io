---
title: "ypserv(8)"
name: "ypserv"
section: "8"
letter: "y"
url: "/docs/linux/man/8-ypserv/"
description: "ypserv – NIS Server"
---

<p>ypserv – NIS Server</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/ypserv [-d [path]] [-p port]</code></pre><h2>DESCRIPTION</h2>
<p>The Network Information Service (NIS) provides a simple network lookup service consisting of databases and processes. The databases are <b>gdbm</b> files in a directory tree rooted at /var/yp.</p>
<p>The <b>ypserv</b> daemon is typically activated at system startup. <b>ypserv</b> runs only on NIS server machines with a complete NIS database. On other machines using the NIS services, you have to run <b>ypbind</b> as client or under Linux you could use the libc with NYS support. <b>ypbind</b> must run on every machine which has NIS client processes; <b>ypserv</b> may or may not be running on the same node, but must be running somewhere on the network. On startup <b>ypserv</b> parses the file /etc/ypserv.conf.</p> <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--debug </b>[<i>path</i>]</p>
<p>Causes the server to run in debugging mode. Normally, <b>ypserv</b> reports only errors (access violations, dbm failures) using the <a href="/docs/linux/man/3-syslog/">syslog</a>(3) facility. In debug mode, the server does not background itself and prints extra status messages to stderr for each request that it revceives. <b>path</b> is an optionally parameter. <b>ypserv</b> is using this directory instead of /var/yp</p>
<p><b>-p</b>, <b>--port</b> <i>port</i></p>
<p><b>ypserv</b> will bind itself to this port. This makes it possible to have a router filter packets to the NIS ports, so that access to the NIS server from hosts on the Internet can be restricted.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Prints the version number</p> <h2>SECURITY</h2>
<p>In general, any remote user can issue an RPC to <b>ypserv</b> and retrieve the contents of your NIS maps, if he knows your domain name. To prevent such unauthorized transactions, <b>ypserv</b> supports a feature called <b>securenets</b> which can be used to restrict access to a given set of hosts. At startup <b>ypserv</b> will attempt to load the securenets information from a file called /var/yp/securenets . This file contains entries that consist of a netmask and a network pair separated by white spaces or network/number of bits of netmask entries. One per line. Lines starting with “#” are considered to be comments.</p>
<p>A sample securenets file might look like this:</p>  <pre># allow connections from local host -- necessary
host 127.0.0.1
host ::1
# same as 255.255.255.255 127.0.0.1
#
# allow connections from any host
# on the 131.234.223.0 network
255.255.255.0   131.234.223.0
# allow connections from any host
# between 131.234.214.0 and 131.234.215.255
255.255.254.0   131.234.214.0
# allow some IPv6 connections
FE80::0202:B3FF::/96
# allow IPv6 connections from all machines
::/0</pre>  <p>If <b>ypserv</b> receives a request from an address that fails to match a rule, the request will be ignored and a warning message will be logged. If the /var/yp/securenets file does not exist, <b>ypserv</b> will allow connections from any host.</p>
<p>In the /etc/ypserv.conf you could specify some access rules for special maps and hosts. But it is not very secure, it makes the life only a little bit harder for a potential hacker. If a mapname doesn't match a rule, ypserv will look for the YP_SECURE key in the map. If it exists, ypserv will only allow requests on a reserved port.</p>
<p>For security reasons, ypserv will only accept ypproc_xfr requests for updating maps from the same master server as the old one. This means, you have to reinstall the slave servers if you change the master server for a map.</p> <h2>FILES</h2>
<p>/etc/ypserv.conf</p>
<p>configuration file.</p>
<p>/var/yp/securenets</p>
<p>which hosts are allowed to contact <b>ypserv</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-domainname/">domainname</a></b>(1), <b><a href="/docs/linux/man/1-ypcat/">ypcat</a></b>(1), <b><a href="/docs/linux/man/1-ypmatch/">ypmatch</a></b>(1), <b><a href="/docs/linux/man/5-ypserv-conf/">ypserv.conf</a></b>(5), <b><a href="/docs/linux/man/5-netgroup/">netgroup</a></b>(5), <b><a href="/docs/linux/man/8-makedbm/">makedbm</a></b>(8), <b><a href="/docs/linux/man/8-revnetgroup/">revnetgroup</a></b>(8), <b><a href="/docs/linux/man/8-ypinit/">ypinit</a></b>(8), <b><a href="/docs/linux/man/8-yppoll/">yppoll</a></b>(8), <b><a href="/docs/linux/man/8-yppush/">yppush</a></b>(8), <b><a href="/docs/linux/man/8-ypset/">ypset</a></b>(8), <b>ypwhich</b>(8), <b><a href="/docs/linux/man/8-ypxfr/">ypxfr</a></b>(8), <b><a href="/docs/linux/man/8-rpc-ypxfrd/">rpc.ypxfrd</a></b>(8)</p>
<p>The Network Information Service (NIS) was formerly known as Sun Yellow Pages (YP). The functionality of the two remains the same; only the name has changed. The name Yellow Pages is a registered trademark in the United Kingdom of British Telecommunications plc, and may not be used without permission.</p> <h2>AUTHOR</h2>
<p><b>ypserv</b> was written by Peter Eriksson &lt;pen@lysator.liu.se&gt;. Thorsten Kukuk &lt;kukuk@linux-nis.org&gt; added support for master/slave server and is the new Maintainer.</p>
