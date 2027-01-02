---
title: "barman-show-servers(1)"
name: "barman-show-servers"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-show-servers/"
description: "barman-show-servers – Barman Sub-Commands"
---

<p>barman-show-servers – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>show-servers
    [ { -h | --help } ]
    SERVER_NAME [ SERVER_NAME ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Display detailed information about a server, including <b>conninfo</b>, <b>backup_directory</b>, <b>wals_directory</b>, <b>archive_command</b>, and many more. To view information about all configured servers, specify the <b>all</b> shortcut instead of the server name.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h2>SHORTCUTS</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>All available servers</td> </tr>
</table> <h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
