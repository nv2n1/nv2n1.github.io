---
title: "bup-import-rdiff-backup(1)"
name: "bup-import-rdiff-backup"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-import-rdiff-backup/"
description: "bup-import-rdiff-backup – import a rdiff-backup archive"
---

<p>bup-import-rdiff-backup – import a rdiff-backup archive</p> <h2>SYNOPSIS</h2>
<pre><code>bup import-rdiff-backup [-n]</code></pre><h2>DESCRIPTION</h2>
<p>bup import-rdiff-backup imports a rdiff-backup archive. The timestamps for the backups are preserved and the path to the rdiff-backup archive is stripped from the paths.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-n, --dry-run</dt> 
<dd>don’t do anything just print out what would be done</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>$ bup import-rdiff-backup /.snapshots legacy-rdiff-backup
    </pre> </dd>
</dl> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Zoran Zaric <a href="mailto:zz@zoranzaric.de">zz@zoranzaric.de</a>.</p>
