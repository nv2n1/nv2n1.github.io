---
title: "ypxfr(8)"
name: "ypxfr"
section: "8"
letter: "y"
url: "/docs/linux/man/8-ypxfr/"
description: "ypxfr – transfer NIS database from remote server to local host"
---

<p>ypxfr – transfer NIS database from remote server to local host</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/yp/ypxfr [-f] [-c] [-d target domain] [-h source host] [-s source domain] [-C taskid program-number host port] [-p yp_path] mapname...</code></pre><h2>DESCRIPTION</h2>
<p><b>ypxfr</b> copies an NIS database from one NIS server to the local host by using the NIS service. <b>ypxfr</b> is generally invoked by <b>ypinit</b> or by <b>ypserv,</b> when <b>ypserv</b> receives a map transfer request from <b>yppush.</b> It creates a temporary map in the directory /var/yp/domain (this directory must already exist; <i>domain</i> is the default domainname for the local host), fills it by getting the map's entries and fetches the map parameters (master and order number). If the transfer was successful, the old version of the map will be deleted and the temporary copy will be moved into its place. Then, <b>ypxfr</b> will attempt to send a &quot;clear current map&quot; request to the local <b>ypserv.</b></p>
<p>If run interactively, <b>ypxfr</b> writes its output to stderr. However, if it is invoked without a controlling terminal, it will log the output to syslog.</p>
<p><b>ypxfr</b> is used primarily in environments where several NIS servers are in use. For all maps, you have a NIS master server, which maintains a canonical copy of the NIS map, and all the other servers, the NIS slaves, copy the new version of the map from the master whenever a update was made. Normally, you have one NIS master for all maps.</p>
<p>In order to maintain consistency across all NIS servers, <b>ypxfr</b> can be run periodically in a <b>cron</b> job. Maps which change infrequently need only be updated once a day (preferably late at night when system usage is lowest), where those with frequent changes (such as <i>passwd.byname</i> and <i>passwd.byuid )</i> should be updated perhaps once every hour. Examples are in /usr/lib/yp: ypxfr_1perday, ypxfr_2perday, and <b>ypxfr_1perhour.</b> They can serve as reasonable first cuts.</p>
<p>Normally all updates should be propagated by <b>yppush</b> when /var/yp/Makefile is run on the NIS master server, however it is a good practice on large networks where possible outages could cause NIS slaves to fall out of sync with the master.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<p><b>-f</b></p>
<p>Force a map transfer. Normally, <b>ypxfr</b> will not transfer a map if it determines that the NIS master's copy is not newer than the existing copy already on the local host. This flag forces a transfer regardless of which server's version is more recent.</p>
<p><b>-c</b></p>
<p>Do not send a &quot;clear current map&quot; request to the <b>ypserv</b> process running on the local host. This flag is normally used when invoking <b>ypxfr</b> by <b>ypinit</b> or if <b>ypserv</b> is not running locally at the time you are running <b>ypxfr.</b> Otherwise, <b>ypxfr</b> will complain that it cannot talk to the local <b>ypserv,</b> and the transfer will fail.</p>
<p><b>-d</b><i> domain</i></p>
<p>Specify a domain other than the default NIS domain.</p>
<p><b>-h</b><i> source host</i></p>
<p>Get the map from <i>host</i>, regardless of what the map says the master is. If <i>host</i> is not specified, <b>ypxfr</b> asks the NIS service for the name of the master, and tries to get the map from there. This option is used to insure that ypxfr only copies maps from the NIS master server.</p>
<p><b>-s</b><i> source domain</i></p>
<p>Specify a source domain from which to transfer a map that should be the same across domains.</p>
<p><b>-C</b><i> taskid progam-number host port</i></p>
<p>This option is <b>only</b> for use by <b>ypserv .</b> When <b>ypserv</b> invokes <b>ypxfr</b>, it specifies that <b>ypxfr</b> should call back a <b>yppush</b> process at the host with IP address or name <i>host</i>, registered as program number <i>progam-number</i>, listening on port <i>port</i>, and waiting for a response to transaction <i>taskid</i>.</p>
<p><b>-p</b><i> yp_path</i></p>
<p>Change the directory for the maps to <i>yp_path/[domainname]/</i>, the default is /var/yp/[domainname].</p>
<p><i>mapname</i></p>
<p>One or more names of the map to transfer.</p> <h2>FILES</h2>
<p>/var/yp/[domainname]/[maps]</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8), <b><a href="/docs/linux/man/8-yppush/">yppush</a></b>(8), <b><a href="/docs/linux/man/8-ypinit/">ypinit</a></b>(8), <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8), <b><a href="/docs/linux/man/5-crontab/">crontab</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;</p>
