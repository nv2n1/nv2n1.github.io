---
title: "borg2-tag(1)"
name: "borg2-tag"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-tag/"
description: "borg-tag – Manage tags."
---

<p>borg-tag - Manage tags.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] tag [options] [NAME]</code></pre><h2>DESCRIPTION</h2>
<p>Manage archive tags.</p>
<p>Borg archives can have a set of tags which can be used for matching archives.</p>
<p>You can set the tags to a specific set of tags or you can add or remove tags from the current set of tags.</p>
<p>User-defined tags must not start with <i>@</i> because such tags are considered special and users are only allowed to use known special tags:</p>
<p><b>@PROT</b>: protects archives against archive deletion or pruning.</p>
<p>Pre-existing special tags cannot be removed via <b>--set</b>. You can still use <b>--set</b>, but you must also give pre-existing special tags (so they won't be removed). If they are not given, borg emits a warning and does not set the tags of that archive.</p>
<p><b>--clear</b> removes all normal tags, but keeps special tags. Combined with <b>--add</b>, it replaces the normal tags.</p>
<p>To change tags, you must select the archives: give an archive NAME or use archive filter options like <b>--match-archives</b>. To change the tags of all archives, use <b>--match-archives 'sh:*'</b>.</p>
<p>Each of <b>--set</b>, <b>--add</b> and <b>--remove</b> takes exactly one tag. To give multiple tags, use the option multiple times.</p>
<p>Examples:</p> 
<pre># add the tags &quot;important&quot; and &quot;keep&quot; to the archive with the given ID
$ borg tag --add important --add keep aid:1ddaae55
# remove the tag &quot;keep&quot; from all archives named &quot;home&quot;
$ borg tag --remove keep --match-archives home
# set the tags of the archive with the given ID to exactly &quot;foo&quot; and &quot;bar&quot;
$ borg tag --set foo --set bar aid:1ddaae55
# remove all normal tags (but not special tags like @PROT) from the archive with the given ID
$ borg tag --clear aid:1ddaae55
# protect the archive with the given ID against deletion and pruning
$ borg tag --add @PROT aid:1ddaae55
</pre>
<h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>NAME</b></dt> 
<dd>specify the archive name</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--set</b><i> TAG</i></dt> 
<dd>set tags (can be given multiple times)</dd> 
<dt><b>--clear</b></dt> 
<dd>remove all normal tags (keep special tags)</dd> 
<dt><b>--add</b><i> TAG</i></dt> 
<dd>add tag (can be given multiple times)</dd> 
<dt><b>--remove</b><i> TAG</i></dt> 
<dd>remove tag (can be given multiple times)</dd>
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
