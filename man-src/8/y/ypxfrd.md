---
title: "ypxfrd(8)"
name: "ypxfrd"
section: "8"
letter: "y"
url: "/docs/linux/man/8-ypxfrd/"
description: "rpc.ypxfrd – NIS map transfer server"
---

<p>rpc.ypxfrd – NIS map transfer server</p> <h2>SYNOPSIS</h2>
<p>/usr/sbin/rpc.ypxfrd [-d path] [-p port] [--debug]</p><p>/usr/sbin/rpc.ypxfrd --version</p><h2>DESCRIPTION</h2>
<p><b>rpc.ypxfrd</b> is used for speed up the transfer of very large NIS maps from a NIS master to the NIS slave server. If a NIS slave server receives a message that there is a new map, it will start <b>ypxfr</b> for transfering the new map. <b>ypxfr</b> will read the contents of a map from the master server using the <b>yp_all</b>() function.</p>
<p>The <b>rpc.ypxfrd</b> server speeds up the transfer process by allowing NIS slave servers to simply copy the master servers map files rather than building their own from scratch. <b>rpc.ypxfrd</b> uses an RPC-based file transfer protocol.</p>
<p>If the on-disk format of the database on both machines is not the same, <b>rpc.ypxfrd</b> will refuse to send the data and <b>ypxfr</b> will fallback to <b>yp_all</b>() and fetch every single entry alone.</p>
<p><b>rpc.ypxfrd</b> could be started by inetd. But since it starts very slowly, it should be started after <b>ypserv</b> from <b>/etc/init.d/ypxfrd</b>.</p> <h2>OPTIONS</h2>
<p><b>--debug</b></p>
<p>Causes the server to run in debugging mode. In debug mode, the server does not background itself and prints extra status messages to stderr for each request that it revceives.</p>
<p><b>-d</b> <i>path</i></p>
<p><b>rpc.ypxfrd</b> is using this directory instead of /var/yp.</p>
<p><b>-p</b> <i>port</i></p>
<p><b>rpc.ypxfrd</b> will bind itself to this port, which makes it possible to have a router filter packets to the NIS ports. This can restricted the access to the NIS server from hosts on the Internet.</p>
<p><b>--version</b></p>
<p>Prints the version number</p> <h2>SECURITY</h2>
<p><b>rpc.ypxfrd</b> uses the same functions for checking a host as <b>ypserv</b>. At first, <b>rpc.ypxfrd</b> will check a request from an address with /var/yp/securenets or the tcp wrapper. If the host is allowed to connect to the server, <b>rpc.ypxfrd</b> will uses the rules from /etc/ypserv.conf to check the requested map. If a mapname doesn't match a rule, <b>rpc.ypxfrd</b> will look for the YP_SECURE key in the map. If it exists, <b>rpc.ypxfrd</b> will only allow requests on a reserved port.</p> <h2>NOTES</h2>
<p>The FreeBSD <b>ypxfrd</b> protocol is not compatible with that used by SunOS. This is unfortunate but unavoidable: SUNs protocol is not freely available, and even if it were it would probably not be useful since the SunOS NIS v2 implementation uses the original ndbm package for its map databases whereas the other implementation uses GNU DBM or Berkeley DB. These packages uses vastly different file formats. Furthermore, ndbm and gdbm are byte-order and word width sensitive and not very smart about it, meaning that a gdbm or ndbm database created on a big endian or 64bit system cannot be read on a little endian or 32bit system. The FreeBSD <b>ypxfrd</b> protocol checks, if both, master and slave, uses the same database packages and, if necessary, the byte order of the system.</p> <h2>FILES</h2>
<p>/etc/ypserv.conf</p>
<p>Configuration file for options and access rights</p>
<p>/var/yp/securenets</p>
<p>Configuration file for access rights</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8), <b><a href="/docs/linux/man/8-makedbm/">makedbm</a></b>(8), <b><a href="/docs/linux/man/8-yppush/">yppush</a></b>(8), <b><a href="/docs/linux/man/8-ypxfr/">ypxfr</a></b>(8)</p> <h2>AUTHOR</h2>
<p>ypxfrd protocol and FreeBSD Implementation: Bill Paul &lt;wpaul@ctr.columbia.edu&gt;</p>
<p>Linux Implementation: Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;</p>
