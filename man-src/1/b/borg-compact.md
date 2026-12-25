---
title: "borg-compact(1)"
name: "borg-compact"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-compact/"
description: "borg-compact – compact segment files in the repository"
---

<p>borg-compact - compact segment files in the repository</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] compact [options] [REPOSITORY]</code></pre><h2>DESCRIPTION</h2>
<p>This command frees repository space by compacting segments.</p>
<p>Use this regularly to avoid running out of space - you do not need to use this after each borg command though. It is especially useful after deleting archives, because only compaction will really free repository space.</p>
<p>borg compact does not need a key, so it is possible to invoke it from the client or also from the server.</p>
<p>Depending on the amount of segments that need compaction, it may take a while, so consider using the <b>--progress</b> option.</p>
<p>A segment is compacted if the amount of saved space is above the percentage value given by the <b>--threshold</b> option. If omitted, a threshold of 10% is used. When using <b>--verbose</b>, borg will output an estimate of the freed space.</p>
<p>For maximum compaction, use <b>--threshold 0</b>. This will compact whenever any space can be saved and thus rewrites the most data; it can be much slower on large repositories. Using <b>--threshold 1</b> usually achieves nearly the same result significantly faster. Higher thresholds (e.g. the default 10) trade compaction thoroughness for speed. Note: <b>--threshold 100</b> will effectively compact nothing.</p>
<p>After upgrading borg (server) to 1.2+, you can use <b>borg compact --cleanup-commits</b> to clean up the numerous 17-byte commit-only segments that borg 1.1 did not clean up due to a bug. It is enough to do that once per repository. After cleaning up the commits, borg will also do a normal compaction.</p>
<p>See <i>separate_compaction</i> in Additional Notes for more details.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPOSITORY</b></dt> 
<dd>repository to compact</dd>
</dl><h3>options</h3> <dl> 
<dt><b>-n<i>,</i><b> --dry-run</b></b></dt> 
<dd>do nothing</dd> 
<dt><b>--cleanup-commits</b></dt> 
<dd>cleanup commit-only 17-byte segment files</dd> 
<dt><b>--threshold</b><i> PERCENT</i></dt> 
<dd>set minimum threshold for saved space in PERCENT (Default: 10)</dd>
</dl><h2>EXAMPLES</h2> 
<pre># compact segments and free repo disk space
$ borg compact /path/to/repo
# same as above plus clean up 17-byte commit-only segments
$ borg compact --cleanup-commits /path/to/repo
</pre>
<h2>SEE ALSO</h2>
<p><i>borg-common(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
