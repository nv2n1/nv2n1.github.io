---
title: "borg2-undelete(1)"
name: "borg2-undelete"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-undelete/"
description: "borg-undelete – Undeletes archives."
---

<p>borg-undelete - Undeletes archives.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] undelete [options] [NAME]</code></pre><h2>DESCRIPTION</h2>
<p>This command undeletes archives in the repository.</p>
<p>Important: Undeleting archives is only possible before compacting. Once <b>borg compact</b> has run, all disk space occupied only by the soft-deleted archives will be freed, and undeleting is no longer possible.</p>
<p>When in doubt, use <b>--dry-run --list</b> to see what would be undeleted.</p>
<p>You can undelete multiple archives by specifying a match pattern using the <b>--match-archives PATTERN</b> option (for more information on these patterns, see &quot;borg help match-archives&quot;).</p> <h2>OPTIONS</h2>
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
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
