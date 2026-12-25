---
title: "borg-list(1)"
name: "borg-list"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-list/"
description: "borg-list – List archive or repository contents"
---

<p>borg-list - List archive or repository contents</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] list [options] [REPOSITORY_OR_ARCHIVE]
    [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>This command lists the contents of a repository or an archive.</p>
<p>For more help on include/exclude patterns, see the <i>borg_patterns</i> command output.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPOSITORY_OR_ARCHIVE</b></dt> 
<dd>repository or archive to list contents of</dd> 
<dt><b>PATH</b></dt> 
<dd>paths to list; patterns are supported</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--consider-checkpoints</b></dt> 
<dd>Show checkpoint archives in the repository contents list (default: hidden).</dd> 
<dt><b>--short</b></dt> 
<dd>only print file/directory names, nothing else</dd> 
<dt><b>--format</b><i> FORMAT</i></dt> 
<dd>specify format for file or archive listing (default for files: &quot;{mode} {user:6} {group:6} {size:8} {mtime} {path}{extra}{NL}&quot;; for archives: &quot;{archive:&lt;36} {time} [{id}]{NL}&quot;)</dd> 
<dt><b>--json</b></dt> 
<dd>Only valid for listing repository contents. Format output as JSON. The form of <b>--format</b> is ignored, but keys used in it are added to the JSON output. Some keys are always present. Note: JSON can only represent text. A &quot;barchive&quot; key is therefore not available.</dd> 
<dt><b>--json-lines</b></dt> 
<dd>Only valid for listing archive contents. Format output as JSON Lines. The form of <b>--format</b> is ignored, but keys used in it are added to the JSON output. Some keys are always present. Note: JSON can only represent text. A &quot;bpath&quot; key is therefore not available.</dd>
</dl><h3>Archive filters</h3> <dl> 
<dt><b>-P</b><i> PREFIX,<b></b></i><b><b> --prefix</b></b><i><b> PREFIX</b></i></dt> 
<dd>only consider archive names starting with this prefix. (deprecated)</dd> 
<dt><b>-a</b><i> GLOB,<b></b></i><b><b> --glob-archives</b></b><i><b> GLOB</b></i></dt> 
<dd>only consider archive names matching the glob. sh: rules apply (without actually using the sh: prefix), see &quot;borg help patterns&quot;.</dd> 
<dt><b>--sort-by</b><i> KEYS</i></dt> 
<dd>Comma-separated list of sorting keys; valid keys are: timestamp, archive, name, id; default is: timestamp</dd> 
<dt><b>--first</b><i> N</i></dt> 
<dd>consider first N archives after other filters were applied</dd> 
<dt><b>--last</b><i> N</i></dt> 
<dd>consider last N archives after other filters were applied</dd>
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
<pre>$ borg list /path/to/repo
Monday                               Mon, 2016-02-15 19:15:11
repo                                 Mon, 2016-02-15 19:26:54
root-2016-02-15                      Mon, 2016-02-15 19:36:29
newname                              Mon, 2016-02-15 19:50:19
...
$ borg list /path/to/repo::root-2016-02-15
drwxr-xr-x root   root          0 Mon, 2016-02-15 17:44:27 .
drwxrwxr-x root   root          0 Mon, 2016-02-15 19:04:49 bin
-rwxr-xr-x root   root    1029624 Thu, 2014-11-13 00:08:51 bin/bash
lrwxrwxrwx root   root          0 Fri, 2015-03-27 20:24:26 bin/bzcmp -&gt; bzdiff
-rwxr-xr-x root   root       2140 Fri, 2015-03-27 20:24:22 bin/bzdiff
...
$ borg list /path/to/repo::root-2016-02-15 --pattern &quot;- bin/ba*&quot;
drwxr-xr-x root   root          0 Mon, 2016-02-15 17:44:27 .
drwxrwxr-x root   root          0 Mon, 2016-02-15 19:04:49 bin
lrwxrwxrwx root   root          0 Fri, 2015-03-27 20:24:26 bin/bzcmp -&gt; bzdiff
-rwxr-xr-x root   root       2140 Fri, 2015-03-27 20:24:22 bin/bzdiff
...
$ borg list /path/to/repo::archiveA --format=&quot;{mode} {user:6} {group:6} {size:8d} {isomtime} {path}{extra}{NEWLINE}&quot;
drwxrwxr-x user   user          0 Sun, 2015-02-01 11:00:00 .
drwxrwxr-x user   user          0 Sun, 2015-02-01 11:00:00 code
drwxrwxr-x user   user          0 Sun, 2015-02-01 11:00:00 code/myproject
-rw-rw-r-- user   user    1416192 Sun, 2015-02-01 11:00:00 code/myproject/file.ext
-rw-rw-r-- user   user    1416192 Sun, 2015-02-01 11:00:00 code/myproject/file.text
...
$ borg list /path/to/repo/::archiveA --pattern '+ re:\.ext$' --pattern '- re:^.*$'
-rw-rw-r-- user   user    1416192 Sun, 2015-02-01 11:00:00 code/myproject/file.ext
...
$ borg list /path/to/repo/::archiveA --pattern '+ re:.ext$' --pattern '- re:^.*$'
-rw-rw-r-- user   user    1416192 Sun, 2015-02-01 11:00:00 code/myproject/file.ext
-rw-rw-r-- user   user    1416192 Sun, 2015-02-01 11:00:00 code/myproject/file.text
...
</pre>
<h2>NOTES</h2> <h3>The FORMAT specifier syntax</h3>
<p>The <b>--format</b> option uses Python's format string syntax &lt;https://docs.python.org/3.10/library/string.html#formatstrings&gt;.</p>
<p>Examples:</p> 
<pre>$ borg list --format '{archive}{NL}' /path/to/repo
ArchiveFoo
ArchiveBar
...
# {VAR:NUMBER} - pad to NUMBER columns.
# Strings are left-aligned, numbers are right-aligned.
# Note: time columns except ``isomtime``, ``isoctime`` and ``isoatime`` cannot be padded.
$ borg list --format '{archive:36} {time} [{id}]{NL}' /path/to/repo
ArchiveFoo                           Thu, 2021-12-09 10:22:28 [0b8e9a312bef3f2f6e2d0fc110c196827786c15eba0188738e81697a7fa3b274]
$ borg list --format '{mode} {user:6} {group:6} {size:8} {mtime} {path}{extra}{NL}' /path/to/repo::ArchiveFoo
-rw-rw-r-- user   user       1024 Thu, 2021-12-09 10:22:17 file-foo
...
# {VAR:&lt;NUMBER} - pad to NUMBER columns left-aligned.
# {VAR:&gt;NUMBER} - pad to NUMBER columns right-aligned.
$ borg list --format '{mode} {user:&gt;6} {group:&gt;6} {size:&lt;8} {mtime} {path}{extra}{NL}' /path/to/repo::ArchiveFoo
-rw-rw-r--   user   user 1024     Thu, 2021-12-09 10:22:17 file-foo
...
</pre>
<p>The following keys are always available:</p> <ul> <li>NEWLINE: OS dependent line separator</li> <li>NL: alias of NEWLINE</li> <li>NUL: NUL character for creating print0 / xargs -0 like output, see barchive and bpath keys below</li> <li>SPACE</li> <li>TAB</li> <li>CR</li> <li>LF</li>
</ul><p>Keys available only when listing archives in a repository:</p> <ul> <li>archive: archive name interpreted as text (might be missing non-text characters, see barchive)</li> <li>name: alias of &quot;archive&quot;</li> <li>barchive: verbatim archive name, can contain any character except NUL</li> <li>comment: archive comment interpreted as text (might be missing non-text characters, see bcomment)</li> <li>bcomment: verbatim archive comment, can contain any character except NUL</li> <li>id: internal ID of the archive</li> <li>tam: TAM authentication state of this archive</li> <li>start: time (start) of creation of the archive</li> <li>time: alias of &quot;start&quot;</li> <li>end: time (end) of creation of the archive</li> <li>command_line: command line which was used to create the archive</li> <li>hostname: hostname of host on which this archive was created</li> <li>username: username of user who created this archive</li>
</ul><p>Keys available only when listing files in an archive:</p> <ul> <li>type</li> <li>mode</li> <li>uid</li> <li>gid</li> <li>user</li> <li>group</li> <li>path: path interpreted as text (might be missing non-text characters, see bpath)</li> <li>bpath: verbatim POSIX path, can contain any character except NUL</li> <li>source: link target for links (identical to linktarget)</li> <li>linktarget</li> <li>flags</li> <li>size</li> <li>csize: compressed size</li> <li>dsize: deduplicated size</li> <li>dcsize: deduplicated compressed size</li> <li>num_chunks: number of chunks in this file</li> <li>unique_chunks: number of unique chunks in this file</li> <li>mtime</li> <li>ctime</li> <li>atime</li> <li>isomtime</li> <li>isoctime</li> <li>isoatime</li> <li>blake2b</li> <li>blake2s</li> <li>md5</li> <li>sha1</li> <li>sha224</li> <li>sha256</li> <li>sha384</li> <li>sha3_224</li> <li>sha3_256</li> <li>sha3_384</li> <li>sha3_512</li> <li>sha512</li> <li>xxh64: XXH64 checksum of this file (note: this is NOT a cryptographic hash!)</li> <li>archiveid</li> <li>archivename</li> <li>extra: prepends {source} with &quot; -&gt; &quot; for soft links and &quot; link to &quot; for hard links</li> <li>health: either &quot;healthy&quot; (file ok) or &quot;broken&quot; (if file has all-zero replacement chunks)</li>
</ul><h2>SEE ALSO</h2>
<p><i>borg-common(1)</i>, <i>borg-info(1)</i>, <i>borg-diff(1)</i>, <i>borg-prune(1)</i>, <i>borg-patterns(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
