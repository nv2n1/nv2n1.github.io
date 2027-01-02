---
title: "borg2-benchmark-crud(1)"
name: "borg2-benchmark-crud"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-benchmark-crud/"
description: "borg-benchmark-crud – Benchmark Create, Read, Update, Delete for archives."
---

<p>borg-benchmark-crud - Benchmark Create, Read, Update, Delete for archives.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] benchmark crud [options] PATH</code></pre><h2>DESCRIPTION</h2>
<p>This command benchmarks borg CRUD (create, read, update, delete) operations.</p>
<p>It creates input data below the given PATH and backs up this data into the repository given via -r/--repo (or the BORG_REPO environment variable). The repository must already exist (it could be a fresh empty repo or an existing repo, the command will create / read / update / delete some archives named borg-benchmark-crud* there.</p>
<p>Make sure you have free space there; you will need about 1 GB each (+ overhead).</p>
<p>If your repository is encrypted and borg needs a passphrase to unlock the key, use:</p> 
<pre>BORG_PASSPHRASE=mysecret borg -r REPO benchmark crud PATH
</pre>
<p>Measurements are done with different input file sizes and counts. The file contents are very artificial (either all zero or all random), thus the measurement results do not necessarily reflect performance with real data. Also, due to the kind of content used, no compression is used in these benchmarks.</p> <dl> 
<dt><b>C- == borg create (1st archive creation, no compression, do not use files cache)</b></dt> 
<dd>C-Z- == all-zero files. full dedup, this is primarily measuring reader/chunker/hasher. C-R- == random files. no dedup, measuring throughput through all processing stages.</dd> 
<dt><b>R- == borg extract (extract archive, dry-run, do everything, but do not write files to disk)</b></dt> 
<dd>R-Z- == all zero files. Measuring heavily duplicated files. R-R- == random files. No duplication here, measuring throughput through all processing stages, except writing to disk.</dd> 
<dt><b>U- == borg create (2nd archive creation of unchanged input files, measure files cache speed)</b></dt> 
<dd>The throughput value is kind of virtual here, it does not actually read the file. U-Z- == needs to check the 2 all-zero chunks' existence in the repo. U-R- == needs to check existence of a lot of different chunks in the repo.</dd> 
<dt><b>D- == borg delete archive (soft-delete the last remaining archive, measure deletion)</b></dt> 
<dd>Deletion only removes the archive from the archives list, it does not free any repository space - that is what borg compact does (not measured here). D-Z- == all-zero files archive. D-R- == random files archive.</dd>
</dl><p>Please note that there might be quite some variance in these measurements. Try multiple measurements and having a otherwise idle machine (and network, if you use it).</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>PATH</b></dt> 
<dd>path where to create benchmark input data</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--json-lines</b></dt> 
<dd>Format output as JSON Lines.</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
