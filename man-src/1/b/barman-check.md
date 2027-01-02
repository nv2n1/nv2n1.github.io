---
title: "barman-check(1)"
name: "barman-check"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-check/"
description: "barman-check – Barman Sub-Commands"
---

<p>barman-check – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>check
    [ { -h | --help } ]
    [ --nagios ]
    SERVER_NAME [ SERVER_NAME ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Display status information about a server, such as SSH connection, Postgres version, configuration and backup directories, archiving and streaming processes, replication slots, and more. Use <b>all</b> as shortcut to show diagnostic information for all configured servers.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--nagios</b></b></dt> 
<dd>Nagios plugin compatible output.</dd>
</dl><h2>SHORTCUTS</h2>
<p>Use shortcuts instead of <b>SERVER_NAME</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>All available servers</td> </tr>
</table> <h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
