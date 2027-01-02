---
title: "barman-replication-status(1)"
name: "barman-replication-status"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-replication-status/"
description: "barman-replication-status – Barman Sub-Commands"
---

<p>barman-replication-status – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>replication-status
    [ { -h | --help } ]
    [ --minimal ]
    [ --source { backup-host | wal-host } ]
    [ --target { hot-standby | wal-streamer | all } ]
    SERVER_NAME [ SERVER_NAME ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Display real-time information and status of any streaming clients connected to the specified server. Specify <b>all</b> shortcut to display information for all configured servers.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--minimal</b></b></dt> 
<dd>Machine readable output.</dd> 
<dt><b><b>--source</b></b></dt> 
<dd>The possible values are:</dd>
</dl> <ul> <li><b>backup-host</b> (default): List clients using the backup connection information for a server.</li> <li><b>wal-host</b>: List clients using the WAL streaming connection information for a server.</li>
</ul>
<dl> 
<dt><b><b>--target</b></b></dt> 
<dd>The possible values are:</dd>
</dl> <ul> <li><b>hot-standby</b>: List only hot standby servers.</li> <li><b>wal-streamer</b>: List only WAL streaming clients, such as <b>pg_receivewal</b>.</li> <li><b>all</b> (default): List all streaming clients.</li>
</ul>
<h2>SHORTCUTS</h2>
<p>Use shortcuts instead of <b>SERVER_NAME</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>All available servers</td> </tr>
</table> <h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
