---
title: "borg2-compact(1)"
name: "borg2-compact"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-compact/"
description: "borg-compact – Collects garbage in the repository."
---

<p>borg-compact - Collects garbage in the repository.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] compact [options]</code></pre><h2>DESCRIPTION</h2>
<p>Free repository space by deleting unused chunks.</p>
<p><b>borg compact</b> analyzes all existing archives to determine which repository objects are actually used (referenced). It then deletes all unused objects from the repository to free space.</p>
<p>Unused objects may result from:</p> <ul> <li>use of <b>borg delete</b> or <b>borg prune</b></li> <li>interrupted backups (consider retrying the backup before running compact)</li> <li>backups of source files that encountered an I/O error mid-transfer and were skipped</li> <li>corruption of the repository (e.g., the archives directory lost entries; see notes below)</li>
</ul><p><b>borg compact</b> reclaims objects the chunk index knows about, plus redundant copies of indexed chunks (e.g. written by concurrent backups) that it finds while rewriting a pack. Other bytes no index entry covers, such as packs left behind by a backup that crashed before recording its objects, are re-indexed by <b>borg check --repair</b> and reclaimed by the next <b>borg compact</b>.</p>
<p><b>borg compact</b> does not rewrite or merge packs that <b>borg check</b> recorded as corrupt and warns about them. <b>borg check --repair --verify-data</b> deletes the corrupt chunks by rewriting their packs. It does not remove damage outside any chunk (e.g. bytes appended to a pack): a pack with such damage and no corrupt chunk stays recorded corrupt and <b>borg compact</b> warns about it on every run, a pack that also has a corrupt chunk is rewritten with that damage copied into the new pack (refs #10026).</p>
<p>You usually do not want to run <b>borg compact</b> after every write operation, but either regularly (e.g., once a month, possibly together with <b>borg check</b>) or when disk space needs to be freed.</p>
<p>Compacting anything rewrites the whole chunk index and invalidates every client's cached copy of it, so <b>borg compact</b> only acts when the gain is worth that cost:</p> <ul> <li>All-packs gate: it drops or rewrites packs only when the space they would free reaches <b>--threshold</b> divided by 5 percent (2% at the default threshold) of the total pack size. Below that floor it leaves the repository (and the chunk index) untouched. Use <b>--threshold 0</b> to disable the gate and always compact.</li> <li>Tiny-pack merging: incremental backups tend to leave one small, fully-used pack per run. <b>borg compact</b> combines such tiny packs into larger ones, but only once their combined size is large enough to fill at least one full-size pack, so a merge always produces a pack that will not be a merge candidate again.</li>
</ul><p><b>Important:</b></p>
<p>After compacting, it is no longer possible to use <b>borg undelete</b> to recover previously soft-deleted archives.</p>
<p><b>borg compact</b> might also delete data from archives that were &quot;lost&quot; due to archives directory corruption. Such archives could potentially be restored with <b>borg check --find-lost-archives [--repair]</b>, which is slow. You therefore might not want to do that unless there are signs of lost archives (e.g., when seeing fatal errors when creating backups or when archives are missing in <b>borg repo-list</b>).</p>
<p>With <b>--stats</b>, borg additionally reports the on-disk size of the pack files before and after compaction (the reported compression factor is based on that size).</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>-n<i>,</i><b> --dry-run</b></b></dt> 
<dd>do not change the repository, just show what compact would free</dd> 
<dt><b>-s<b>,</b><b> --stats</b></b></dt> 
<dd>print repository size statistics</dd> 
<dt><b>--threshold</b><i> PERCENT</i></dt> 
<dd>rewrite a pack when at least PERCENT of its bytes are unused; also gates whether to compact at all (see the all-packs gate above), 0 disables that gate (default: 10)</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Free repository disk space by deleting unused chunks (rewriting packs as needed)
$ borg compact
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
