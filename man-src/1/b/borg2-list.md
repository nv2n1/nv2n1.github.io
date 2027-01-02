---
title: "borg2-list(1)"
name: "borg2-list"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-list/"
description: "borg-list – List archive contents."
---

<p>borg-list - List archive contents.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] list [options] NAME [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>This command lists the contents of an archive.</p>
<p>For more help on include/exclude patterns, see the output of <i>borg_patterns</i>.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>NAME</b></dt> 
<dd>specify the archive name</dd> 
<dt><b>PATH</b></dt> 
<dd>paths to list; patterns are supported</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--short</b></dt> 
<dd>only print file/directory names, nothing else</dd> 
<dt><b>--format</b><i> FORMAT</i></dt> 
<dd>specify format for file listing (default: &quot;{mode} {user:6} {group:6} {size:8} {mtime} {path}{extra}{NL}&quot;)</dd> 
<dt><b>--json-lines</b></dt> 
<dd>Format output as JSON Lines. The form of <b>--format</b> is ignored, but keys used in it are added to the JSON output. Some keys are always present. Note: JSON can only represent text.</dd> 
<dt><b>--depth</b><i> N</i></dt> 
<dd>only list files up to the specified directory depth</dd> 
<dt><b>--sort-by</b><i> SPEC</i></dt> 
<dd>sort output by comma-separated fields (e.g. '&gt;size,path'), see Sorting below</dd>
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
<pre>$ borg list root-2016-02-15
drwxr-xr-x root   root          0 Mon, 2016-02-15 17:44:27 +0100 .
drwxrwxr-x root   root          0 Mon, 2016-02-15 19:04:49 +0100 bin
-rwxr-xr-x root   root    1029624 Thu, 2014-11-13 00:08:51 +0100 bin/bash
lrwxrwxrwx root   root          6 Fri, 2015-03-27 20:24:26 +0100 bin/bzcmp -&gt; bzdiff
-rwxr-xr-x root   root       2140 Fri, 2015-03-27 20:24:22 +0100 bin/bzdiff
...
$ borg list root-2016-02-15 --pattern &quot;- bin/ba*&quot;
drwxr-xr-x root   root          0 Mon, 2016-02-15 17:44:27 +0100 .
drwxrwxr-x root   root          0 Mon, 2016-02-15 19:04:49 +0100 bin
lrwxrwxrwx root   root          6 Fri, 2015-03-27 20:24:26 +0100 bin/bzcmp -&gt; bzdiff
-rwxr-xr-x root   root       2140 Fri, 2015-03-27 20:24:22 +0100 bin/bzdiff
...
$ borg list archiveA --format=&quot;{mode} {user:6} {group:6} {size:8d} {isomtime} {path}{extra}{NEWLINE}&quot;
drwxrwxr-x user   user          0 2015-02-01T11:00:00.000000+01:00 .
drwxrwxr-x user   user          0 2015-02-01T11:00:00.000000+01:00 code
drwxrwxr-x user   user          0 2015-02-01T11:00:00.000000+01:00 code/myproject
-rw-rw-r-- user   user    1416192 2015-02-01T11:00:00.000000+01:00 code/myproject/file.ext
-rw-rw-r-- user   user    1416192 2015-02-01T11:00:00.000000+01:00 code/myproject/file.text
...
$ borg list archiveA --pattern '+ re:\.ext$' --pattern '- re:^.*$'
-rw-rw-r-- user   user    1416192 Sun, 2015-02-01 11:00:00 +0100 code/myproject/file.ext
...
$ borg list archiveA --pattern '+ re:.ext$' --pattern '- re:^.*$'
-rw-rw-r-- user   user    1416192 Sun, 2015-02-01 11:00:00 +0100 code/myproject/file.ext
-rw-rw-r-- user   user    1416192 Sun, 2015-02-01 11:00:00 +0100 code/myproject/file.text
...
# Use --sort-by with a comma-separated list; sorts apply stably from last to first.
# Here: primary by size descending, tie-breaker by path ascending.
# Note the quoting - &quot;&gt;&quot; would otherwise be a shell redirection.
$ borg list archiveA --sort-by='&gt;size,path' --format='{size:8d} {path}{NL}'
 1416192 code/myproject/file.ext
 1416192 code/myproject/file.text
       0 .
...
</pre>
<h2>NOTES</h2> <h3>The FORMAT specifier syntax</h3>
<p>The <b>--format</b> option uses Python's format string syntax &lt;https://docs.python.org/3.11/library/string.html#formatstrings&gt;.</p>
<p>Examples:</p> 
<pre>$ borg list --format '{mode} {user:6} {group:6} {size:8} {mtime} {path}{extra}{NL}' ArchiveFoo
-rw-rw-r-- user   user       1024 Thu, 2021-12-09 10:22:17 file-foo
...
# {VAR:&lt;NUMBER} - pad to NUMBER columns left-aligned.
# {VAR:&gt;NUMBER} - pad to NUMBER columns right-aligned.
$ borg list --format '{mode} {user:&gt;6} {group:&gt;6} {size:&lt;8} {mtime} {path}{extra}{NL}' ArchiveFoo
-rw-rw-r--   user   user 1024     Thu, 2021-12-09 10:22:17 file-foo
...
</pre>
<p>The following keys are always available:</p> <ul> <li>NEWLINE: OS dependent line separator</li> <li>NL: alias of NEWLINE</li> <li>NUL: NUL character for creating print0 / xargs -0 like output</li> <li>SPACE: space character</li> <li>TAB: tab character</li> <li>CR: carriage return character</li> <li>LF: line feed character</li>
</ul><p>Keys available only when listing files in an archive:</p> <ul> <li>type: file type (file, dir, symlink, ...)</li> <li>mode: file mode (as in stat)</li> <li>uid: user id of file owner</li> <li>gid: group id of file owner</li> <li>user: user name of file owner</li> <li>group: group name of file owner</li> <li>path: file path</li> <li>target: link target for symlinks</li> <li>hlid: hard link identity (same if hardlinking same fs object)</li> <li>inode: inode number</li> <li>flags: file flags</li> <li>size: file size</li> <li>num_chunks: number of chunks in this file</li> <li>mtime: file modification time</li> <li>ctime: file change time</li> <li>atime: file access time</li> <li>isomtime: file modification time (ISO 8601 format)</li> <li>isoctime: file change time (ISO 8601 format)</li> <li>isoatime: file access time (ISO 8601 format)</li> <li>fingerprint: Fingerprint of the file content (may have false negatives), format: H(conditions)-H(chunk_ids)</li> <li>blake2b</li> <li>blake2s</li> <li>blake3</li> <li>md5</li> <li>sha1</li> <li>sha224</li> <li>sha256</li> <li>sha384</li> <li>sha3_224</li> <li>sha3_256</li> <li>sha3_384</li> <li>sha3_512</li> <li>sha512</li> <li>archiveid: internal ID of the archive</li> <li>archivename: name of the archive</li> <li>extra: prepends {target} with &quot; -&gt; &quot; for soft links and &quot; link to &quot; for hard links</li>
</ul><h3>Sorting</h3>
<p>Use <b>--sort-by SPEC</b> where SPEC is a comma-separated list of fields. Sorts are applied stably from last to first in the given list, thus the first field is the primary sort criterion. Prepend &quot;&gt;&quot; for descending, &quot;&lt;&quot; (or no prefix) for ascending order, e.g. <b>--sort-by='&gt;size,path'</b> (quote it, &quot;&gt;&quot; is a shell redirection).</p>
<p>Supported fields, sorting by the same value that <b>--format</b> would print:</p> <ul> <li>path: the item path</li> <li>type, mode: the file type character resp. the full file mode string</li> <li>user, group: the owner/group name, or the numeric id if the name is not known</li> <li>uid, gid: the numeric owner/group id</li> <li>size: the file size (same as {size}, 0 for items without content)</li> <li>mtime, ctime, atime: the timestamps (atime/ctime fall back to mtime if not stored)</li>
</ul><p>There is no <b>birthtime</b> field, as there is no {birthtime} format key either.</p>
<p>The sort fields are independent of <b>--format</b>, you may sort by a field you do not print.</p>
<p>Note: <b>--sort-by</b> needs to read all (matching) items into memory before it can print anything, so listing a huge archive this way needs a lot of memory and delays the first output line. Without <b>--sort-by</b>, items are streamed and their order is undefined. If memory usage is a problem, consider <b>borg list --format ... | sort</b> instead.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-info/">borg-info</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-diff/">borg-diff</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-prune/">borg-prune</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-patterns/">borg-patterns</a>(1)</i>, <i>borg-repo-list(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
