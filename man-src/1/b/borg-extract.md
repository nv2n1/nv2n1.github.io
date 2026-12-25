---
title: "borg-extract(1)"
name: "borg-extract"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-extract/"
description: "borg-extract – Extract archive contents"
---

<p>borg-extract - Extract archive contents</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] extract [options] ARCHIVE [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>This command extracts the contents of an archive.</p>
<p>By default, the entire archive is extracted, but a subset of files and directories can be selected by passing a list of <b>PATH</b> arguments. The default interpretation for the paths to extract is <i>pp:</i> which is a literal path-prefix match. If you want to use e.g. a wildcard, you must select a different pattern style such as <i>sh:</i> or <i>fm:</i>. See <i>borg_patterns</i> for more information.</p>
<p>The file selection can be further restricted by using the <b>--exclude</b> option. For more help on include/exclude patterns, see the <i>borg_patterns</i> command output.</p>
<p>By using <b>--dry-run</b>, you can do all extraction steps except actually writing the output data: reading metadata and data chunks from the repository, checking the hash/HMAC, decrypting, and decompressing.</p>
<p><b>--progress</b> can be slower than no progress display, since it makes one additional pass over the archive metadata.</p>
<p><b>Note:</b></p> <p>Currently, extract always writes into the current working directory (&quot;.&quot;), so make sure you <b>cd</b> to the right place before calling <b>borg extract</b>.</p><p>When parent directories are not extracted (because of using file/directory selection or any other reason), Borg cannot restore parent directories' metadata, e.g., owner, group, permissions, etc.</p>
<h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>ARCHIVE</b></dt> 
<dd>archive to extract</dd> 
<dt><b>PATH</b></dt> 
<dd>paths to extract; patterns are supported</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--list</b></dt> 
<dd>output verbose list of items (files, dirs, ...)</dd> 
<dt><b>-n<i>,</i><b> --dry-run</b></b></dt> 
<dd>do not actually change any files</dd> 
<dt><b>--numeric-owner</b></dt> 
<dd>deprecated, use <b>--numeric-ids</b> instead</dd> 
<dt><b>--numeric-ids</b></dt> 
<dd>only obey numeric user and group identifiers</dd> 
<dt><b>--nobsdflags</b></dt> 
<dd>deprecated, use <b>--noflags</b> instead</dd> 
<dt><b>--noflags</b></dt> 
<dd>do not extract/set flags (e.g. NODUMP, IMMUTABLE)</dd> 
<dt><b>--noacls</b></dt> 
<dd>do not extract/set ACLs</dd> 
<dt><b>--noxattrs</b></dt> 
<dd>do not extract/set xattrs</dd> 
<dt><b>--stdout</b></dt> 
<dd>write all extracted data to stdout</dd> 
<dt><b>--sparse</b></dt> 
<dd>create holes in output sparse file from all-zero chunks</dd>
</dl><h3>Include/Exclude options</h3> <dl> 
<dt><b>-e</b><i> PATTERN,<b></b></i><b><b> --exclude</b></b><i><b> PATTERN</b></i></dt> 
<dd>exclude paths matching PATTERN</dd> 
<dt><b>--exclude-from</b><i> EXCLUDEFILE</i></dt> 
<dd>read exclude patterns from EXCLUDEFILE, one per line</dd> 
<dt><b>--pattern</b><i> PATTERN</i></dt> 
<dd>include/exclude paths matching PATTERN</dd> 
<dt><b>--patterns-from</b><i> PATTERNFILE</i></dt> 
<dd>read include/exclude patterns from PATTERNFILE, one per line</dd> 
<dt><b>--strip-components</b><i> NUMBER</i></dt> 
<dd>Remove the specified number of leading path elements. Paths with fewer elements will be silently skipped.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Extract entire archive
$ borg extract /path/to/repo::my-files
# Extract entire archive and list files while processing
$ borg extract --list /path/to/repo::my-files
# Verify whether an archive could be successfully extracted, but do not write files to disk
$ borg extract --dry-run /path/to/repo::my-files
# Extract the &quot;src&quot; directory
$ borg extract /path/to/repo::my-files home/USERNAME/src
# Extract the &quot;src&quot; directory but exclude object files
$ borg extract /path/to/repo::my-files home/USERNAME/src --exclude '*.o'
# Extract only the C files
$ borg extract /path/to/repo::my-files 'sh:home/USERNAME/src/*.c'
# Restore a raw device (must not be active/in use/mounted at that time)
$ borg extract --stdout /path/to/repo::my-sdx | dd of=/dev/sdx bs=10M
</pre>
<h2>SEE ALSO</h2>
<p><i>borg-common(1)</i>, <i>borg-mount(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
