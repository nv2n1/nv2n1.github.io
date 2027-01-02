---
title: "bd_pgsql_purge(8)"
name: "bd_pgsql_purge"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bd_pgsql_purge/"
description: "bd_pgsql_purge – summarizer script for bandwidthd (postgresql mode)"
---

<p>bd_pgsql_purge – summarizer script for bandwidthd (postgresql mode)</p> <h2>DESCRIPTION</h2>
<p>This program generatet the SQL code that should be run in certain intervals to summarize the data collected by bandwidthd (in postgresql mode) and purge the detailed records. The program itself only generates the SQL code. You need to feed it to your postgresql server yourself, which can be done by piping the output to the psql program. Adding a crontab script that runs weekly and cleans up the database is recommended.</p> <h2>FILES</h2>
<pre>/usr/sbin/bd_pgsql_purge		- the script to generate sql code
/etc/cron.weekly/bandwidthd-pgsql	- default schedule for bd_pgsql_purge</pre> <h2>SEE ALSO</h2>
<p>bandwidthd(8) bandwidthd.conf(5) <a href="/docs/linux/man/1-psql/">psql</a>(1)</p>
<p>Furter information available at the website: <br/> <i>http://bandwidthd.sourceforge.net</i></p> <h2>AUTHOR</h2>
<p>This manual page was written by Andreas Henriksson &lt;andreas@fatal.se&gt;, for the Debian GNU/Linux system.</p>
