---
title: "barman-list_backups(1)"
name: "barman-list_backups"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-list_backups/"
description: "barman-list_backups – Barman Sub-Commands"
---

<p>barman-list_backups – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>list-backups
    [ { -h | --help } ]
    [ --minimal ]
    SERVER_NAME</code></pre><h2>DESCRIPTION</h2>
<p>Display the available backups for a server. This command is useful for retrieving both the backup ID and the backup type. You can find details about this command in Catalog usage.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--minimal</b></b></dt> 
<dd>Machine readable output.</dd>
</dl><h2>SHORTCUTS</h2>
<p>Use shortcuts instead of <b>SERVER_NAME</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>All available servers</td> </tr>
</table> <h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
