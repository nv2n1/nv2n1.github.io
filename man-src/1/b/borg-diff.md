---
title: "borg-diff(1)"
name: "borg-diff"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-diff/"
description: "borg-diff – Diff contents of two archives"
---

<p>borg-diff - Diff contents of two archives</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] diff [options] REPO::ARCHIVE1 ARCHIVE2
    [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>This command finds differences (file contents, user/group/mode) between archives.</p>
<p>A repository location and an archive name must be specified for REPO::ARCHIVE1. ARCHIVE2 is just another archive name in the same repository (no repository location allowed).</p> <h3>What is compared</h3>
<p>For each matching item in both archives, Borg reports:</p> <ul> <li>Content changes: total added/removed bytes within files. If chunker parameters are comparable, Borg compares chunk IDs quickly; otherwise, it compares the content.</li> <li>Metadata changes: user, group, mode, and other metadata shown inline like &quot;[old_mode -&gt; new_mode]&quot; for mode changes. Use <b>--content-only</b> to suppress metadata changes.</li> <li>Added/removed items: printed as &quot;added SIZE path&quot; or &quot;removed SIZE path&quot;.</li>
</ul><h3>Output formats</h3>
<p>The default (text) output shows one line per changed path, e.g.:</p> 
<pre>+135 B    -252 B [ -rw-r--r-- -&gt; -rwxr-xr-x ] path/to/file
</pre>
<p>JSON Lines output (<b>--json-lines</b>) prints one JSON object per changed path, e.g.:</p> 
<pre>{&quot;path&quot;: &quot;PATH&quot;, &quot;changes&quot;: [
    {&quot;type&quot;: &quot;modified&quot;, &quot;added&quot;: BYTES, &quot;removed&quot;: BYTES},
    {&quot;type&quot;: &quot;mode&quot;, &quot;old_mode&quot;: &quot;-rw-r--r--&quot;, &quot;new_mode&quot;: &quot;-rwxr-xr-x&quot;},
    {&quot;type&quot;: &quot;added&quot;, &quot;size&quot;: SIZE},
    {&quot;type&quot;: &quot;removed&quot;, &quot;size&quot;: SIZE}
]}
</pre>
<p>Only actual changes are included in the &quot;changes&quot; list. For example, a modified entry with added=0 and removed=0 is omitted.</p> <h3>Sorting</h3>
<p>Use <b>--sort-by FIELDS</b> where FIELDS is a comma-separated list of fields. Sorts are applied stably from last to first in the given list. Prepend &quot;&gt;&quot; for descending, &quot;&lt;&quot; (or no prefix) for ascending, for example <b>--sort-by=&quot;&gt;size_added,path&quot;</b>. Supported fields include:</p> <ul> <li>path: the item path</li> <li>size_added: total bytes added for the item content</li> <li>size_removed: total bytes removed for the item content</li> <li>size_diff: size_added - size_removed (net content change)</li> <li>size: size of the item as stored in ARCHIVE2 (0 for removed items)</li> <li>user, group, uid, gid, ctime, mtime: taken from the item state in ARCHIVE2 when present</li> <li>ctime_diff, mtime_diff: timestamp difference (archive2 - archive1)</li>
</ul><p>The <b>--sort</b> option is deprecated and only sorts by path.</p> <h3>Performance considerations</h3>
<p>For archives created with Borg 1.1 or newer, diff automatically detects whether the archives were created with the same chunker parameters. If so, only chunk IDs are compared, which is very fast.</p>
<p>For archives prior to Borg 1.1, chunk contents are compared by default. If you did not create the archives with different chunker parameters, pass <b>--same-chunker-params</b>. Note that the chunker parameters changed from Borg 0.xx to 1.0.</p>
<p>For more help on include/exclude patterns, see the <i>borg_patterns</i> command output.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPO::ARCHIVE1</b></dt> 
<dd>repository location and ARCHIVE1 name</dd> 
<dt><b>ARCHIVE2</b></dt> 
<dd>ARCHIVE2 name (no repository location allowed)</dd> 
<dt><b>PATH</b></dt> 
<dd>paths of items inside the archives to compare; patterns are supported</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--numeric-owner</b></dt> 
<dd>deprecated, use <b>--numeric-ids</b> instead</dd> 
<dt><b>--numeric-ids</b></dt> 
<dd>only consider numeric user and group identifiers</dd> 
<dt><b>--same-chunker-params</b></dt> 
<dd>Override check of chunker parameters.</dd> 
<dt><b>--sort</b></dt> 
<dd>Sort the output by path (deprecated, use --sort-by=path).</dd> 
<dt><b>--sort-by</b><i> FIELDS</i></dt> 
<dd>Advanced sorting: specify field(s) to sort by. Accepts a comma-separated list. Prefix with &gt; for descending or &lt; for ascending (default).</dd> 
<dt><b>--content-only</b></dt> 
<dd>Only compare differences in content (exclude metadata differences)</dd> 
<dt><b>--json-lines</b></dt> 
<dd>Format output as JSON Lines.</dd>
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
<pre>$ borg init -e=none testrepo
$ mkdir testdir
$ cd testdir
$ echo asdf &gt; file1
$ dd if=/dev/urandom bs=1M count=4 &gt; file2
$ touch file3
$ borg create ../testrepo::archive1 .
$ chmod a+x file1
$ echo &quot;something&quot; &gt;&gt; file2
$ borg create ../testrepo::archive2 .
$ echo &quot;testing 123&quot; &gt;&gt; file1
$ rm file3
$ touch file4
$ borg create ../testrepo::archive3 .
$ cd ..
$ borg diff testrepo::archive1 archive2
[-rw-r--r-- -&gt; -rwxr-xr-x] file1
   +135 B    -252 B file2
$ borg diff testrepo::archive2 archive3
    +17 B      -5 B file1
added           0 B file4
removed         0 B file3
$ borg diff testrepo::archive1 archive3
    +17 B      -5 B [-rw-r--r-- -&gt; -rwxr-xr-x] file1
   +135 B    -252 B file2
added           0 B file4
removed         0 B file3
$ borg diff --json-lines testrepo::archive1 archive3
{&quot;path&quot;: &quot;file1&quot;, &quot;changes&quot;: [{&quot;type&quot;: &quot;modified&quot;, &quot;added&quot;: 17, &quot;removed&quot;: 5}, {&quot;type&quot;: &quot;mode&quot;, &quot;old_mode&quot;: &quot;-rw-r--r--&quot;, &quot;new_mode&quot;: &quot;-rwxr-xr-x&quot;}]}
{&quot;path&quot;: &quot;file2&quot;, &quot;changes&quot;: [{&quot;type&quot;: &quot;modified&quot;, &quot;added&quot;: 135, &quot;removed&quot;: 252}]}
{&quot;path&quot;: &quot;file4&quot;, &quot;changes&quot;: [{&quot;type&quot;: &quot;added&quot;, &quot;size&quot;: 0}]}
{&quot;path&quot;: &quot;file3&quot;, &quot;changes&quot;: [{&quot;type&quot;: &quot;removed&quot;, &quot;size&quot;: 0}]}
# Use --sort-by with a comma-separated list; sorts apply stably from last to first.
# Here: primary by net size change descending, tie-breaker by path ascending
$ borg diff --sort-by=&quot;&gt;size_diff,path&quot; testrepo::archive1 archive3
    +17 B      -5 B [-rw-r--r-- -&gt; -rwxr-xr-x] file1
removed         0 B file3
added           0 B file4
   +135 B    -252 B file2
</pre>
<h2>SEE ALSO</h2>
<p><i>borg-common(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
