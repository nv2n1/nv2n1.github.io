---
title: "bup-import-duplicity(1)"
name: "bup-import-duplicity"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-import-duplicity/"
description: "bup-import-duplicity – import duplicity backups"
---

<p>bup-import-duplicity – import duplicity backups</p> <h2>WARNING</h2>
<p>bup-import-duplicity is <b>EXPERIMENTAL</b> (proceed with caution)</p> <h2>SYNOPSIS</h2>
<pre><code>bup import-duplicity [-n] &lt;source-url&gt; &lt;save-name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>bup import-duplicity imports all of the duplicity backups at source-url into bup via bup save -n save-name. The bup saves will have the same timestamps (via bup save --date) as the original backups.</p>
<p>Because this command operates by restoring each duplicity backup to a temporary directory, the extent to which the metadata is preserved will depend on the characteristics of the underlying filesystem, whether or not you run import-duplicity as root (or under <a href="/docs/linux/man/1-fakeroot/">fakeroot</a>(1)), etc.</p>
<p>Note that this command will use <a href="https://docs.python.org/3/library/tempfile.html#tempfile.mkdtemp">mkdtemp</a> to create temporary directories, which means that it should respect any TEMPDIR, TEMP, or TMP environment variable settings. Make sure that the relevant filesystem has enough space for the largest duplicity backup being imported.</p>
<p>Since all invocations of duplicity use a temporary --archive-dir, import-duplicity should not affect ~/.cache/duplicity.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-n, --dry-run</dt> 
<dd>don’t do anything; just print out what would be done</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>$ bup import-duplicity file:///duplicity/src/ legacy-duplicity
    </pre> </dd>
</dl> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Zoran Zaric <a href="mailto:zz@zoranzaric.de">zz@zoranzaric.de</a>, Rob Browning <a href="mailto:rlb@defaultvalue.org">rlb@defaultvalue.org</a>.</p>
