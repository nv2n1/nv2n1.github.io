---
title: "borg-import-tar(1)"
name: "borg-import-tar"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-import-tar/"
description: "borg-import-tar – Create a backup archive from a tarball"
---

<p>borg-import-tar - Create a backup archive from a tarball</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] import-tar [options] ARCHIVE TARFILE</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a backup archive from a tarball.</p>
<p>When giving '-' as a path, Borg will read a tar stream from standard input.</p>
<p>By default (<b>--tar-filter=auto</b>) Borg will detect whether the file is compressed based on its file extension and pipe the file through an appropriate filter:</p> <ul> <li>.tar.gz or .tgz: gzip -d</li> <li>.tar.bz2 or .tbz: bzip2 -d</li> <li>.tar.xz or .txz: xz -d</li> <li>.tar.zstd or .tar.zst: zstd -d</li> <li>.tar.lz4: lz4 -d</li>
</ul><p>Alternatively, a <b>--tar-filter</b> program may be explicitly specified. It should read compressed data from stdin and output an uncompressed tar stream on stdout.</p>
<p>Most documentation of <b>borg create</b> applies. Note that this command does not support excluding files.</p>
<p>import-tar is a lossy conversion: BSD flags, ACLs, extended attributes (xattrs), atime and ctime are not exported. Timestamp resolution is limited to whole seconds, not the nanosecond resolution otherwise supported by Borg.</p>
<p>A <b>--sparse</b> option (as found in borg create) is not supported.</p>
<p>import-tar reads POSIX.1-1988 (ustar), POSIX.1-2001 (pax), GNU tar, UNIX V7 tar and SunOS tar with extended attributes.</p>
<p>To import multiple tarballs into a single archive, they can be simply concatenated (e.g. using &quot;cat&quot;) into a single file, and imported with an <b>--ignore-zeros</b> option to skip through the stop markers between them.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>ARCHIVE</b></dt> 
<dd>name of archive to create (must be also a valid directory name)</dd> 
<dt><b>TARFILE</b></dt> 
<dd>input tar file. &quot;-&quot; to read from stdin instead.</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--tar-filter</b></dt> 
<dd>filter program to pipe data through</dd> 
<dt><b>-s<i>,</i><b> --stats</b></b></dt> 
<dd>print statistics for the created archive</dd> 
<dt><b>--quick-stats</b></dt> 
<dd>print only archive statistics, skipping repository-wide statistics</dd> 
<dt><b>--list</b></dt> 
<dd>output verbose list of items (files, dirs, ...)</dd> 
<dt><b>--filter</b><i> STATUSCHARS</i></dt> 
<dd>only display items with the given status characters</dd> 
<dt><b>--json</b></dt> 
<dd>output stats as JSON (implies --stats)</dd> 
<dt><b>--ignore-zeros</b></dt> 
<dd>ignore zero-filled blocks in the input tarball</dd>
</dl><h3>Archive options</h3> <dl> 
<dt><b>--comment</b><i> COMMENT</i></dt> 
<dd>add a comment text to the archive</dd> 
<dt><b>--timestamp</b><i> TIMESTAMP</i></dt> 
<dd>manually specify the archive creation date/time (UTC, yyyy-mm-ddThh:mm:ss format). alternatively, give a reference file/directory.</dd> 
<dt><b>-c</b><i> SECONDS,<b></b></i><b><b> --checkpoint-interval</b></b><i><b> SECONDS</b></i></dt> 
<dd>write checkpoint every SECONDS seconds (Default: 1800)</dd> 
<dt><b>--chunker-params</b><i> PARAMS</i></dt> 
<dd>specify the chunker parameters (ALGO, CHUNK_MIN_EXP, CHUNK_MAX_EXP, HASH_MASK_BITS, HASH_WINDOW_SIZE). default: buzhash,19,23,21,4095</dd> 
<dt><b>-C</b><i> COMPRESSION,<b></b></i><b><b> --compression</b></b><i><b> COMPRESSION</b></i></dt> 
<dd>select compression algorithm, see the output of the &quot;borg help compression&quot; command for details.</dd>
</dl><h2>SEE ALSO</h2>
<p><i>borg-common(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
