---
title: "borg2-find(1)"
name: "borg2-find"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-find/"
description: "borg-find – Find files across archives."
---

<p>borg-find - Find files across archives.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] find [options] [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>This command finds files matching the given paths or patterns in the archives selected by the usual archive filter options (all archives, if no filters are given). It iterates over the matching archives from newest to oldest, over all items of each archive, and outputs one line per match, like <b>borg list</b>, but prefixed with a short archive ID and the archive name. As the archives of a series all share the same name, only the archive ID uniquely identifies the archive.</p>
<p>This makes it easy to answer questions like &quot;which archives contain this file?&quot; or &quot;where did that file end up?&quot;:</p> 
<pre>$ borg find home/user/file.txt          # in which archives is this file?
$ borg find 'sh:**/*.jpg' --last 3      # all jpg files in the last 3 archives
</pre>
<p>The given PATHs match like in <b>borg list</b> or <b>borg extract</b>: a plain path matches the item with that path as well as everything below it, and the pattern styles (<b>fm:</b>, <b>sh:</b>, <b>re:</b>, <b>pp:</b>, <b>pf:</b>) are supported as well. For more help on include/exclude patterns, see the output of <i>borg_patterns</i>.</p>
<p>Note: there is no extra index for the file paths, so this command reads the metadata of all selected archives, which may take a while for many/big archives.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>PATH</b></dt> 
<dd>paths to find; patterns are supported</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--format</b><i> FORMAT</i></dt> 
<dd>specify format for file listing (default: &quot;{archiveid:.8} {archivename} {mode} {user:6} {group:6} {size:8} {mtime} {path}{extra}{NL}&quot;)</dd> 
<dt><b>--json-lines</b></dt> 
<dd>Format output as JSON Lines. The form of <b>--format</b> is ignored, but keys used in it are added to the JSON output. Some keys are always present. Note: JSON can only represent text.</dd>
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
<pre># In which archives is this file? Searched / printed from newest to oldest archive.
$ borg find home/user/file.txt
41a2ed21 docs -rw-rw-r-- user   user       1522 Sun, 2022-02-06 21:02:18 +0100 home/user/file.txt
20e70e3a docs -rw-rw-r-- user   user       1440 Sun, 2022-01-30 20:47:32 +0100 home/user/file.txt
# Find all jpg files in the last 3 archives.
$ borg find 'sh:**/*.jpg' --last 3
39c8956e photos -rw-rw-r-- user   user     919337 Sat, 2022-01-01 14:20:21 +0100 photos/paris/eiffel.jpg
39c8956e photos -rw-rw-r-- user   user    1023881 Sun, 2022-02-06 09:12:44 +0100 photos/rome/colosseum.jpg
04061a53 photos -rw-rw-r-- user   user     919337 Sat, 2022-01-01 14:20:21 +0100 photos/paris/eiffel.jpg
# Only print the archive and the path, nothing else.
$ borg find --format '{archiveid:.8} {archivename} {path}{NL}' home/user/file.txt
41a2ed21 docs home/user/file.txt
20e70e3a docs home/user/file.txt
</pre>
<h2>NOTES</h2> <h3>The FORMAT specifier syntax</h3>
<p>The <b>--format</b> option uses Python's format string syntax &lt;https://docs.python.org/3.11/library/string.html#formatstrings&gt;.</p>
<p>Examples:</p> 
<pre># only print the archive and the path, nothing else
$ borg find --format '{archiveid:.8} {archivename} {path}{NL}' 'sh:**/*.jpg'
20e70e3a photos photos/paris/eiffel.jpg
...
</pre>
<p>{archiveid:.8} prints a short archive ID (use {archiveid} for the full ID), {archivename} the archive name (the archives of a series all share the name).</p>
<p>The following keys are always available:</p> <ul> <li>NEWLINE: OS dependent line separator</li> <li>NL: alias of NEWLINE</li> <li>NUL: NUL character for creating print0 / xargs -0 like output</li> <li>SPACE: space character</li> <li>TAB: tab character</li> <li>CR: carriage return character</li> <li>LF: line feed character</li>
</ul><p>Keys available only when finding files in an archive:</p> <ul> <li>type: file type (file, dir, symlink, ...)</li> <li>mode: file mode (as in stat)</li> <li>uid: user id of file owner</li> <li>gid: group id of file owner</li> <li>user: user name of file owner</li> <li>group: group name of file owner</li> <li>path: file path</li> <li>target: link target for symlinks</li> <li>hlid: hard link identity (same if hardlinking same fs object)</li> <li>inode: inode number</li> <li>flags: file flags</li> <li>size: file size</li> <li>num_chunks: number of chunks in this file</li> <li>mtime: file modification time</li> <li>ctime: file change time</li> <li>atime: file access time</li> <li>isomtime: file modification time (ISO 8601 format)</li> <li>isoctime: file change time (ISO 8601 format)</li> <li>isoatime: file access time (ISO 8601 format)</li> <li>fingerprint: Fingerprint of the file content (may have false negatives), format: H(conditions)-H(chunk_ids)</li> <li>blake2b</li> <li>blake2s</li> <li>blake3</li> <li>md5</li> <li>sha1</li> <li>sha224</li> <li>sha256</li> <li>sha384</li> <li>sha3_224</li> <li>sha3_256</li> <li>sha3_384</li> <li>sha3_512</li> <li>sha512</li> <li>archiveid: internal ID of the archive</li> <li>archivename: name of the archive</li> <li>extra: prepends {target} with &quot; -&gt; &quot; for soft links and &quot; link to &quot; for hard links</li>
</ul><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
