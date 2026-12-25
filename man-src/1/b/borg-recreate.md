---
title: "borg-recreate(1)"
name: "borg-recreate"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-recreate/"
description: "borg-recreate – Re-create archives"
---

<p>borg-recreate - Re-create archives</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] recreate [options] [REPOSITORY_OR_ARCHIVE]
    [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>Recreate the contents of existing archives.</p>
<p>Recreate is a potentially dangerous operation and might lead to data loss (if used wrongly). BE VERY CAREFUL!</p>
<p>Important: Repository disk space is <b>not</b> freed until you run <b>borg compact</b>.</p>
<p><b>--exclude</b>, <b>--exclude-from</b>, <b>--exclude-if-present</b>, <b>--keep-exclude-tags</b> and PATH have the exact same semantics as in &quot;borg create&quot;, but they only check for files in the archives and not in the local file system. If PATHs are specified, the resulting archives will only contain files from these PATHs.</p>
<p>Note that all paths in an archive are relative, therefore absolute patterns/paths will <i>not</i> match (<b>--exclude</b>, <b>--exclude-from</b>, PATHs).</p>
<p><b>--recompress</b> allows one to change the compression of existing data in archives. Due to how Borg stores compressed size information this might display incorrect information for archives that were not recreated at the same time. There is no risk of data loss by this.</p>
<p><b>--chunker-params</b> will re-chunk all files in the archive; this can be used to have upgraded Borg 0.xx or Attic archives deduplicate with Borg 1.x archives.</p>
<p><b>USE WITH CAUTION.</b> Depending on the PATHs and patterns given, recreate can be used to permanently delete files from archives. When in doubt, use <b>--dry-run --verbose --list</b> to see how patterns/PATHs are interpreted. See <i>list_item_flags</i> in <b>borg create</b> for details.</p>
<p>The archive being recreated is only removed after the operation completes. The archive that is built during the operation exists at the same time at &quot;&lt;ARCHIVE&gt;.recreate&quot;. The new archive will have a different archive ID.</p>
<p>With <b>--target</b> the original archive is not replaced; instead, a new archive is created.</p>
<p>When rechunking (or recompressing), space usage can be substantial - expect at least the entire deduplicated size of the archives using the previous chunker (or compression) parameters.</p>
<p>If you recently ran <b>borg check --repair</b> and it had to fix lost chunks with all-zero replacement chunks, please first run another backup for the same data and re-run <b>borg check --repair</b> afterwards to heal any archives that had lost chunks which are still generated from the input data.</p>
<p>Important: running <b>borg recreate</b> to re-chunk will remove the <b>chunks_healthy</b> metadata of all items with replacement chunks, so healing will not be possible anymore after re-chunking (it is also unlikely it would ever work: due to the change of chunking parameters, the missing chunk likely will never be seen again even if you still have the data that produced it).</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPOSITORY_OR_ARCHIVE</b></dt> 
<dd>repository or archive to recreate</dd> 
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
<dd>exclude directories that contain a CACHEDIR.TAG file (&lt;http://www.bford.info/cachedir/spec.html&gt;)</dd> 
<dt><b>--exclude-if-present</b><i> NAME</i></dt> 
<dd>exclude directories that are tagged by containing a filesystem object with the given NAME</dd> 
<dt><b>--keep-exclude-tags</b></dt> 
<dd>if tag objects are specified with <b>--exclude-if-present</b>, don't omit the tag objects themselves from the backup archive</dd>
</dl><h3>Archive options</h3> <dl> 
<dt><b>--target</b><i> TARGET</i></dt> 
<dd>create a new archive with the name ARCHIVE, do not replace existing archive (only applies for a single archive)</dd> 
<dt><b>-c</b><i> SECONDS,<b></b></i><b><b> --checkpoint-interval</b></b><i><b> SECONDS</b></i></dt> 
<dd>write checkpoint every SECONDS seconds (Default: 1800)</dd> 
<dt><b>--comment</b><i> COMMENT</i></dt> 
<dd>add a comment text to the archive</dd> 
<dt><b>--timestamp</b><i> TIMESTAMP</i></dt> 
<dd>manually specify the archive creation date/time (UTC, yyyy-mm-ddThh:mm:ss format). alternatively, give a reference file/directory.</dd> 
<dt><b>-C</b><i> COMPRESSION,<b></b></i><b><b> --compression</b></b><i><b> COMPRESSION</b></i></dt> 
<dd>select compression algorithm, see the output of the &quot;borg help compression&quot; command for details.</dd> 
<dt><b>--recompress</b><i> MODE</i></dt> 
<dd>recompress data chunks according to <i>MODE</i> and <b>--compression</b>. Possible modes are <i>if-different</i>: recompress if current compression is with a different compression algorithm (the level is not considered); <i>always</i>: recompress even if current compression is with the same compression algorithm (use this to change the compression level); and <i>never</i>: do not recompress (use this option to explicitly prevent recompression). If no MODE is given, <i>if-different</i> will be used. Not passing --recompress is equivalent to &quot;--recompress never&quot;.</dd> 
<dt><b>--chunker-params</b><i> PARAMS</i></dt> 
<dd>rechunk using given chunker parameters (ALGO, CHUNK_MIN_EXP, CHUNK_MAX_EXP, HASH_MASK_BITS, HASH_WINDOW_SIZE) or <i>default</i> to use the chunker defaults. default: do not rechunk</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Make old (Attic/Borg 0.xx) archives deduplicate with Borg 1.x archives.
# Archives created with Borg 1.1+ and the default chunker params are skipped
# (archive ID stays the same).
$ borg recreate /mnt/backup --chunker-params default --progress
# Create a backup with low but fast compression.
$ borg create /mnt/backup::archive /some/files --compression lz4
# Then compress it — this might take longer, but the backup has already completed,
# so no inconsistencies from a long-running backup job.
$ borg recreate /mnt/backup::archive --recompress --compression zlib,9
# Remove unwanted files from all archives in a repository.
# Note the relative path for the --exclude option — archives only contain relative paths.
$ borg recreate /mnt/backup --exclude home/icke/Pictures/drunk_photos
# Change the archive comment.
$ borg create --comment &quot;This is a comment&quot; /mnt/backup::archivename ~
$ borg info /mnt/backup::archivename
Name: archivename
Fingerprint: ...
Comment: This is a comment
...
$ borg recreate --comment &quot;This is a better comment&quot; /mnt/backup::archivename
$ borg info /mnt/backup::archivename
Name: archivename
Fingerprint: ...
Comment: This is a better comment
...
</pre>
<h2>SEE ALSO</h2>
<p><i>borg-common(1)</i>, <i>borg-patterns(1)</i>, <i>borg-placeholders(1)</i>, <i>borg-compression(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
