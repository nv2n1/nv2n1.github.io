---
title: "ypinit(8)"
name: "ypinit"
section: "8"
letter: "y"
url: "/docs/linux/man/8-ypinit/"
description: "ypinit – NIS database install and build program"
---

<p>ypinit – NIS database install and build program</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/yp/ypinit [-m] [-s master_name]</code></pre><h2>DESCRIPTION</h2>
<p><b>ypinit</b> builds the domain subdirectory of /var/yp for the current default domain. After building the domain subdirectory, <b>ypinit</b> builds a complete set of administrative maps for your system and places them in this directory. The first map created by <b>ypinit -m</b> is the ypservers map. You should run it as root on the hosts, which should be the master ypserver.You should have only one master server per NIS domain.</p>
<p>All databases are built from scratch, either from information available to the program at runtime, or from the ASCII data base files in /etc. These files are listed below under FILES.</p>
<p>An NIS database on a slave server is set up by copying an existing database from a running server. The <b>master_name</b> argument should be the hostname of an NIS server (either the master server for all the maps, or a server on which the data base is up-to-date and stable).</p> <h2>OPTIONS</h2>
<p><b>-m</b></p>
<p>If the local host is the NIS master.</p>
<p><b>-s</b></p>
<p>Set up a slave server with the database from <i>master_name</i></p> <h2>FILES</h2>
<p>/etc/passwd, /etc/group, /etc/hosts, /etc/networks, /etc/services, /etc/protocols, /etc/netgroup, /etc/rpc</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-makedbm/">makedbm</a></b>(8), <b><a href="/docs/linux/man/8-revnetgroup/">revnetgroup</a></b>(8), <b><a href="/docs/linux/man/8-yppush/">yppush</a></b>(8), <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8), <b><a href="/docs/linux/man/8-ypxfr/">ypxfr</a></b>(8)</p> <h2>BUGS</h2>
<p>There is no good error handling at the moment.</p> <h2>AUTHOR</h2>
<p>Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;</p>
