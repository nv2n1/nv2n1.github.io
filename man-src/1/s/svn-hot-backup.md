---
title: "svn-hot-backup(1)"
name: "svn-hot-backup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svn-hot-backup/"
description: "svn-hot-backup – perform a \"hot\" backup of a Berkeley DB repository."
---

<p>svn-hot-backup – perform a &quot;hot&quot; backup of a Berkeley DB repository.</p> <h2>SYNOPSIS</h2>
<pre><code>svn-hot-backup [--archive-type=type] repos_path backup_dir</code></pre><h2>DESCRIPTION</h2>
<p><b>svn-hot-backup</b> performs a &quot;hot&quot; backup of a Subversion BDB repository, and cleans old logfiles after the backup completes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--archive-type=gz</b></dt> 
 
<dt><b>--archive-type=bz2</b></dt> 
 
<dt><b>--archive-type=zip</b></dt> 
<dd>Create a compressed archive of the backup, in <i>.tar.gz</i>, <i>.tar.bz2</i>, or <i>.zip</i> format respectively.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this help message and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Voluntary contributions made by many individuals. Copyright © 2006 CollabNet.</p>
