---
title: "borg2-diff(1)"
name: "borg2-diff"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-diff/"
description: "borg-diff – Finds differences between two archives."
---

<p>borg-diff - Finds differences between two archives.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] diff [options] ARCHIVE1 ARCHIVE2 [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>This command finds differences (file contents, metadata) between ARCHIVE1 and ARCHIVE2.</p>
<p>For more help on include/exclude patterns, see the output of the <i>borg_patterns</i> command.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>ARCHIVE1</b></dt> 
<dd>ARCHIVE1 name</dd> 
<dt><b>ARCHIVE2</b></dt> 
<dd>ARCHIVE2 name</dd> 
<dt><b>PATH</b></dt> 
<dd>paths of items inside the archives to compare; patterns are supported.</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--numeric-ids</b></dt> 
<dd>only consider numeric user and group identifiers</dd> 
<dt><b>--same-chunker-params</b></dt> 
<dd>override the check of chunker parameters</dd> 
<dt><b>--format</b><i> FORMAT</i></dt> 
<dd>specify format for differences between archives (default: &quot;{change} {path}{NL}&quot;)</dd> 
<dt><b>--json-lines</b></dt> 
<dd>Format output as JSON Lines.</dd> 
<dt><b>-s<i>,</i><b> --stats</b></b></dt> 
<dd>print a summary of the differences at the end</dd> 
<dt><b>--sort-by</b></dt> 
<dd>Sort output by comma-separated fields (e.g., '&gt;size_added,path').</dd> 
<dt><b>--content-only</b></dt> 
<dd>Only compare differences in content (exclude metadata differences)</dd>
</dl><h3>Include/Exclude options</h3> <dl> 
<dt><b>-e</b><i> PATTERN,<b></b></i><b><b> --exclude</b></b><i><b> PATTERN</b></i></dt> 
<dd>exclude paths matching PATTERN</dd> 
<dt><b>--exclude-from</b><i> EXCLUDEFILE</i></dt> 
<dd>read exclude patterns from EXCLUDEFILE, one per line</dd> 
<dt><b>--pattern</b><i> PATTERN</i></dt> 
<dd>include/exclude paths matching PATTERN</dd> 
<dt><b>--patterns-from</b><i> PATTERNFILE</i></dt> 
<dd>read include/exclude patterns from PATTERNFILE, one per line</dd>
</dl><h2>EXAMPLES</h2> 
<pre># By default, borg diff reports metadata changes (mode, mtime, ctime, ...) besides
# the content changes, so the lines can get quite long:
$ borg diff archive1 archive2
[mtime: Fri, 2026-08-28 12:26:23.433047048 +0200 -&gt; Fri, 2026-08-28 12:26:24.204040020 +0200] [ctime: Fri, 2026-08-28 12:26:23.433047048 +0200 -&gt; Fri, 2026-08-28 12:26:24.204040020 +0200] .
modified:    +17 B     -5 B [-rw-r--r-- -&gt; -rwxr-xr-x] [mtime: Fri, 2026-08-28 12:26:23.431245244 +0200 -&gt; Fri, 2026-08-28 12:26:24.199251801 +0200] [ctime: Fri, 2026-08-28 12:26:23.431245244 +0200 -&gt; Fri, 2026-08-28 12:26:24.200688313 +0200] file1
modified:   +135 B   -252 B [mtime: Fri, 2026-08-28 12:26:23.432895166 +0200 -&gt; Fri, 2026-08-28 12:26:24.202236091 +0200] [ctime: Fri, 2026-08-28 12:26:23.432895166 +0200 -&gt; Fri, 2026-08-28 12:26:24.202236091 +0200] file2
added:                  0 B file4
removed:                0 B file3
# --content-only hides the metadata changes and only reports content differences:
$ borg diff --content-only archive1 archive2
modified:    +17 B     -5 B file1
modified:   +135 B   -252 B file2
added:                  0 B file4
removed:                0 B file3
# Use --json-lines to get one JSON object per changed path:
$ borg diff --json-lines --content-only archive1 archive2
{&quot;changes&quot;: [{&quot;added&quot;: 17, &quot;removed&quot;: 5, &quot;type&quot;: &quot;modified&quot;}], &quot;path&quot;: &quot;file1&quot;}
{&quot;changes&quot;: [{&quot;added&quot;: 135, &quot;removed&quot;: 252, &quot;type&quot;: &quot;modified&quot;}], &quot;path&quot;: &quot;file2&quot;}
{&quot;changes&quot;: [{&quot;added&quot;: 0, &quot;removed&quot;: 0, &quot;type&quot;: &quot;added&quot;}], &quot;path&quot;: &quot;file4&quot;}
{&quot;changes&quot;: [{&quot;added&quot;: 0, &quot;removed&quot;: 0, &quot;type&quot;: &quot;removed&quot;}], &quot;path&quot;: &quot;file3&quot;}
# Use --sort-by with a comma-separated list; sorts apply stably from last to first.
# Here: primary by net size change descending, tie-breaker by path ascending
$ borg diff --content-only --sort-by=&quot;&gt;size_diff,path&quot; archive1 archive2
modified:    +17 B     -5 B file1
removed:                0 B file3
added:                  0 B file4
modified:   +135 B   -252 B file2
</pre>
<h2>NOTES</h2> <h3>The FORMAT specifier syntax</h3>
<p>The <b>--format</b> option uses Python's format string syntax &lt;https://docs.python.org/3.11/library/string.html#formatstrings&gt;.</p>
<p>Examples:</p> 
<pre>$ borg diff --format '{content:30} {path}{NL}' ArchiveFoo ArchiveBar
modified:  +4.1 kB  -1.0 kB    file-diff
...
# {VAR:&lt;NUMBER} - pad to NUMBER columns left-aligned.
# {VAR:&gt;NUMBER} - pad to NUMBER columns right-aligned.
$ borg diff --format '{content:&gt;30} {path}{NL}' ArchiveFoo ArchiveBar
   modified:  +4.1 kB  -1.0 kB file-diff
...
</pre>
<p>The following keys are always available:</p> <ul> <li>NEWLINE: OS dependent line separator</li> <li>NL: alias of NEWLINE</li> <li>NUL: NUL character for creating print0 / xargs -0 like output</li> <li>SPACE: space character</li> <li>TAB: tab character</li> <li>CR: carriage return character</li> <li>LF: line feed character</li>
</ul><p>Keys available only when showing differences between archives:</p> <ul> <li>path: archived file path</li> <li>change: all available changes</li> <li>content: file content change</li> <li>mode: file mode change</li> <li>type: file type change</li> <li>owner: file owner (user/group) change</li> <li>group: file group change</li> <li>user: file user change</li> <li>link: file link change</li> <li>directory: file directory change</li> <li>blkdev: file block device change</li> <li>chrdev: file character device change</li> <li>fifo: file fifo change</li> <li>mtime: file modification time change</li> <li>ctime: file change time change</li> <li>isomtime: file modification time change (ISO 8601)</li> <li>isoctime: file creation time change (ISO 8601)</li>
</ul><h3>What is compared</h3>
<p>For each matching item in both archives, Borg reports:</p> <ul> <li>Content changes: total added/removed bytes within files. If chunker parameters are comparable, Borg compares chunk IDs quickly: it aligns the two chunk lists of a file like a text diff aligns lines, and the byte counts are the total sizes of the chunks that are not part of that alignment. Inserted, removed, moved and duplicated content is therefore accounted for - a chunk that only moved within the file shows up as removed and added again. Files with very long or very repetitive chunk lists are not aligned (this would be too slow); for these, only the number of occurrences of each chunk ID is compared, so moved content does not show up in their byte counts. If chunker parameters are not comparable, Borg compares the content. In that case, borg can only tell that a file was modified, not by how much: no byte counts are given for it, the text output shows &quot;modified: (can't get size)&quot; instead.</li> <li>Metadata changes: user, group, mode, and other metadata shown inline as &quot;[old -&gt; new]&quot;, like &quot;[-rw-r--r-- -&gt; -rwxr-xr-x]&quot; for a mode change. Use <b>--content-only</b> to suppress metadata changes.</li> <li>Added/removed items: printed as &quot;added: SIZE path&quot; or &quot;removed: SIZE path&quot;.</li>
</ul><h3>Output formats</h3>
<p>The default (text) output shows one line per changed path, e.g.:</p> 
<pre>modified:    +23 B     -5 B [-rwxr-xr-x -&gt; -rw-r--r--] path/to/file
added:                  4 B path/to/added-file
removed:                5 B path/to/removed-file
</pre>
<p>JSON Lines output (<b>--json-lines</b>) prints one JSON object per changed path, with a list of change objects. Each change object has a &quot;type&quot; plus type-specific data: content changes (&quot;added&quot;, &quot;removed&quot;, &quot;modified&quot;) carry &quot;added&quot;/&quot;removed&quot; byte counts - except for a &quot;modified&quot; that was determined by comparing the content, which carries no counts at all; metadata changes (&quot;changed mode&quot;, &quot;changed owner&quot;, &quot;mtime&quot;, ...) carry the old and new values as &quot;item1&quot; and &quot;item2&quot;. Example:</p> 
<pre>{&quot;changes&quot;: [{&quot;added&quot;: 23, &quot;removed&quot;: 5, &quot;type&quot;: &quot;modified&quot;}], &quot;path&quot;: &quot;path/to/file&quot;}
{&quot;changes&quot;: [{&quot;type&quot;: &quot;modified&quot;}], &quot;path&quot;: &quot;path/to/other-file&quot;}
{&quot;changes&quot;: [{&quot;item1&quot;: &quot;-rw-r--r--&quot;, &quot;item2&quot;: &quot;-rwxr-xr-x&quot;, &quot;type&quot;: &quot;changed mode&quot;}], &quot;path&quot;: &quot;some/file&quot;}
{&quot;changes&quot;: [{&quot;added&quot;: 4, &quot;removed&quot;: 0, &quot;type&quot;: &quot;added&quot;}], &quot;path&quot;: &quot;path/to/added-file&quot;}
{&quot;changes&quot;: [{&quot;added&quot;: 0, &quot;removed&quot;: 5, &quot;type&quot;: &quot;removed&quot;}], &quot;path&quot;: &quot;path/to/removed-file&quot;}
</pre>
<h3>Statistics</h3>
<p>With <b>--stats</b>, borg prints a summary of the differences after the per-path output:</p> 
<pre>Added items: 23
Removed items: 2
Changed items: 315
Added size: 53.70 MB
Removed size: 51.10 MB
</pre>
<p>&quot;Added&quot;/&quot;Removed&quot; items only exist in ARCHIVE2/ARCHIVE1, &quot;changed&quot; items exist in both archives but differ. &quot;Added size&quot;/&quot;Removed size&quot; sum up the file content (in bytes) added/removed by all of these items, i.e. the per-path byte counts that <b>--sort-by size_added</b> / <b>size_removed</b> sort by. Items whose content borg could only compare byte by byte (see &quot;Performance considerations&quot; below) contribute no byte counts; if there are any, an additional &quot;Items with unknown size changes&quot; line reports how many.</p>
<p>Together with <b>--json-lines</b>, the summary is emitted as a final JSON line of the shape <b>{&quot;stats&quot;: {...}}</b> instead, so it is easy to tell apart from the per-path lines (wrapped here for readability, borg prints it as a single line):</p> 
<pre>{&quot;stats&quot;: {&quot;added_items&quot;: 23, &quot;changed_items&quot;: 315, &quot;removed_items&quot;: 2,
           &quot;size_added&quot;: 53700000, &quot;size_removed&quot;: 51100000, &quot;unknown_size_items&quot;: 0}}
</pre>
<h3>Sorting</h3>
<p>Use <b>--sort-by FIELDS</b> where FIELDS is a comma-separated list of fields. Sorts are applied stably from last to first in the given list. Prepend &quot;&gt;&quot; for descending, &quot;&lt;&quot; (or no prefix) for ascending, for example <b>--sort-by=&quot;&gt;size_added,path&quot;</b>. Supported fields include:</p> <ul> <li>path: the item path</li> <li>size_added: total bytes added for the item content</li> <li>size_removed: total bytes removed for the item content</li> <li>size_diff: size_added - size_removed (net content change)</li> <li>size: size of the item as stored in ARCHIVE2 (0 for removed items)</li> <li>user, group, uid, gid, ctime, mtime: taken from the item state in ARCHIVE2 when present</li> <li>ctime_diff, mtime_diff: timestamp difference (ARCHIVE2 - ARCHIVE1)</li>
</ul><h3>Performance considerations</h3>
<p>diff automatically detects whether the archives were created with the same chunker parameters. If so, only chunk IDs are compared, which is very fast.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
