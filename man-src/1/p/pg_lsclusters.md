---
title: "pg_lsclusters(1)"
name: "pg_lsclusters"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_lsclusters/"
description: "pg_lsclusters – show information about all PostgreSQL clusters"
---

<p>pg_lsclusters – show information about all PostgreSQL clusters</p> <h2>SYNOPSIS</h2>
<pre><code>pg_lsclusters [options] [version [cluster]]</code></pre><h2>DESCRIPTION</h2>
<p>This command list the status and some configuration details of all clusters. If a version and optionally a cluster name are given, only these are shown.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--no-header</b></dt> 
<dd>Do not print the column header line.</dd> 
<dt><b>-j</b>, <b>--json</b></dt> 
<dd>Output information in JSON format. Needs JSON.pm installed. (Debian package: libjson-perl)</dd> 
<dt><b>-s</b>, <b>--start-conf</b></dt> 
<dd>Include <i>start.conf</i> information in status column.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage help.</dd>
</dl> <h2>NOTES</h2>
<p>The cluster status is shown as <b>online</b> or <b>down</b>. If a <i>recovery.conf</i> file is found in the data directory, <b>,recovery</b> is appended. The latter needs read access to the data directory, which only root and the cluster owner have.</p>
<p>The output lines are colored green and red to indicate the cluster status visually.</p> <h2>AUTHOR</h2>
<p>Martin Pitt &lt;mpitt@debian.org&gt;</p>
