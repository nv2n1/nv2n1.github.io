---
title: "borg2-info(1)"
name: "borg2-info"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-info/"
description: "borg-info – Show archive details such as disk space used"
---

<p>borg-info - Show archive details such as disk space used</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] info [options] [NAME]</code></pre><h2>DESCRIPTION</h2>
<p>This command displays detailed information about the specified archive.</p>
<p>The original size shown here is the total size of the archive's source data (uncompressed, counting duplicate content per occurrence).</p>
<p>Deduplicated sizes are not shown here (computing them per archive is expensive). <b>borg create --stats</b> (also with <b>--json</b>) reports the deduplicated size of the archive it has just created. For the deduplicated size of a set of archives, use <b>borg analyze</b>; for the repository-wide deduplicated size, use <b>borg compact --stats</b>.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>NAME</b></dt> 
<dd>specify the archive name</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--json</b></dt> 
<dd>format output as JSON</dd>
</dl><h3>Archive filters</h3> <dl> 
<dt><b>-a</b><i> PATTERN,<b></b></i><b><b> --match-archives</b></b><i><b> PATTERN</b></i></dt> 
<dd>only consider archives matching all patterns. See &quot;borg help match-archives&quot;.</dd> 
<dt><b>--sort-by</b><i> KEYS</i></dt> 
<dd>Comma-separated list of sorting keys; valid keys are: timestamp, archive, name, id, tags, host, user; default is: timestamp</dd> 
<dt><b>--first</b><i> N</i></dt> 
<dd>consider the first N archives after other filters are applied</dd> 
<dt><b>--last</b><i> N</i></dt> 
<dd>consider the last N archives after other filters are applied</dd> 
<dt><b>--oldest</b><i> TIMESPAN</i></dt> 
<dd>consider archives between the oldest archive's timestamp and (oldest + TIMESPAN), e.g., 7d or 12m.</dd> 
<dt><b>--newest</b><i> TIMESPAN</i></dt> 
<dd>consider archives between the newest archive's timestamp and (newest - TIMESPAN), e.g., 7d or 12m.</dd> 
<dt><b>--older</b><i> TIMESPAN</i></dt> 
<dd>consider archives older than (now - TIMESPAN), e.g., 7d or 12m.</dd> 
<dt><b>--newer</b><i> TIMESPAN</i></dt> 
<dd>consider archives newer than (now - TIMESPAN), e.g., 7d or 12m.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>$ borg info aid:059743db
Archive name: source-backup
Archive fingerprint: 059743db538840c04ee323673ac579d0b5433f2741c41f9643975df6370474f0
Comment:
Hostname: host
Username: user
Tags:
Time (nominal): Fri, 2026-08-28 12:25:52 +0200
Time (start): Fri, 2026-08-28 12:25:52 +0200
Time (end): Fri, 2026-08-28 12:25:52 +0200
Duration: 0.006 seconds
Command line: /usr/bin/borg -r /path/to/repo create source-backup src
Working Directory: /home/user
Number of files: 3
Original size: 3.00 MB
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-list/">borg-list</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-diff/">borg-diff</a>(1)</i>, <i>borg-repo-info(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
