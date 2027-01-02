---
title: "borg2-repo-list(1)"
name: "borg2-repo-list"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-repo-list/"
description: "borg-repo-list – List the archives contained in a repository."
---

<p>borg-repo-list - List the archives contained in a repository.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] repo-list [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command lists the archives contained in a repository.</p> <h3>Grouping archives</h3>
<p><b>--group-by</b> lists the archives grouped by the given comma-separated archive attributes, each group preceded by a header line naming it:</p> 
<pre>$ borg repo-list --group-by name,host --format '{archive} {time}{NL}'
Group (name='home', host='host1'):
home Thu, 2026-06-04 18:00:00 +0200
home Wed, 2026-06-03 18:00:00 +0200
Group (name='home', host='host2'):
home Thu, 2026-06-04 19:00:00 +0200
</pre>
<p>Valid keys are <b>name</b>, <b>host</b>, <b>user</b> and <b>tags</b>; borg's internal tags (starting with <b>@</b>) do not affect grouping. Archives without <b>host</b> / <b>user</b> metadata (e.g. archives transferred from a borg 1.x repository) form their own group.</p>
<p>These are the same keys and the same grouping that <b>borg prune --group-by</b> uses, so this is a way to see which archives a prune run will consider together before running it. Without <b>--group-by</b>, archives are listed as before, ungrouped.</p>
<p>With <b>--json</b>, no header lines are emitted; each archive gets a <b>group</b> object instead.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>--short</b></dt> 
<dd>only print the archive IDs, nothing else</dd> 
<dt><b>--from-borg1</b></dt> 
<dd>repository is Borg 1.x</dd> 
<dt><b>--format</b><i> FORMAT</i></dt> 
<dd>specify format for archive listing (default: &quot;{id:.8} {time} {archive:&lt;15} {tags:&lt;10} {username:&lt;10} {hostname:&lt;10} {comment:.40}{NL}&quot;)</dd> 
<dt><b>--group-by</b><i> KEYS</i></dt> 
<dd>comma-separated list of archive attributes to group the listed archives by; valid keys are: name, host, user, tags; default is to not group</dd> 
<dt><b>--json</b></dt> 
<dd>Format output as JSON. The form of <b>--format</b> is ignored, but keys used in it are added to the JSON output. Some keys are always present. Note: JSON can only represent text.</dd>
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
<dt><b>--deleted</b></dt> 
<dd>consider only soft-deleted archives.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>$ borg repo-list
76fcb5c7  Sat, 2026-08-29 14:36:22 +0200  docs                         tw          MacBook-Pro  this is a comment
19356ae3  Sat, 2026-08-29 14:36:23 +0200  scripts                      tw          MacBook-Pro
7dd5756a  Sat, 2026-08-29 14:36:23 +0200  scripts                      tw          MacBook-Pro
99b712ef  Sat, 2026-08-29 14:36:23 +0200  src                          tw          MacBook-Pro
7698cd9e  Sat, 2026-08-29 14:36:24 +0200  scripts                      tw          MacBook-Pro
f49f8762  Sat, 2026-08-29 14:36:24 +0200  docs                         tw          MacBook-Pro
...
</pre>
<h2>NOTES</h2> <h3>The FORMAT specifier syntax</h3>
<p>The <b>--format</b> option uses Python's format string syntax &lt;https://docs.python.org/3.11/library/string.html#formatstrings&gt;.</p>
<p>Examples:</p> 
<pre>$ borg repo-list --format '{archive}{NL}'
ArchiveFoo
ArchiveBar
...
# {VAR:NUMBER} - pad to NUMBER columns.
# Strings are left-aligned, numbers are right-aligned.
# Note: the time keys (time, start, end) can not be padded - for them, the
# format spec is a strftime format string, e.g. {time:%Y-%m-%d}.
$ borg repo-list --format '{archive:36} {time} [{id}]{NL}'
ArchiveFoo                           Thu, 2021-12-09 10:22:28 [0b8e9...3b274]
...
</pre>
<p>The following keys are always available:</p> <ul> <li>NEWLINE: OS dependent line separator</li> <li>NL: alias of NEWLINE</li> <li>NUL: NUL character for creating print0 / xargs -0 like output</li> <li>SPACE: space character</li> <li>TAB: tab character</li> <li>CR: carriage return character</li> <li>LF: line feed character</li>
</ul><p>Keys available only when listing archives in a repository:</p> <ul> <li>archive: archive name</li> <li>name: alias of &quot;archive&quot;</li> <li>comment: archive comment</li> <li>id: internal ID of the archive</li> <li>tags: archive tags</li> <li>time: nominal time of the archive</li> <li>start: start time of the archive operation</li> <li>end: end time of the archive operation</li> <li>command_line: command line which was used to create the archive</li> <li>hostname: hostname of host on which this archive was created</li> <li>username: username of user who created this archive</li> <li>size: size of this archive (data plus metadata, not considering compression and deduplication)</li> <li>nfiles: count of files in this archive</li>
</ul><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
