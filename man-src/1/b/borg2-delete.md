---
title: "borg2-delete(1)"
name: "borg2-delete"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-delete/"
description: "borg-delete – Deletes archives."
---

<p>borg-delete - Deletes archives.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] delete [options] [NAME]</code></pre><h2>DESCRIPTION</h2>
<p>This command soft-deletes archives from the repository.</p>
<p>Important:</p> <ul> <li>The delete command will only mark archives for deletion (&quot;soft-deletion&quot;), repository disk space is <b>not</b> freed until you run <b>borg compact</b>.</li> <li>You can use <b>borg undelete</b> to undelete archives, but only until you run <b>borg compact</b>.</li>
</ul><p>When in doubt, use <b>--dry-run --list</b> to see what would be deleted.</p>
<p>You can delete multiple archives by specifying a match pattern using the <b>--match-archives PATTERN</b> option (for more information on these patterns, see &quot;borg help match-archives&quot;).</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>NAME</b></dt> 
<dd>specify the archive name</dd>
</dl><h3>options</h3> <dl> 
<dt><b>-n<i>,</i><b> --dry-run</b></b></dt> 
<dd>do not change the repository</dd> 
<dt><b>--list</b></dt> 
<dd>output a verbose list of archives</dd>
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
<pre># Delete all backup archives named &quot;kenny-files&quot;:
$ borg delete -a kenny-files
# Actually free disk space:
$ borg compact
# Delete a specific backup archive using its unique archive ID prefix
$ borg delete aid:d34db33f
# Delete all archives whose names begin with the machine's hostname followed by &quot;-&quot;
$ borg delete -a 'sh:{hostname}-*'
# Delete all archives whose names contain &quot;-2012-&quot;
$ borg delete -a 'sh:*-2012-*'
# See what would be deleted if delete was run without --dry-run
$ borg delete --list --dry-run -a 'sh:*-May-*'
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-compact/">borg-compact</a>(1)</i>, <i>borg-repo-delete(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
