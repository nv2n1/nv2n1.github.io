---
title: "barman-receive-wal(1)"
name: "barman-receive-wal"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-receive-wal/"
description: "barman-receive-wal – Barman Sub-Commands"
---

<p>barman-receive-wal – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>receive-wal
    [ --create-slot ]
    [ --if-not-exists ]
    [ --drop-slot ]
    [ { -h | --help } ]
    [ --reset ]
    [ --stop ]
    SERVER_NAME</code></pre><h2>DESCRIPTION</h2>
<p>Initiate the streaming of transaction logs for a server. This process uses <b>pg_receivewal</b> or <b>pg_receivexlog</b> to receive WAL files from Postgres servers via the streaming protocol.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>--create-slot</b></b></dt> 
<dd>Create the physical replication slot configured with the <b>slot_name</b> configuration parameter.</dd> 
<dt><b><b>--if-not-exists</b></b></dt> 
<dd>Do not error out when <b>--create-slot</b> is specified and a slot with the specified name already exists.</dd> 
<dt><b><b>--drop-slot</b></b></dt> 
<dd>Drop the physical replication slot configured with the <b>slot_name</b> configuration parameter.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--reset</b></b></dt> 
<dd>Reset the status of <b>receive-wal</b>, restarting the streaming from the current WAL file of the server.</dd> 
<dt><b><b>--stop</b></b></dt> 
<dd>Stop the process for the server.</dd>
</dl><p><b>Warning:</b></p> <p>The <b>--stop</b> option for the <b>barman receive-wal</b> command will be obsoleted in a future release. Users should favor using the terminate-process command instead, which is the new way of handling this feature.</p><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
