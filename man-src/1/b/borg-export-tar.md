---
title: "borg-export-tar(1)"
name: "borg-export-tar"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-export-tar/"
description: "borg-export-tar – Export archive contents as a tarball"
---

<p>borg-export-tar - Export archive contents as a tarball</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] export-tar [options] ARCHIVE FILE
  [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a tarball from an archive.</p>
<p>When giving '-' as the output FILE, Borg will write a tar stream to standard output.</p>
<p>By default (<b>--tar-filter=auto</b>) Borg will detect whether the FILE should be compressed based on its file extension and pipe the tarball through an appropriate filter before writing it to FILE:</p> <ul> <li>.tar.gz or .tgz: gzip</li> <li>.tar.bz2 or .tbz: bzip2</li> <li>.tar.xz or .txz: xz</li> <li>.tar.zstd or .tar.zst: zstd</li> <li>.tar.lz4: lz4</li>
</ul><p>Alternatively, a <b>--tar-filter</b> program may be explicitly specified. It should read the uncompressed tar stream from stdin and write a compressed/filtered tar stream to stdout.</p>
<p>The generated tarball uses the GNU tar format.</p>
<p>export-tar is a lossy conversion: BSD flags, ACLs, extended attributes (xattrs), atime and ctime are not exported. Timestamp resolution is limited to whole seconds, not the nanosecond resolution otherwise supported by Borg.</p>
<p>A <b>--sparse</b> option (as found in <b>borg extract</b>) is not supported.</p>
<p>By default the entire archive is extracted but a subset of files and directories can be selected by passing a list of <b>PATHs</b> as arguments. The file selection can further be restricted by using the <b>--exclude</b> option.</p>
<p>For more help on include/exclude patterns, see the <i>borg_patterns</i> command output.</p>
<p><b>--progress</b> can be slower than no progress display, since it makes one additional pass over the archive metadata.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>ARCHIVE</b></dt> 
<dd>archive to export</dd> 
<dt><b>FILE</b></dt> 
<dd>output tar file. &quot;-&quot; to write to stdout instead.</dd> 
<dt><b>PATH</b></dt> 
<dd>paths to extract; patterns are supported</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--tar-filter</b></dt> 
<dd>filter program to pipe data through</dd> 
<dt><b>--list</b></dt> 
<dd>output verbose list of items (files, dirs, ...)</dd>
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
<pre># Export as an uncompressed tar.
$ borg export-tar /path/to/repo::Monday Monday.tar
# Exclude some types; compress using gzip.
$ borg export-tar /path/to/repo::Monday Monday.tar.gz --exclude '*.so'
# Use a higher compression level with gzip.
$ borg export-tar --tar-filter=&quot;gzip -9&quot; testrepo::linux Monday.tar.gz
# Export a tar, but instead of storing it on disk,
# upload it to a remote site using curl.
$ borg export-tar /path/to/repo::Monday - | curl --data-binary @- https://somewhere/to/POST
# Remote extraction via &quot;tarpipe&quot;.
$ borg export-tar /path/to/repo::Monday - | ssh somewhere &quot;cd extracted; tar x&quot;
</pre>
<h2>SEE ALSO</h2>
<p><i>borg-common(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
