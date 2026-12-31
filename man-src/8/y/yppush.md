---
title: "yppush(8)"
name: "yppush"
section: "8"
letter: "y"
url: "/docs/linux/man/8-yppush/"
description: "yppush – force propagation of changed NIS databases"
---

<p>yppush – force propagation of changed NIS databases</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/yppush [-d domain] [-t timeout] [--parallel # | --port port] [-h host] [-v] mapname...</code></pre><h2>DESCRIPTION</h2>
<p><b>yppush</b> copies updated NIS databases (or maps) from the master NIS server to the slave servers within a NIS domain. It is normally run only on the NIS master by <i>/var/yp/Makefile</i> after the master databases are changed. <i>/var/yp/Makefile</i> does not invoke <b>yppush</b> by default, the <b>NOPUSH=true</b> line must be commented out.</p>
<p><b>yppush</b> first constructs a list of NIS slave servers by reading the NIS map <b>ypservers</b> within the <i>domain.</i> A destination host (or a list of hosts with multiple -h commands) can also be specified on the command line. A &quot;transfer map&quot; request is sent to the NIS server at each slave, along with the information needed by the transfer agent <a href="/docs/linux/man/8-ypxfr/">ypxfr</a>(8) to callback to yppush, which may be printed the result to stderr. Messages are also printed when a transfer is not possible; for instance when the request message is undeliverable.</p>
<p>To specify a port number or use any other <b>yppush</b> options you can edit <i>/var/yp/Makefile</i> directly.</p> <h2>OPTIONS</h2>
<p><b>-d </b><i>domain</i></p>
<p>Specify a particular domain. The NIS domain of the local host system is used by default. If the local host's domain name is not set, the domain name must be specified with this flag.</p>
<p><b>-t </b><i>timeout</i></p>
<p>The timeout flag is used to specify a timeout value in seconds. This timeout controls how long <b>yppush</b> will wait for a response from a slave server before sending a map transfer request to the next slave server in the list. By default, <b>yppush</b> will wait 90 seconds. For big maps, this is not long enough.</p>
<p><b>--parallel</b><i> #</i>,<b> -p </b><i>#</i></p>
<p><b>yppush</b> normally performs transfers serially, meaning that it will send a map transfer request to one slave server and then wait for it to respond before sending the next map transfer request to the next slave server. In environments with many slaves, it is more efficient to initiate several map transfers at once so that the transfers can take place in parallel. It is not possible to run in parallel and assign a fixed port with the <b>--port</b> flag</p>
<p><b>--port </b><i>port</i></p>
<p>specify a port for <b>yppush</b> to listen on. By default, <b>yppush</b> will ask <b>portmap(8)</b> to assign it a random port number. It is not possible to assign a port with this option and run in parallel with the <b>--parallel</b> or <b>-p</b> flag</p>
<p><b>-h </b><i>host</i></p>
<p>The host flag can be used to transfer a map to a user-specified machine or group of machines instead of the list of servers contained in the <b>ypservers</b> map. A list of hosts can be specified by using multiple instances of the <b>-h</b> flag.</p>
<p><b>-v</b></p>
<p>Verbose mode: causes <b>yppush</b> to print debugging messages as it runs. Note specifying this flag twice makes <b>yppush</b> even more verbose.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-domainname/">domainname</a></b>(1), <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8), <b><a href="/docs/linux/man/8-ypxfr/">ypxfr</a></b>(8)</p> <h2>BUGS</h2>
<p>The mechanism for transferring NIS maps in NIS v1 is different that that in NIS version 2. This version of <b>yppush</b> has support for transferring maps to NIS v2 systems only.</p> <h2>AUTHOR</h2>
<p>Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;</p>
