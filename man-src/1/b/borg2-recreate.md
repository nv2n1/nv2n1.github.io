---
title: "borg2-recreate(1)"
name: "borg2-recreate"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-recreate/"
description: "borg-recreate – Recreate archives."
---

<p>borg-recreate - Recreate archives.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] recreate [options] [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>Recreate the contents of existing archives.</p>
<p>Recreate is a potentially dangerous function and might lead to data loss (if used wrongly). BE VERY CAREFUL!</p>
<p>Important: Repository disk space is <b>not</b> freed until you run <b>borg compact</b>.</p>
<p><b>--exclude</b>, <b>--exclude-from</b>, <b>--exclude-if-present</b>, <b>--keep-exclude-tags</b> and PATH have the exact same semantics as in &quot;borg create&quot;, but they only check files in the archives and not in the local filesystem. If paths are specified, the resulting archives will contain only files from those paths.</p>
<p>Note that all paths in an archive are relative, therefore absolute patterns/paths will <i>not</i> match (<b>--exclude</b>, <b>--exclude-from</b>, PATHs).</p>
<p><b>--chunker-params</b> will re-chunk all files in the archive. This can be used to switch existing archives to different chunker parameters (or a different chunker algorithm), so they deduplicate with archives created using these parameters.</p>
<p><b>--compression</b> only applies to data recreate newly writes, e.g. when re-chunking with <b>--chunker-params</b> (and to the new archive metadata). Data chunks reused as-is from the existing archive keep their current compression - to recompress existing repository objects, use <b>borg repo-compress</b>.</p>
<p><b>USE WITH CAUTION.</b> Depending on the paths and patterns given, recreate can be used to delete files from archives permanently. When in doubt, use <b>--dry-run --verbose --list</b> to see how patterns/paths are interpreted. See <i>list_item_flags</i> in <b>borg create</b> for details.</p>
<p>The archive being recreated is only removed after the new archive has been saved completely. The new archive is created under the same name as the original one, so while the operation runs, both exist side by side; they are told apart by their archive IDs, as the new archive gets a different archive ID.</p>
<p>With <b>--target</b> the original archive is not replaced, instead a new archive is created.</p>
<p>When rechunking, space usage can be substantial - expect at least the entire deduplicated size of the archives using the previous chunker params.</p>
<p>If your most recent borg check found missing chunks, please first run another backup for the same data, before doing any rechunking. If you are lucky, that will recreate the missing chunks. Optionally, do another borg check to see if the chunks are still missing.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>PATH</b></dt> 
<dd>paths to recreate; patterns are supported</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--list</b></dt> 
<dd>output verbose list of items (files, dirs, ...)</dd> 
<dt><b>--filter</b><i> STATUSCHARS</i></dt> 
<dd>only display items with the given status characters (listed in borg create --help)</dd> 
<dt><b>-n<i>,</i><b> --dry-run</b></b></dt> 
<dd>do not change anything</dd> 
<dt><b>-s<b>,</b><b> --stats</b></b></dt> 
<dd>print statistics at end</dd>
</dl><h3>Include/Exclude options</h3> <dl> 
<dt><b>-e</b><i> PATTERN,<b></b></i><b><b> --exclude</b></b><i><b> PATTERN</b></i></dt> 
<dd>exclude paths matching PATTERN</dd> 
<dt><b>--exclude-from</b><i> EXCLUDEFILE</i></dt> 
<dd>read exclude patterns from EXCLUDEFILE, one per line</dd> 
<dt><b>--pattern</b><i> PATTERN</i></dt> 
<dd>include/exclude paths matching PATTERN</dd> 
<dt><b>--patterns-from</b><i> PATTERNFILE</i></dt> 
<dd>read include/exclude patterns from PATTERNFILE, one per line</dd> 
<dt><b>--exclude-caches</b></dt> 
<dd>exclude directories that contain a CACHEDIR.TAG file (&lt;https://www.bford.info/cachedir/spec.html&gt;)</dd> 
<dt><b>--exclude-if-present</b><i> NAME</i></dt> 
<dd>exclude directories that are tagged by containing a filesystem object with the given NAME</dd> 
<dt><b>--keep-exclude-tags</b></dt> 
<dd>if tag objects are specified with <b>--exclude-if-present</b>, do not omit the tag objects themselves from the backup archive</dd>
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
<dt><b>--target</b><i> TARGET</i></dt> 
<dd>create a new archive with the name TARGET, do not replace existing archive</dd> 
<dt><b>--comment</b><i> COMMENT</i></dt> 
<dd>add a comment text to the archive</dd> 
<dt><b>--timestamp</b><i> TIMESTAMP</i></dt> 
<dd>manually specify the archive creation date/time (yyyy-mm-ddThh:mm:ss[(+|-)HH:MM] format, (+|-)HH:MM is the UTC offset, default: local time zone). Alternatively, give a reference file/directory.</dd> 
<dt><b>-C</b><i> COMPRESSION,<b></b></i><b><b> --compression</b></b><i><b> COMPRESSION</b></i></dt> 
<dd>select compression algorithm, see the output of the &quot;borg help compression&quot; command for details. Only applies to newly written data, e.g. when re-chunking with --chunker-params (and to the new archive metadata); data chunks reused from the existing archive are not recompressed, use borg repo-compress for that. Default: the repository default (see borg repo-create), else lz4.</dd> 
<dt><b>--chunker-params</b><i> PARAMS</i></dt> 
<dd>rechunk using given chunker parameters: buzhash,CHUNK_MIN_EXP,CHUNK_MAX_EXP,HASH_MASK_BITS,WINDOW_SIZE or buzhash64,CHUNK_MIN_EXP,CHUNK_MAX_EXP,HASH_MASK_BITS,WINDOW_SIZE,NC_LEVEL or fastcdc,CHUNK_MIN_EXP,CHUNK_MAX_EXP,HASH_MASK_BITS,NC_LEVEL or <i>default</i> to use the repository default (see borg repo-create), else the built-in chunker defaults. default: do not rechunk</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Create a backup with fast, low compression
$ borg create archive files --compression lz4
# Then recompress the data already stored in the repository — this might take longer,
# but the backup has already completed, so there are no inconsistencies from a
# long-running backup job. Note that recompressing existing repository data is the
# job of &quot;borg repo-compress&quot;, not of &quot;borg recreate&quot;.
$ borg repo-compress --compression zlib,9 --stats
Recompression stats:
Packs: 2 total, 2 rewritten.
Objects: 5 total, 2 recompressed, 0 already had the desired compression, 3 kept as-is (recompression brings no gain).
Repository size: 301.59 kB before, 301.53 kB after, shrunk by 60 B.
# Remove unwanted files from all archives in a repository.
# Note the relative path for the --exclude option — archives only contain relative paths.
$ borg recreate --exclude home/icke/Pictures/drunk_photos
# Change the archive comment. Note that recreate writes a new archive,
# so the archive fingerprint changes.
$ borg create --comment &quot;This is a comment&quot; archivename files
$ borg info -a archivename
Archive name: archivename
Archive fingerprint: 6cfecdd4e963bbe150c08169407de0353a4c5f2f90221646a9ebb0ce9be2529a
Comment: This is a comment
...
$ borg recreate --comment &quot;This is a better comment&quot; -a archivename
$ borg info -a archivename
Archive name: archivename
Archive fingerprint: 259b5302a8de9c889fb4915fe5df128f6c22776966db2dc3c7d3c8e741bf45b6
Comment: This is a better comment
...
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-patterns/">borg-patterns</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-placeholders/">borg-placeholders</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-compression/">borg-compression</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
