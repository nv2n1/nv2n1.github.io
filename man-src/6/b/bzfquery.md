---
title: "bzfquery(6)"
name: "bzfquery"
section: "6"
letter: "b"
url: "/docs/linux/man/6-bzfquery/"
description: "bzfquery – Contact a bzflag server and print the game status"
---

<p>bzfquery – Contact a bzflag server and print the game status</p> <h2>SYNOPSIS</h2>
<pre><code>bzquery [server [port]]</code></pre><h2>DESCRIPTION</h2>
<p>Generate a report to standard output describing the status of a bzflag game. The report includes a player count, team listings, score, and the flags controlling game option and state.</p>
 <h2>OPTIONS</h2>
<p><b>server</b> This is the hostname of the server to query. If this is not specified, bzfquery will default to localhost.</p>
<p><b>port</b> This is the port the BZFlag server is running at. If this is not specified, bzfquery will default to standard port 4053.</p>
 <h2>SEE ALSO</h2>
<p>bzflag(6), bzfs(6), bzadmin(6)</p>
 <h2>AUTHOR</h2>
<p>This manual page is based on <i>misc/bzfquery.pl</i>.</p>
