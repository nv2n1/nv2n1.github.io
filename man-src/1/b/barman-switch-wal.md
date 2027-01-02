---
title: "barman-switch-wal(1)"
name: "barman-switch-wal"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-switch-wal/"
description: "barman-switch-wal – Barman Sub-Commands"
---

<p>barman-switch-wal – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>switch-wal
    [ --archive ]
    [ --archive-timeout ]
    [ --force ]
    [ { -h | --help } ]
    SERVER_NAME [ SERVER_NAME ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Execute <b>pg_switch_wal()</b> on the target server (Postgres versions 10 and later) or <b>pg_switch_xlog()</b> (for Postgres versions 8.3 to 9.6).</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>--archive</b></b></dt> 
<dd>Waits for one WAL file to be archived. If no WAL file is archived within a specified time (default: <b>30</b> seconds), Barman will terminate with a failure exit code. This option is also available on standby servers.</dd> 
<dt><b><b>--archive-timeout</b></b></dt> 
<dd>Specify the amount of time in seconds (default: <b>30</b> seconds) that the archiver will wait for a new WAL file to be archived before timing out. This option is also available on standby servers.</dd> 
<dt><b><b>--force</b></b></dt> 
<dd>Forces the switch by executing a CHECKPOINT before <b>pg_switch_wal()</b>. <p><b>Note:</b></p> </dd>
</dl> <p>Running a CHECKPOINT may increase I/O load on the Postgres server, so use this option cautiously.</p><dl> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
