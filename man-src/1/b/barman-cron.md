---
title: "barman-cron(1)"
name: "barman-cron"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-cron/"
description: "barman-cron – Barman Sub-Commands"
---

<p>barman-cron – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>cron
    [ { -h | --help } ]
    [ --keep-descriptors ]</code></pre><h2>DESCRIPTION</h2>
<p>Carry out maintenance tasks, such as enforcing retention policies or managing WAL files.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--keep-descriptors</b></b></dt> 
<dd>Keep the ^stdout^ and ^stderr^ streams of the Barman subprocesses connected to the main process. This is especially useful for Docker-based installations.</dd>
</dl><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
