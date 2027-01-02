---
title: "oxigraph-backup(1)"
name: "oxigraph-backup"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oxigraph-backup/"
description: "oxigraph-backup – Create a database backup into a target directory"
---

<p>oxigraph-backup – Create a database backup into a target directory</p> <h2>SYNOPSIS</h2>
<pre><code>oxigraph backup &lt;-l|--location&gt; &lt;-d|--destination&gt; [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Create a database backup into a target directory</p>
<p>After its creation, the backup is usable a separated Oxigraph database and operates independently of the original database.</p>
<p>If the target directory is in the same file system as the current database, the database content will not be fully copied, but hard links will be used to point to the original database immutable snapshots. This allows cheap regular backups.</p>
<p>If you want to move your data to another RDF storage system, you should use the dump operation instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b>, <b>--location</b> <i>&lt;LOCATION&gt;</i></dt> 
<dd>Directory in which Oxigraph data are persisted</dd> 
<dt><b>-d</b>, <b>--destination</b> <i>&lt;DESTINATION&gt;</i></dt> 
<dd>Directory in which the backup will be written</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
