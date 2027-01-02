---
title: "bup-import-rsnapshot(1)"
name: "bup-import-rsnapshot"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-import-rsnapshot/"
description: "bup-import-rsnapshot – import a rsnapshot archive"
---

<p>bup-import-rsnapshot – import a rsnapshot archive</p> <h2>SYNOPSIS</h2>
<pre><code>bup import-rsnapshot [-n] &lt;path to snapshot_root&gt; [&lt;backuptarget&gt;]</code></pre><h2>SYNOPSIS</h2>
<p>bup import-rsnapshot imports an rsnapshot archive. The timestamps for the backups are preserved and the path to the rsnapshot archive is stripped from the paths.</p>
<p>bup import-rsnapshot either imports the whole archive or imports all backups only for a given backuptarget.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-n, --dry-run</dt> 
<dd>don’t do anything just print out what would be done</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>$ bup import-rsnapshot /.snapshots
$ bup import-rsnapshot /.snapshots host1
    </pre> </dd>
</dl> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Zoran Zaric <a href="mailto:zz@zoranzaric.de">zz@zoranzaric.de</a>.</p>
