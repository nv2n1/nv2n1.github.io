---
title: "barman-sync-info(1)"
name: "barman-sync-info"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-sync-info/"
description: "barman-sync-info – Barman Sub-Commands"
---

<p>barman-sync-info – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>sync-info
    [ { -h | --help } ]
    [ --primary ]
    SERVER_NAME [ LAST_WAL [ LAST_POS ] ]</code></pre><h2>DESCRIPTION</h2>
<p>Gather information about the current status of a Barman server for synchronization purposes.</p>
<p>This command returns a JSON output for a server that includes: all successfully completed backups, all archived WAL files, the configuration, the last WAL file read from <b>xlog.db</b>, and its position within the file.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>LAST_WAL</b></b></dt> 
<dd>Instructs sync-info to skip any WAL files that precede the specified file (for incremental synchronization).</dd> 
<dt><b><b>LAST_POS</b></b></dt> 
<dd>Hint for quickly positioning in the <b>xlog.db</b> file (for incremental synchronization).</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--primary</b></b></dt> 
<dd>Execute the sync-info on the primary node (if set).</dd>
</dl><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
