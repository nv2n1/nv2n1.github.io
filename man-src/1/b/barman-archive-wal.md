---
title: "barman-archive-wal(1)"
name: "barman-archive-wal"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-archive-wal/"
description: "barman-archive-wal – Barman Sub-Commands"
---

<p>barman-archive-wal – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>archive-wal
    [ { -h | --help } ]
    SERVER_NAME</code></pre><h2>DESCRIPTION</h2>
<p>Fetch WAL files received from either the standard <b>archive_command</b> or streaming replication with <b>pg_receivewal</b> and store them in the server's WAL archive. If you have enabled <b>compression</b> in the configuration file, the WAL files will be compressed before they are archived.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
