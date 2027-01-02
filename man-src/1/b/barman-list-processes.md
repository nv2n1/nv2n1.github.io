---
title: "barman-list-processes(1)"
name: "barman-list-processes"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-list-processes/"
description: "barman-list-processes – Barman Sub-Commands"
---

<p>barman-list-processes – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>list-processes
    [ { -h | --help } ]
    SERVER_NAME</code></pre><h2>DESCRIPTION</h2>
<p>The <b>list-processes</b> sub-command outputs all active subprocesses for a Postgres server. It displays the process identifier (PID) and the corresponding barman task for each active subprocess.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the Postgres server for which to list active subprocesses.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Displays a help message and exits.</dd>
</dl><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
