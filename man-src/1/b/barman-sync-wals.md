---
title: "barman-sync-wals(1)"
name: "barman-sync-wals"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-sync-wals/"
description: "barman-sync-wals – Barman Sub-Commands"
---

<p>barman-sync-wals – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>sync-wals
    [ { -h | --help } ]
    SERVER_NAME</code></pre><h2>DESCRIPTION</h2>
<p>This command synchronizes a passive node with its primary by copying all archived WAL files from the server node. It is available only for passive nodes and utilizes the <b>primary_ssh_command</b> option to establish a secure connection with the primary node.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
