---
title: "borg2-create(1)"
name: "borg2-create"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-create/"
description: "borg-create – Creates a new archive."
---

<p>borg-create - Creates a new archive.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] create [options] NAME [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a backup archive containing all files found while recursively traversing all specified paths. Paths are added to the archive as they are given, which means that if relative paths are desired, the command must be run from the correct directory.</p>
<p>The slashdot hack in paths (recursion roots) is triggered by using <b>/./</b>: <b>/this/gets/stripped/./this/gets/archived</b> means to process that fs object, but strip the prefix on the left side of <b>./</b> from the archived items (in this case, <b>this/gets/archived</b> will be the path in the archived item).</p>
<p>If a recursion root (a path given on the command line or in a patterns file) is a symlink, borg follows it and archives what it points to - using the path you gave. If <b>current</b> is a symlink pointing to the directory <b>20260801-2345</b>, <b>borg create ARCHIVE current</b> thus archives <b>current</b> as a directory (with the metadata of <b>20260801-2345</b>) and recurses into it, archiving the contained fs objects as <b>current/...</b>. As the archived paths do not change when the symlink target changes, the files cache keeps working for such backups.</p>
<p>Note that the symlink itself is then not in the archive (and neither is its target path), so restoring will create a real directory (or file) where the symlink was. If you want the symlink archived as a symlink, do not give it as a recursion root, but let borg find it while recursing (symlinks found that way are never followed). A recursion root that is a symlink with a non-existing target is skipped with a warning.</p>
<p>If you give both a symlink and its target as recursion roots, borg archives the fs objects only once, under the path given first (like for any other root given twice).</p>
<p>When specifying '-' as a path, borg will read data from standard input and create a file named 'stdin' in the created archive from that data. In some cases, it is more appropriate to use --content-from-command. See the section <i>Reading backup data from stdin</i> below for details.</p>
<p>The archive will consume almost no disk space for files or parts of files that have already been stored in other archives.</p>
<p>The <b>--tag</b> option can be used to add a tag to the new archive. To add multiple tags, give it multiple times, e.g. <b>--tag foo --tag bar</b>.</p>
<p>The archive name does not need to be unique; you can and should use the same name for a series of archives. The unique archive identifier is its ID (hash), and you can abbreviate the ID as long as it is unique.</p>
<p>In the archive name, you may use the following placeholders: {now}, {utcnow}, {fqdn}, {hostname}, {user} and some others.</p>
<p>Backup speed is increased by not reprocessing files that are already part of existing archives and were not modified. The detection of unmodified files is done by comparing multiple file metadata values with previous values kept in the files cache.</p>
<p>The files cache is kept locally, one per archive series. If it is missing (e.g. on a fresh machine or after the local cache was removed), borg rebuilds it by reading the archive this one continues from the repository. That archive is the newest one having the same archive attributes as given by <b>--group-by</b>, by default the same series name and the same host. Matching the series name alone would be wrong in a repository shared by multiple machines or users, because they may use the same series name for their own, unrelated data - borg would then rebuild the files cache from a foreign archive, where almost nothing matches, and read and chunk everything again.</p>
<p>Give <b>--group-by name</b> if the same series is written by different hosts on purpose and they see the same files, or add <b>user</b> if one host backs up the same series as different users. Beware of grouping by an attribute that is not stable over time: if e.g. the hostname changes for every backup run (as it might for containers), borg will never find an archive to rebuild the files cache from.</p>
<p>This comparison can operate in different modes as given by <b>--files-cache</b>:</p> <ul> <li>ctime,size,inode (default on POSIX systems)</li> <li>mtime,size,inode (default on Windows)</li> <li>ctime,size (ignore the inode number)</li> <li>mtime,size (ignore the inode number)</li> <li>rechunk,ctime (all files are considered modified - rechunk, cache ctime)</li> <li>rechunk,mtime (all files are considered modified - rechunk, cache mtime)</li> <li>disabled (disable the files cache, all files considered modified - rechunk)</li>
</ul><p>inode number: better safety, but often unstable on network filesystems</p>
<p>Normally, detecting file modifications will take inode information into consideration to improve the reliability of file change detection. This is problematic for files located on sshfs and similar network file systems which do not provide stable inode numbers, such files will always be considered modified. You can use modes without <i>inode</i> in this case to improve performance, but reliability of change detection might be reduced.</p>
<p>ctime vs. mtime: safety vs. speed</p> <ul> <li>ctime is a rather safe way to detect changes to a file (metadata and contents) as it cannot be set from userspace. But a metadata-only change will already update the ctime, so there might be some unnecessary chunking/hashing even without content changes. Some filesystems do not support ctime (change time). E.g. doing a chown or chmod to a file will change its ctime.</li> <li>mtime usually works and only updates if file contents were changed. But mtime can be arbitrarily set from userspace, e.g., to set mtime back to the same value it had before a content change happened. This can be used maliciously as well as well-meant, but in both cases mtime-based cache modes can be problematic.</li>
</ul><p>On Windows, ctime is the file <i>creation</i> time, not the &quot;metadata change time&quot; it is on POSIX systems. A ctime based mode would therefore not notice content changes of a file that keeps its size and inode number, so borg defaults to <b>mtime,size,inode</b> there. If a ctime based mode is given explicitly on Windows, borg warns and uses the corresponding mtime based mode instead: ctime,size,inode -&gt; mtime,size,inode, ctime,size -&gt; mtime,size, rechunk,ctime -&gt; rechunk,mtime.</p> <dl> 
<dt><b>The <b>--files-changed</b> option controls how Borg detects if a file has changed during backup:</b></dt> 

</dl> <ul> <li>ctime (default on POSIX): Use ctime to detect changes. This is the safest option. Not supported on Windows (ctime is file creation time there).</li> <li>mtime (default on Windows): Use mtime to detect changes.</li> <li>disabled: Disable the &quot;file has changed while we backed it up&quot; detection completely. This is not recommended unless you know what you're doing, as it could lead to inconsistent backups if files change during the backup process.</li>
</ul>
<p>The mount points of filesystems or filesystem snapshots should be the same for every creation of a new archive to ensure fast operation. This is because the file cache that is used to determine changed files quickly uses absolute filenames. If this is not possible, consider creating a bind mount to a stable location.</p>
<p>The <b>--progress</b> option shows (from left to right) Original and (uncompressed) deduplicated size (O and U respectively), then the Number of files (N) processed so far, followed by the currently processed path.</p>
<p>Sizes of GB and above are shown with enough decimal places that even MB-sized progress stays visible. On a terminal, this needs a width of at least 110 columns - on narrower terminals, the compact format is used, so that the path stays readable. If the output does not go to a terminal (e.g. into a logfile), the precise format is always used.</p>
<p>When using <b>--stats</b>, you will get some statistics about how much data was added - the deduplicated size there is most interesting as that is how much your repository will grow. <b>--json</b> outputs the same statistics as JSON.</p>
<p>When <b>--stats</b> is used together with <b>--dry-run</b>, only the number of files and the original size are reported. They are computed from file system metadata, without reading the file contents, so a dry run stays fast. As data is not actually read, chunked, and deduplicated during a dry run, the deduplicated size is unknown. The sizes of data read from standard input, from a command's output, or from special files (<b>--read-special</b>) are also unknown in a dry run and counted as zero.</p>
<p>The <b>--stats</b> output also reports the store statistics (lines prefixed with &quot;Store&quot;), taken from the storage layer after this run. These cover the backend and the local store cache: call counts and timings per operation, the load/store data volumes and throughput, and cache hits/misses. &quot;Store backend load volume&quot; and &quot;Store backend store volume&quot; are the bytes actually read from and sent to the backend; a load counts only what missed the cache, and a store counts chunk data together with Borg's own index and metadata writes. The values are approximate because of write buffering and caching. On a repeated backup a near-zero store volume means almost no new data had to be written, because the chunks already exist in the repository (deduplication).</p>
<p>The &quot;Added&quot;, &quot;Modified&quot; and &quot;Unchanged&quot; file counters come from the files-cache comparison described above: &quot;Unchanged&quot; files matched the cached metadata and were not read again (their existing chunks are reused); &quot;Added&quot; and &quot;Modified&quot; files did not match and were read and chunked (new chunks are stored, already-known chunks are deduplicated). The comparison uses the files cache, keyed by the file's absolute path.</p>
<p>For more help on include/exclude patterns, see the <i>borg_patterns</i> command output.</p>
<p>For more help on placeholders, see the <i>borg_placeholders</i> command output.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>NAME</b></dt> 
<dd>specify the archive name</dd> 
<dt><b>PATH</b></dt> 
<dd>paths to archive</dd>
</dl><h3>options</h3> <dl> 
<dt><b>-n<i>,</i><b> --dry-run</b></b></dt> 
<dd>do not create a backup archive</dd> 
<dt><b>-s<b>,</b><b> --stats</b></b></dt> 
<dd>print statistics for the created archive</dd> 
<dt><b>--list</b></dt> 
<dd>output a verbose list of items (files, dirs, ...)</dd> 
<dt><b>--filter</b><i> STATUSCHARS</i></dt> 
<dd>only display items with the given status characters (see description)</dd> 
<dt><b>--json</b></dt> 
<dd>output stats as JSON. Implies <b>--stats</b>.</dd> 
<dt><b>--stdin-name</b><i> NAME</i></dt> 
<dd>use NAME in archive for stdin data (default: 'stdin')</dd> 
<dt><b>--stdin-user</b><i> USER</i></dt> 
<dd>set user USER in archive for stdin data (default: do not store user/uid)</dd> 
<dt><b>--stdin-group</b><i> GROUP</i></dt> 
<dd>set group GROUP in archive for stdin data (default: do not store group/gid)</dd> 
<dt><b>--stdin-mode</b><i> M</i></dt> 
<dd>set mode to M in archive for stdin data (default: 0660)</dd> 
<dt><b>--content-from-command</b></dt> 
<dd>interpret PATH as a command and store its stdout. See also the section 'Reading backup data from stdin' below.</dd> 
<dt><b>--paths-from-stdin</b></dt> 
<dd>read DELIM-separated list of paths to back up from stdin. All control is external: it will back up all files given - no more, no less.</dd> 
<dt><b>--paths-from-command</b></dt> 
<dd>interpret PATH as command and treat its output as <b>--paths-from-stdin</b></dd> 
<dt><b>--paths-from-shell-command</b></dt> 
<dd>interpret PATH as shell command and treat its output as <b>--paths-from-stdin</b></dd> 
<dt><b>--paths-delimiter</b><i> DELIM</i></dt> 
<dd>set path delimiter for <b>--paths-from-stdin</b>, <b>--paths-from-command</b> and <b>--paths-from-shell-command</b> (default: <b>\n</b>)</dd>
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
<dt><b>--exclude-dataless</b></dt> 
<dd>exclude files flagged DATALESS (macOS: placeholder files whose content is not materialized locally, e.g. not-downloaded cloud storage files)</dd>
</dl><h3>Filesystem options</h3> <dl> 
<dt><b>-x<b>,</b><b> --one-file-system</b></b></dt> 
<dd>stay in the same file system and do not store mount points of other file systems - this might behave different from your expectations, see the description below.</dd> 
<dt><b>--numeric-ids</b></dt> 
<dd>only store numeric user and group identifiers</dd> 
<dt><b>--atime</b></dt> 
<dd>do store atime into archive</dd> 
<dt><b>--noctime</b></dt> 
<dd>do not store ctime into archive</dd> 
<dt><b>--nobirthtime</b></dt> 
<dd>do not store birthtime (creation date) into archive</dd> 
<dt><b>--noflags</b></dt> 
<dd>do not read and store flags (e.g. NODUMP, IMMUTABLE) into archive</dd> 
<dt><b>--noacls</b></dt> 
<dd>do not read and store ACLs into archive</dd> 
<dt><b>--noxattrs</b></dt> 
<dd>do not read and store xattrs into archive</dd> 
<dt><b>--sparse</b></dt> 
<dd>detect sparse holes in input and seek over them instead of reading them</dd> 
<dt><b>--digests</b><i> ALGOS</i></dt> 
<dd>compute these hash digests over the full content of each file and store them into the archive items. Comma-separated list of hash algorithm names, e.g. &quot;blake3&quot;, or &quot;none&quot;. default: none</dd> 
<dt><b>--files-cache</b><i> MODE</i></dt> 
<dd>operate files cache in MODE. default: ctime,size,inode (on Windows: mtime,size,inode, because ctime is file creation time there).</dd> 
<dt><b>--group-by</b><i> KEYS</i></dt> 
<dd>comma-separated list of archive attributes identifying the archives this archive belongs to; the newest of them is the archive the files cache is rebuilt from, if the local files cache is missing. valid keys are: name, host, user; default is: name,host</dd> 
<dt><b>--files-changed</b><i> MODE</i></dt> 
<dd>specify how to detect if a file has changed during backup (ctime, mtime, disabled). default: ctime (on Windows: mtime, because ctime is file creation time there).</dd> 
<dt><b>--read-special</b></dt> 
<dd>open and read block and char device files as well as FIFOs as if they were regular files. Also follows symlinks pointing to these kinds of files.</dd> 
<dt><b>--read-special-timeout</b><i> SECONDS</i></dt> 
<dd>when reading from FIFOs or character devices (see --read-special): skip the file with an error if no data arrives for more than SECONDS (this includes waiting for a FIFO's writer to connect). Give 0 to wait forever. default: 1800 seconds.</dd> 
<dt><b>--map</b><i> MAPFILE</i></dt> 
<dd>give a map file describing the content ranges of the (single) input file, so borg does not need to read all of it. See the <i>Input maps</i> section below.</dd> 
<dt><b>--reuse-from</b><i> ARCHIVE</i></dt> 
<dd>reuse the chunks of this reference archive for the input map's <b>same</b> ranges (requires --map). See the <i>Input maps</i> section below.</dd> 
<dt><b>--reuse-path</b><i> PATH</i></dt> 
<dd>archive-internal path of the reference item in the --reuse-from archive (only needed if that archive contains more than one file item).</dd>
</dl><h3>Archive options</h3> <dl> 
<dt><b>--comment</b><i> COMMENT</i></dt> 
<dd>add a comment text to the archive</dd> 
<dt><b>--timestamp</b><i> TIMESTAMP</i></dt> 
<dd>manually specify the archive creation date/time (yyyy-mm-ddThh:mm:ss[(+|-)HH:MM] format, (+|-)HH:MM is the UTC offset, default: local time zone). Alternatively, give a reference file/directory.</dd> 
<dt><b>--chunker-params</b><i> PARAMS</i></dt> 
<dd>specify the chunker parameters (ALGO, CHUNK_MIN_EXP, CHUNK_MAX_EXP, HASH_MASK_BITS, NC_LEVEL). default: the repository default (see borg repo-create), else fastcdc,19,23,21,2</dd> 
<dt><b>-C</b><i> COMPRESSION,<b></b></i><b><b> --compression</b></b><i><b> COMPRESSION</b></i></dt> 
<dd>select compression algorithm, see the output of the &quot;borg help compression&quot; command for details. Default: the repository default (see borg repo-create), else lz4.</dd> 
<dt><b>--tag</b><i> TAG</i></dt> 
<dd>add tag to archive (can be given multiple times)</dd>
</dl><h2>EXAMPLES</h2>
<p><b>Note:</b></p> <p>Archive series and performance: In Borg 2, archives that share the same NAME form an &quot;archive series&quot;. The files cache is maintained per series. For best performance on repeated backups, reuse the same NAME every time you run <b>borg create</b> for the same dataset (e.g. always use <b>my-documents</b>). Frequently changing the NAME (for example by embedding date/time like <b>my-documents-2025-11-10</b>) prevents cache reuse and forces Borg to re-scan and re-chunk files, which can make incremental backups vastly slower. Only vary the NAME if you intentionally want to start a new series.</p><p>If you must vary the archive name but still want cache reuse across names, see the advanced knobs described in <i>upgradenotes2</i> (<b>BORG_FILES_CACHE_SUFFIX</b> and <b>BORG_FILES_CACHE_TTL</b>), but the recommended approach is to keep a stable NAME per series.</p>

<pre># Backup ~/Documents into an archive named &quot;my-documents&quot;
$ borg create my-documents ~/Documents
# same, but list all files as we process them
$ borg create --list my-documents ~/Documents
# Backup /mnt/disk/docs, but strip path prefix using the slashdot hack
$ borg create --repo /path/to/repo docs /mnt/disk/./docs
# Backup ~/Documents and ~/src but exclude pyc files
$ borg create my-files                \
    ~/Documents                       \
    ~/src                             \
    --exclude '*.pyc'
# Backup home directories excluding image thumbnails (i.e. only
# /home/&lt;one directory&gt;/.thumbnails is excluded, not /home/*/*/.thumbnails etc.)
$ borg create my-files /home --exclude 'sh:home/*/.thumbnails'
# Back up the root filesystem into an archive named &quot;root-archive&quot;
# Use zlib compression (good, but slow) — default is LZ4 (fast, low compression ratio)
$ borg create -C zlib,6 --one-file-system root-archive /
# Backup into an archive name like FQDN-root
$ borg create '{fqdn}-root' /
# Back up a remote host locally (&quot;pull&quot; style) using SSHFS
$ mkdir sshfs-mount
$ sshfs root@example.com:/ sshfs-mount
$ cd sshfs-mount
$ borg create example.com-root .
$ cd ..
$ fusermount -u sshfs-mount
# Make a big effort in fine-grained deduplication (big chunk management
# overhead, needs a lot of RAM and disk space; see the formula in the internals docs):
$ borg create --chunker-params fastcdc,10,23,16,2 small /smallstuff
# Backup a raw device (must not be active/in use/mounted at that time)
$ borg create --read-special --chunker-params fixed,4194304 my-sdx /dev/sdX
# Backup a sparse disk image (must not be active/in use/mounted at that time)
$ borg create --sparse --chunker-params fixed,4194304 my-disk my-disk.raw
# No compression (none)
$ borg create --compression none arch ~
# Super fast, low compression (lz4, default)
$ borg create arch ~
# Less fast, higher compression (zlib, N = 0..9)
$ borg create --compression zlib,N arch ~
# Even slower, even higher compression (lzma, N = 0..9)
$ borg create --compression lzma,N arch ~
# Only compress compressible data with lzma,N (N = 0..9)
$ borg create --compression auto,lzma,N arch ~
# Use the short hostname and username as the archive name
$ borg create '{hostname}-{user}' ~
# Back up relative paths by moving into the correct directory first
$ cd /home/user/Documents
# The root directory of the archive will be &quot;projectA&quot;
$ borg create 'daily-projectA' projectA
# Use external command to determine files to archive
# Use --paths-from-stdin with find to back up only files less than 1 MB in size
$ find ~ -size -1000k | borg create --paths-from-stdin small-files-only
# Use --paths-from-command with find to back up files from only a given user
$ borg create --paths-from-command joes-files -- find /srv/samba/shared -user joe
# Use --paths-from-shell-command with find to back up a few files from only a given user -
# BE VERY CAREFUL AND ONLY USE TRUSTED INPUT FOR THE SHELL COMMAND!
$ borg create --paths-from-shell-command some-of-joes-files -- &quot;find /srv/samba/shared -user joe | head&quot;
# Use --paths-from-stdin with --paths-delimiter (for example, for filenames with newlines in them)
$ find ~ -size -1000k -print0 | borg create \
    --paths-from-stdin \
    --paths-delimiter &quot;\0&quot; \
    smallfiles-handle-newline
</pre>
<h2>NOTES</h2>
<p>The <b>--exclude</b> patterns are not like tar. In tar <b>--exclude</b> .bundler/gems will exclude foo/.bundler/gems. In borg it will not, you need to use <b>--exclude</b> '*/.bundler/gems' to get the same effect.</p>
<p>In addition to using <b>--exclude</b> patterns, it is possible to use <b>--exclude-if-present</b> to specify the name of a filesystem object (e.g. a file or folder name) which, when contained within another folder, will prevent the containing folder from being backed up. By default, the containing folder and all of its contents will be omitted from the backup. If, however, you wish to only include the objects specified by <b>--exclude-if-present</b> in your backup, and not include any other contents of the containing folder, this can be enabled through using the <b>--keep-exclude-tags</b> option.</p>
<p>The <b>-x</b> or <b>--one-file-system</b> option excludes directories, that are mountpoints (and everything in them). It detects mountpoints by comparing the device number from the output of <b>stat()</b> of the directory and its parent directory. Specifically, it excludes directories for which <b>stat()</b> reports a device number different from the device number of their parent. In general: be aware that there are directories with device number different from their parent, which the kernel does not consider a mountpoint and also the other way around. Linux examples for this are bind mounts (possibly same device number, but always a mountpoint) and ALL subvolumes of a btrfs (different device number from parent but not necessarily a mountpoint). macOS examples are the apfs mounts of a typical macOS installation. Therefore, when using <b>--one-file-system</b>, you should double-check that the backup works as intended.</p> <h3>Item flags</h3>
<p><b>--list</b> outputs a list of all files, directories and other file system items it considered (no matter whether they had content changes or not). For each item, it prefixes a single-letter flag that indicates type and/or status of the item.</p>
<p>If you are interested only in a subset of that output, you can give e.g. <b>--filter=AME</b> and it will only show regular files with A, M or E status (see below).</p>
<p>A uppercase character represents the status of a regular file relative to the &quot;files&quot; cache (not relative to the repo -- this is an issue if the files cache is not used). Metadata is stored in any case and for 'A' and 'M' also new data chunks are stored. For 'U' all data chunks refer to already existing chunks.</p> <ul> <li>'A' = regular file, added (see also <i>a_status_oddity</i> in the FAQ)</li> <li>'M' = regular file, modified</li> <li>'U' = regular file, unchanged</li> <li>'C' = regular file, it changed while we backed it up</li> <li>'E' = regular file, an error happened while accessing/reading <i>this</i> file</li>
</ul><p>A lowercase character means a file type other than a regular file, borg usually just stores their metadata:</p> <ul> <li>'d' = directory</li> <li>'b' = block device</li> <li>'c' = char device</li> <li>'h' = regular file, hard link (to already seen inodes)</li> <li>'s' = symlink</li> <li>'f' = fifo</li>
</ul><p>Other flags used include:</p> <ul> <li>'+' = included, item would be backed up (if not in dry-run mode)</li> <li>'-' = excluded, item would not be / was not backed up</li> <li>'i' = backup data was read from standard input (stdin)</li> <li>'x' = skipped due to <b>--exclude-dataless</b> (file is flagged DATALESS)</li> <li>'?' = missing status code (if you see this, please file a bug report!)</li>
</ul><h3>Errors and (incomplete) archives</h3>
<p>If an error happens during archive creation (e.g. some file could not be read due to a permission error or some other OS error), borg will log a warning or an error (depending on the type of issue) and continue with the next item.</p>
<p>At the end of the backup, if there were any such issues, borg will exit with a non-zero exit code (usually 1 for warnings).</p>
<p><b>The archive is still saved even if warnings or errors occurred</b>, but it will only contain the data borg was able to read successfully.</p>
<p>You should always check the backup logs and the exit code of the borg command.</p> <h3>Reading backup data from stdin</h3>
<p>There are two methods to read from stdin. Either specify <b>-</b> as path and pipe directly to borg:</p> 
<pre>backup-vm --id myvm --stdout | borg create --repo REPO ARCHIVE -
</pre>
<p>Or use <b>--content-from-command</b> to have Borg manage the execution of the command and piping. If you do so, the first PATH argument is interpreted as command to execute and any further arguments are treated as arguments to the command:</p> 
<pre>borg create --content-from-command --repo REPO ARCHIVE -- backup-vm --id myvm --stdout
</pre>
<p><b>--</b> is used to ensure <b>--id</b> and <b>--stdout</b> are <b>not</b> considered arguments to <b>borg</b> but rather <b>backup-vm</b>.</p>
<p>The difference between the two approaches is that piping to borg creates an archive even if the command piping to borg exits with a failure. In this case, <b>one can end up with truncated output being backed up</b>. Using <b>--content-from-command</b>, in contrast, borg is guaranteed to fail without creating an archive should the command fail. The command is considered failed when it returned a non-zero exit code.</p>
<p>Reading from stdin yields just a stream of data without file metadata associated with it, and the files cache is not needed at all. So it is safe to disable it via <b>--files-cache disabled</b> and speed up backup creation a bit.</p>
<p>By default, the content read from stdin is stored in a file called 'stdin'. Use <b>--stdin-name</b> to change the name.</p> <h3>Input maps</h3>
<p>Usually, borg reads the complete input to determine its contents. If you already know the contents of parts of the input from an external source of truth, you can give that information via <b>--map MAPFILE</b> and borg will not read the known parts. The primary use case is backing up snapshots of large block devices (e.g. LVM thin volumes), where the storage layer knows which ranges are in use.</p>
<p>The map file must describe the whole input: one range per line, in the form <b>START LENGTH STATE</b> (byte values, decimal or 0x-prefixed hexadecimal). The ranges must be sorted, non-overlapping and contiguous, starting at offset 0 and covering the exact input size. <b>#</b> starts a comment, empty lines are ignored. STATE is one of:</p> <ul> <li><b>data</b>: the range's contents are read and backed up.</li> <li><b>zero</b>: the range is known to read as all-zero bytes. borg stores a hole (all-zero range) of that size without reading the range.</li> <li><b>same</b>: the range is known to be identical to the same range of the input backed up in the <b>--reuse-from REFARCHIVE</b> reference archive (usually: the previous backup of an earlier snapshot of the same device). borg reuses the reference archive's chunks for such ranges without reading them. This state requires <b>--reuse-from</b>.</li>
</ul><p><b>The map is trusted</b>: if it is wrong (e.g. a range marked <b>zero</b> actually contains data, or a range marked <b>same</b> actually changed), the archive will not match the input and borg cannot detect that. Independently verify the source producing the maps, and consider doing a periodic full read backup (without <b>--map</b>).</p>
<p>For LVM thin volume snapshots, maps can be generated from <b>thin_dump</b> / <b>thin_delta</b> XML with the <b>scripts/lvm-thin-map.py</b> converter from the borg sources; its docstring shows the complete workflow.</p>
<p><b>--map</b> requires giving exactly one input path, which must be a regular file or (with <b>--read-special</b>) a block device.</p>
<p>The reference archive must contain exactly one file item; if it contains more, select the reference item with <b>--reuse-path PATH</b> (its archive-internal path). Reference chunks that only partially overlap <b>same</b> ranges are re-read from the input, so any chunker gives correct results - but a fixed block size chunker (e.g. <b>--chunker-params fixed,4194304</b>, same parameters as used for the reference archive) avoids re-reading at the edges of changed ranges and gives stable chunk boundaries across backups.</p> <h3>Feeding all file paths from externally</h3>
<p>Usually, you give a starting path (recursion root) to borg and then borg automatically recurses, finds and backs up all fs objects contained in there (optionally considering include/exclude rules).</p>
<p>If you need more control and you want to give every single fs object path to borg (maybe implementing your own recursion or your own rules), you can use <b>--paths-from-stdin</b>, <b>--paths-from-command</b> or <b>--paths-from-shell-command</b> (with the latter two, borg will fail to create an archive should the command fail).</p>
<p>Borg supports paths with the slashdot hack to strip path prefixes here also. So, be careful not to unintentionally trigger that.</p>
<p>Symlinks given this way are never followed (unlike recursion roots are), they are archived as symlinks.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-delete/">borg-delete</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-prune/">borg-prune</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-check/">borg-check</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-patterns/">borg-patterns</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-placeholders/">borg-placeholders</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-compression/">borg-compression</a>(1)</i>, <i>borg-repo-create(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
