---
title: "borg2-extract(1)"
name: "borg2-extract"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-extract/"
description: "borg-extract – Extracts archive contents."
---

<p>borg-extract - Extracts archive contents.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] extract [options] NAME [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>This command extracts the contents of an archive.</p>
<p>By default, the entire archive is extracted, but a subset of files and directories can be selected by passing a list of <b>PATH</b> arguments. The default interpretation for the paths to extract is <i>pp:</i> which is a literal path-prefix match. If you want to use e.g. a wildcard, you must select a different pattern style such as <i>sh:</i> or <i>fm:</i>. See <i>borg_patterns</i> for more information.</p>
<p>The file selection can be further restricted by using the <b>--exclude</b> option. For more help on include/exclude patterns, see the <i>borg_patterns</i> command output.</p>
<p>By using <b>--dry-run</b>, you can do all extraction steps except actually writing the output data: reading metadata and data chunks from the repository, checking the hash/HMAC, decrypting, and decompressing.</p>
<p><b>--progress</b> can be slower than no progress display, since it makes one additional pass over the archive metadata.</p>
<p>Extracting into a non-empty directory replaces existing files that are in the way and leaves all other existing files as they are. The result is a mix of the files that were there before and the extracted files, which might not be what you want - especially not by accident in a directory that is in use (e.g. your home directory). Thus, borg refuses to extract into a non-empty directory unless <b>--continue</b> is given (<b>--dry-run</b> and <b>--stdout</b> do not write into the directory, so they always work). The usual way to restore is to extract into a new, empty directory: after that, the directory has exactly the contents of the extracted archive (or of the selected part of it).</p>
<p><b>--continue</b> extracts into a non-empty directory. It is made for continuing a previously interrupted extraction of the same archive into the same directory: an existing regular file that has the same type, permissions (mode), size and modification time as the archived file is considered to be fully extracted already and is skipped. Everything else is extracted, replacing existing files. Files that are in the directory, but not in the archive, are left as they are. <b>--continue</b> is thus also needed to restore files into an existing directory tree. Note that a file that was damaged without a change of its size and modification time (e.g. by bit rot) is skipped, not replaced: remove it before extracting it.</p>
<p>If a file's content chunks are missing from the repository or are corrupted (they fail authentication, decryption or decompression), the extraction does not abort: each such chunk is written as all-zero data of the correct size, an error naming the chunk is logged, the file is reported with a warning and the exit code is a warning. The extracted file thus has the correct size and metadata, but wrong (all-zero) content where the damaged chunks were. Run <b>borg check</b> to find out which chunks and archives are affected. This also applies to <b>--dry-run</b> (which thus can be used to find unreadable files) and <b>--stdout</b>.</p>
<p>When using <b>--stats</b>, borg reports the store statistics (lines prefixed with &quot;Store&quot;) for the extraction: per-operation call counts and timings, the load/store data volumes and throughput, and cache hits/misses. This includes <b>--dry-run</b> extractions.</p>
<p><b>Note:</b></p> <p>Currently, extract always writes into the current working directory (&quot;.&quot;), so make sure you <b>cd</b> to the right place before calling <b>borg extract</b>.</p><p>When parent directories are not extracted (because of using file/directory selection or any other reason), Borg cannot restore parent directories' metadata, e.g., owner, group, permissions, etc.</p>
<p><b>Note:</b></p> <p>Restoring some file metadata requires root privileges (or equivalent capabilities). This includes the owner and group of files, device nodes, privileged file flags (like immutable or append-only) and privileged extended attributes (like Linux capabilities or <b>trusted.*</b> xattrs).</p><p>When running as a normal user, borg still extracts the file contents, but the extracted files are owned by the invoking user (the failure to restore ownership is silently ignored: no warning, exit code unaffected), privileged flags are skipped while the other flags are still set, and privileged xattrs and device nodes are skipped with a warning. <b>--numeric-ids</b> does not change this, it only selects whether the archived numeric IDs or the archived user/group names are used. To restore all metadata, run <b>borg extract</b> as root.</p>
<h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>NAME</b></dt> 
<dd>specify the archive name</dd> 
<dt><b>PATH</b></dt> 
<dd>paths to extract; patterns are supported</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--list</b></dt> 
<dd>output a verbose list of items (files, dirs, ...)</dd> 
<dt><b>-s<i>,</i><b> --stats</b></b></dt> 
<dd>print store statistics for the extraction</dd> 
<dt><b>-n<b>,</b><b> --dry-run</b></b></dt> 
<dd>do not actually change any files</dd> 
<dt><b>--numeric-ids</b></dt> 
<dd>only use numeric user and group identifiers</dd> 
<dt><b>--noflags</b></dt> 
<dd>do not extract/set flags (e.g. NODUMP, IMMUTABLE)</dd> 
<dt><b>--noacls</b></dt> 
<dd>do not extract/set ACLs</dd> 
<dt><b>--noxattrs</b></dt> 
<dd>do not extract/set xattrs</dd> 
<dt><b>--stdout</b></dt> 
<dd>write all extracted data to stdout</dd> 
<dt><b>--sparse</b></dt> 
<dd>create holes in the output sparse file from all-zero chunks</dd> 
<dt><b>--continue</b></dt> 
<dd>extract into a non-empty directory, e.g. to continue a previously interrupted extraction of the same archive: skip files that are fully extracted already, replace other existing files</dd>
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
<pre># Extract entire archive (into the current directory, which must be empty)
$ borg extract my-files
# Continue an interrupted extraction (or extract into a non-empty directory)
$ borg extract --continue my-files
# Extract entire archive and list files while processing
$ borg extract --list my-files
# Verify whether an archive could be successfully extracted, but do not write files to disk
$ borg extract --dry-run my-files
# Extract the &quot;src&quot; directory
$ borg extract my-files home/USERNAME/src
# Extract the &quot;src&quot; directory but exclude object files
$ borg extract my-files home/USERNAME/src --exclude '*.o'
# Extract only the C files
$ borg extract my-files 'sh:home/USERNAME/src/*.c'
# Restore a raw device (must not be active/in use/mounted at that time)
$ borg extract --stdout my-sdx | dd of=/dev/sdx bs=10M
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-mount/">borg-mount</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
