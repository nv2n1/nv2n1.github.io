---
title: "barman-rebuild-xlogdb(1)"
name: "barman-rebuild-xlogdb"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-rebuild-xlogdb/"
description: "barman-rebuild-xlogdb – Barman Sub-Commands"
---

<p>barman-rebuild-xlogdb – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>rebuild-xlogdb
    [ { -h | --help } ]
    SERVER_NAME [ SERVER_NAME ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Rebuild the WAL file metadata for a server (or for all servers using the <b>all</b> shortcut) based on the disk content. The WAL archive metadata is stored in the <b>xlog.db</b> file, with each Barman server maintaining its own copy.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h2>SHORTCUTS</h2>
<p>Use shortcuts instead of <b>SERVER_NAME</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>All available servers</td> </tr>
</table> <h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
