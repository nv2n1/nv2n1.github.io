---
title: "borg2-import-tar(1)"
name: "borg2-import-tar"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-import-tar/"
description: "borg-import-tar – Create a backup archive from a tarball"
---

<p>borg-import-tar - Create a backup archive from a tarball</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] import-tar [options] NAME TARFILE</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a backup archive from a tarball.</p>
<p>When giving '-' as path, Borg will read a tar stream from standard input.</p>
<p>By default (--tar-filter=auto) Borg will detect whether the file is compressed based on its file extension and pipe the file through an appropriate filter:</p> <ul> <li>.tar.gz or .tgz: gzip -d</li> <li>.tar.bz2 or .tbz: bzip2 -d</li> <li>.tar.xz or .txz: xz -d</li> <li>.tar.zstd, .tar.zst or .tzst: zstd (in-process)</li> <li>.tar.lz4: lz4 -d</li>
</ul><p>For zstd, Borg decompresses in-process using libzstd instead of piping through an external program. The other formats are piped through the respective external filter program.</p>
<p>Alternatively, a --tar-filter program may be explicitly specified. It should read compressed data from stdin and output an uncompressed tar stream on stdout.</p>
<p>Most documentation of borg create applies. Note that this command does not support excluding files.</p>
<p><b>--strip-components</b> removes the specified number of leading path elements from the tar member names when creating the archive items. Members whose path has fewer or equally many elements are silently skipped. Hard link targets are stripped accordingly, symbolic link targets are left unchanged.</p>
<p>The path elements are counted after normalizing the member name the same way it is stored in the archive, so a leading <b>./</b> is not a path element. This differs from <b>tar</b>, which counts it: to import <b>./top/dir/file</b> as <b>dir/file</b>, use <b>--strip-components=1</b> here, while <b>tar</b> needs <b>--strip-components=2</b>.</p>
<p>A <b>--sparse</b> option (as found in borg create) is not needed: sparse members in input tarballs (old GNU and PAX sparse formats) are read correctly and their holes are stored as deduplicated all-zero chunks.</p>
<p>About tar formats and metadata conservation or loss, please see <b>borg export-tar</b>.</p>
<p>import-tar reads these tar formats:</p> <ul> <li>BORG: borg specific (PAX-based)</li> <li>PAX: POSIX.1-2001</li> <li>GNU: GNU tar</li> <li>POSIX.1-1988 (ustar)</li> <li>UNIX V7 tar</li> <li>SunOS tar with extended attributes</li>
</ul><p>To import multiple tarballs into a single archive, they can be simply concatenated (e.g. using &quot;cat&quot;) into a single file, and imported with an <b>--ignore-zeros</b> option to skip through the stop markers between them.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>NAME</b></dt> 
<dd>specify the archive name</dd> 
<dt><b>TARFILE</b></dt> 
<dd>input tar file. &quot;-&quot; to read from stdin instead.</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--tar-filter</b></dt> 
<dd>filter program to pipe data through</dd> 
<dt><b>-s<i>,</i><b> --stats</b></b></dt> 
<dd>print statistics for the created archive</dd> 
<dt><b>--list</b></dt> 
<dd>output verbose list of items (files, dirs, ...)</dd> 
<dt><b>--filter</b><i> STATUSCHARS</i></dt> 
<dd>only display items with the given status characters</dd> 
<dt><b>--json</b></dt> 
<dd>output stats as JSON (implies --stats)</dd> 
<dt><b>--ignore-zeros</b></dt> 
<dd>ignore zero-filled blocks in the input tarball</dd> 
<dt><b>--strip-components</b><i> NUMBER</i></dt> 
<dd>Remove the specified number of leading path elements. Paths with fewer elements will be silently skipped.</dd>
</dl><h3>Archive options</h3> <dl> 
<dt><b>--comment</b><i> COMMENT</i></dt> 
<dd>add a comment text to the archive</dd> 
<dt><b>--timestamp</b><i> TIMESTAMP</i></dt> 
<dd>manually specify the archive creation date/time (yyyy-mm-ddThh:mm:ss[(+|-)HH:MM] format, (+|-)HH:MM is the UTC offset, default: local time zone). Alternatively, give a reference file/directory.</dd> 
<dt><b>--chunker-params</b><i> PARAMS</i></dt> 
<dd>specify the chunker parameters: buzhash,CHUNK_MIN_EXP,CHUNK_MAX_EXP,HASH_MASK_BITS,WINDOW_SIZE or buzhash64,CHUNK_MIN_EXP,CHUNK_MAX_EXP,HASH_MASK_BITS,WINDOW_SIZE,NC_LEVEL or fastcdc,CHUNK_MIN_EXP,CHUNK_MAX_EXP,HASH_MASK_BITS,NC_LEVEL. default: the repository default (see borg repo-create), else fastcdc,19,23,21,2</dd> 
<dt><b>-C</b><i> COMPRESSION,<b></b></i><b><b> --compression</b></b><i><b> COMPRESSION</b></i></dt> 
<dd>select compression algorithm, see the output of the &quot;borg help compression&quot; command for details. Default: the repository default (see borg repo-create), else lz4.</dd> 
<dt><b>--digests</b><i> ALGOS</i></dt> 
<dd>compute these hash digests over the full content of each file and store them into the archive items. Comma-separated list of hash algorithm names, e.g. &quot;blake3&quot;, or &quot;none&quot;. default: none</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Export as an uncompressed tar archive
$ borg export-tar Monday Monday.tar
# Import an uncompressed tar archive
$ borg import-tar Monday Monday.tar
# Exclude some file types and compress using gzip
$ borg export-tar Monday Monday.tar.gz --exclude '*.so'
# Use a higher compression level with gzip
$ borg export-tar --tar-filter=&quot;gzip -9&quot; Monday Monday.tar.gz
# Copy an archive from repoA to repoB
$ borg -r repoA export-tar --tar-format=BORG archive - | borg -r repoB import-tar archive -
# Export a tar, but instead of storing it on disk, upload it to a remote site using curl
$ borg export-tar Monday - | curl --data-binary @- https://somewhere/to/POST
# Remote extraction via 'tarpipe'
$ borg export-tar Monday - | ssh somewhere &quot;cd extracted; tar x&quot;
# Export sparse files (e.g. disk images) as sparse tar members (GNU sparse format 1.0)
$ borg export-tar --sparse disk-images disk-images.tar
</pre>
<h3>Archives transfer script</h3>
<p>Outputs a script that copies all archives from repo1 to repo2 (<b>bash</b>, because it uses process substitution). Remove the <b>echo</b> to actually run the commands instead of just printing them:</p> 
<pre>while read -r N I T
do
  echo &quot;borg -r repo1 export-tar --tar-format=BORG aid:$I - | borg -r repo2 import-tar --timestamp=$T $N -&quot;
done &lt; &lt;(borg -r repo1 repo-list --format='{name} {id} {time:%Y-%m-%dT%H:%M:%S}{NL}')
</pre>
<p>Kept:</p> <ul> <li>archive name, archive timestamp</li> <li>archive contents (all items with metadata and data)</li>
</ul><p>Lost:</p> <dl> 
<dt>•</dt> 
<dd>some archive metadata (like the original command line, execution time, etc.)</dd>
</dl><p>Please note:</p> <ul> <li>all data goes over that pipe, again and again for every archive</li> <li>the pipe is dumb, there is no data or transfer time reduction there due to deduplication</li> <li>maybe add compression</li> <li>pipe over ssh for remote transfer</li> <li>maybe add <b>--sparse</b> to the export-tar command, so runs of all-zero chunks travel as a compact sparse map instead of literal zeros</li>
</ul><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
