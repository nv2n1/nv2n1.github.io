---
title: "borg-create(1)"
name: "borg-create"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-create/"
description: "borg-create – Create new archive"
---

<p>borg-create - Create new archive</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] create [options] ARCHIVE [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a backup archive containing all files found while recursively traversing all paths specified. Paths are added to the archive as they are given, which means that if relative paths are desired, the command has to be run from the correct directory.</p>
<p>The slashdot hack in paths (recursion roots) is triggered by using <b>/./</b>: <b>/this/gets/stripped/./this/gets/archived</b> means to process that filesystem object, but strip the prefix on the left side of <b>./</b> from the archived items (in this case, <b>this/gets/archived</b> will be the path in the archived item).</p>
<p>When giving '-' as a path, Borg will read data from standard input and create a file 'stdin' in the created archive from that data. In some cases, it is more appropriate to use <b>--content-from-command</b>. See section &quot;Reading from stdin&quot; below for details.</p>
<p>The archive will consume almost no disk space for files or parts of files that have already been stored in other archives.</p>
<p>The archive name needs to be unique. It must not end in '.checkpoint' or '.checkpoint.N' (with N being a number), because these names are used for checkpoints and treated in special ways.</p>
<p>In the archive name, you may use the following placeholders: {now}, {utcnow}, {fqdn}, {hostname}, {user} and some others.</p>
<p>Backup speed is increased by not reprocessing files that are already part of existing archives and weren't modified. The detection of unmodified files is done by comparing multiple file metadata values with previous values kept in the files cache.</p>
<p>This comparison can operate in different modes as given by <b>--files-cache</b>:</p> <ul> <li>ctime,size,inode (default)</li> <li>mtime,size,inode (default behavior of borg versions older than 1.1.0rc4)</li> <li>ctime,size (ignore the inode number)</li> <li>mtime,size (ignore the inode number)</li> <li>rechunk,ctime (all files are considered modified - rechunk, cache ctime)</li> <li>rechunk,mtime (all files are considered modified - rechunk, cache mtime)</li> <li>disabled (disable the files cache, all files considered modified - rechunk)</li>
</ul><p>inode number: better safety, but often unstable on network file systems</p>
<p>Normally, detecting file modifications will take inode information into consideration to improve the reliability of file change detection. This is problematic for files located on SSHFS and similar network file systems which do not provide stable inode numbers; such files will always be considered modified. You can use modes without <i>inode</i> in this case to improve performance, but the reliability of change detection might be reduced.</p>
<p>ctime vs. mtime: safety vs. speed</p> <ul> <li>ctime is a rather safe way to detect changes to a file (metadata and contents) as it cannot be set from user space. However, a metadata-only change will already update the ctime, so there might be some unnecessary chunking/hashing even without content changes. Some file systems do not support ctime (change time). For example, doing a chown or chmod to a file will change its ctime.</li> <li>mtime usually works and only updates if file contents were changed. But mtime can be arbitrarily set from user space, e.g., to set mtime back to the same value it had before a content change happened. This can be used maliciously as well as well-meant, but in both cases mtime-based cache modes can be problematic.</li>
</ul><p>The <b>--files-changed</b> option controls how Borg detects if a file has changed during backup:</p> <ul> <li>ctime (default): Use ctime to detect changes. This is the safest option.</li> <li>mtime: Use mtime to detect changes.</li> <li>disabled: Disable the &quot;file has changed while we backed it up&quot; detection completely. This is not recommended unless you know what you're doing, as it could lead to inconsistent backups if files change during the backup process.</li>
</ul><p>The mount points of file systems or file system snapshots should be the same for every creation of a new archive to ensure fast operation. This is because the file cache that is used to determine changed files quickly uses absolute file names. If this is not possible, consider creating a bind mount to a stable location.</p>
<p>The <b>--progress</b> option shows (from left to right) Original, Compressed and Deduplicated (O, C and D, respectively), then the number of files (N) processed so far, followed by the currently processed path.</p>
<p>When using <b>--stats</b>, you will get some statistics about how much data was added - the &quot;This Archive&quot; deduplicated size there is most interesting as that is how much your repository will grow. Please note that the &quot;All archives&quot; stats refer to the state after creation. <b>--stats</b> can be slow - if you want something faster, use <b>--quick-stats</b> (this skips the repository-wide &quot;All archives&quot; and chunk index statistics). The <b>--stats</b> / <b>--quick-stats</b> and <b>--dry-run</b> options are mutually exclusive because the data is not actually compressed and deduplicated during a dry run.</p>
<p>For more help on include/exclude patterns, see the <i>borg_patterns</i> command output.</p>
<p>For more help on placeholders, see the <i>borg_placeholders</i> command output.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>ARCHIVE</b></dt> 
<dd>name of archive to create (must be also a valid directory name)</dd> 
<dt><b>PATH</b></dt> 
<dd>paths to archive</dd>
</dl><h3>options</h3> <dl> 
<dt><b>-n<i>,</i><b> --dry-run</b></b></dt> 
<dd>do not create a backup archive</dd> 
<dt><b>-s<b>,</b><b> --stats</b></b></dt> 
<dd>print statistics for the created archive</dd> 
<dt><b>--quick-stats</b></dt> 
<dd>print only archive statistics, skipping repository-wide statistics</dd> 
<dt><b>--list</b></dt> 
<dd>output verbose list of items (files, dirs, ...)</dd> 
<dt><b>--filter</b><i> STATUSCHARS</i></dt> 
<dd>only display items with the given status characters (see description)</dd> 
<dt><b>--json</b></dt> 
<dd>output stats as JSON. Implies <b>--stats</b>.</dd> 
<dt><b>--no-cache-sync</b></dt> 
<dd>experimental: do not synchronize the cache. Implies not using the files cache.</dd> 
<dt><b>--stdin-name</b><i> NAME</i></dt> 
<dd>use NAME in archive for stdin data (default: 'stdin')</dd> 
<dt><b>--stdin-user</b><i> USER</i></dt> 
<dd>set user USER in archive for stdin data (default: 'root')</dd> 
<dt><b>--stdin-group</b><i> GROUP</i></dt> 
<dd>set group GROUP in archive for stdin data (default: 'wheel')</dd> 
<dt><b>--stdin-mode</b><i> M</i></dt> 
<dd>set mode to M in archive for stdin data (default: 0660)</dd> 
<dt><b>--content-from-command</b></dt> 
<dd>interpret PATH as command and store its stdout. See also section Reading from stdin below.</dd> 
<dt><b>--paths-from-stdin</b></dt> 
<dd>read DELIM-separated list of paths to backup from stdin. All control is external: it will back up all files given - no more, no less.</dd> 
<dt><b>--paths-from-command</b></dt> 
<dd>interpret PATH as command and treat its output as <b>--paths-from-stdin</b></dd> 
<dt><b>--paths-delimiter</b><i> DELIM</i></dt> 
<dd>set path delimiter for <b>--paths-from-stdin</b> and <b>--paths-from-command</b> (default: <b>\n</b>)</dd>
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
<dt><b>--exclude-nodump</b></dt> 
<dd>exclude files flagged NODUMP</dd> 
<dt><b>--exclude-dataless</b></dt> 
<dd>exclude files flagged DATALESS (macOS: placeholder files whose content is not materialized locally, e.g. not-downloaded cloud storage files)</dd>
</dl><h3>Filesystem options</h3> <dl> 
<dt><b>-x<b>,</b><b> --one-file-system</b></b></dt> 
<dd>stay in the same file system and do not store mount points of other file systems - this might behave different from your expectations, see the description below.</dd> 
<dt><b>--numeric-owner</b></dt> 
<dd>deprecated, use <b>--numeric-ids</b> instead</dd> 
<dt><b>--numeric-ids</b></dt> 
<dd>only store numeric user and group identifiers</dd> 
<dt><b>--noatime</b></dt> 
<dd>do not store atime into archive</dd> 
<dt><b>--atime</b></dt> 
<dd>do store atime into archive</dd> 
<dt><b>--noctime</b></dt> 
<dd>do not store ctime into archive</dd> 
<dt><b>--nobirthtime</b></dt> 
<dd>do not store birthtime (creation date) into archive</dd> 
<dt><b>--nobsdflags</b></dt> 
<dd>deprecated, use <b>--noflags</b> instead</dd> 
<dt><b>--noflags</b></dt> 
<dd>do not read and store flags (e.g. NODUMP, IMMUTABLE) into archive</dd> 
<dt><b>--noacls</b></dt> 
<dd>do not read and store ACLs into archive</dd> 
<dt><b>--noxattrs</b></dt> 
<dd>do not read and store xattrs into archive</dd> 
<dt><b>--sparse</b></dt> 
<dd>detect sparse holes in input (supported only by fixed chunker)</dd> 
<dt><b>--files-cache</b><i> MODE</i></dt> 
<dd>operate files cache in MODE. default: ctime,size,inode</dd> 
<dt><b>--files-changed</b><i> MODE</i></dt> 
<dd>specify how to detect if a file has changed during backup (ctime, mtime, disabled). default: ctime</dd> 
<dt><b>--read-special</b></dt> 
<dd>open and read block and char device files as well as FIFOs as if they were regular files. Also follows symlinks pointing to these kinds of files.</dd>
</dl><h3>Archive options</h3> <dl> 
<dt><b>--comment</b><i> COMMENT</i></dt> 
<dd>add a comment text to the archive</dd> 
<dt><b>--timestamp</b><i> TIMESTAMP</i></dt> 
<dd>manually specify the archive creation date/time (UTC, yyyy-mm-ddThh:mm:ss format). Alternatively, give a reference file/directory.</dd> 
<dt><b>-c</b><i> SECONDS,<b></b></i><b><b> --checkpoint-interval</b></b><i><b> SECONDS</b></i></dt> 
<dd>write checkpoint every SECONDS seconds (Default: 1800)</dd> 
<dt><b>--chunker-params</b><i> PARAMS</i></dt> 
<dd>specify the chunker parameters (ALGO, CHUNK_MIN_EXP, CHUNK_MAX_EXP, HASH_MASK_BITS, HASH_WINDOW_SIZE). default: buzhash,19,23,21,4095</dd> 
<dt><b>-C</b><i> COMPRESSION,<b></b></i><b><b> --compression</b></b><i><b> COMPRESSION</b></i></dt> 
<dd>select compression algorithm, see the output of the &quot;borg help compression&quot; command for details.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Backup ~/Documents into an archive named &quot;my-documents&quot;
$ borg create /path/to/repo::my-documents ~/Documents
# same, but list all files as we process them
$ borg create --list /path/to/repo::my-documents ~/Documents
# Backup /mnt/disk/docs, but strip path prefix using the slashdot hack
$ borg create /path/to/repo::docs /mnt/disk/./docs
# Backup ~/Documents and ~/src but exclude pyc files
$ borg create /path/to/repo::my-files \
    ~/Documents                       \
    ~/src                             \
    --exclude '*.pyc'
# Backup home directories excluding image thumbnails (i.e. only
# /home/&lt;one directory&gt;/.thumbnails is excluded, not /home/*/*/.thumbnails etc.)
$ borg create /path/to/repo::my-files /home \
    --exclude 'sh:home/*/.thumbnails'
# Backup the root filesystem into an archive named &quot;root-YYYY-MM-DD&quot;
# use zlib compression (good, but slow) - default is lz4 (fast, low compression ratio)
$ borg create -C zlib,6 --one-file-system /path/to/repo::root-{now:%Y-%m-%d} /
# Backup onto a remote host (&quot;push&quot; style) via ssh to port 2222,
# logging in as user &quot;borg&quot; and storing into /path/to/repo
$ borg create ssh://borg@backup.example.org:2222/path/to/repo::{fqdn}-root-{now} /
# Backup a remote host locally (&quot;pull&quot; style) using sshfs
$ mkdir sshfs-mount
$ sshfs root@example.com:/ sshfs-mount
$ cd sshfs-mount
$ borg create /path/to/repo::example.com-root-{now:%Y-%m-%d} .
$ cd ..
$ fusermount -u sshfs-mount
# Make a big effort in fine granular deduplication (big chunk management
# overhead, needs a lot of RAM and disk space, see formula in internals
# docs - same parameters as borg &lt; 1.0 or attic):
$ borg create --chunker-params buzhash,10,23,16,4095 /path/to/repo::small /smallstuff
# Backup a raw device (must not be active/in use/mounted at that time)
$ borg create --read-special --chunker-params fixed,4194304 /path/to/repo::my-sdx /dev/sdX
# Backup a sparse disk image (must not be active/in use/mounted at that time)
$ borg create --sparse --chunker-params fixed,4194304 /path/to/repo::my-disk my-disk.raw
# No compression (none)
$ borg create --compression none /path/to/repo::arch ~
# Super fast, low compression (lz4, default)
$ borg create /path/to/repo::arch ~
# Less fast, higher compression (zlib, N = 0..9)
$ borg create --compression zlib,N /path/to/repo::arch ~
# Even slower, even higher compression (lzma, N = 0..9)
$ borg create --compression lzma,N /path/to/repo::arch ~
# Only compress compressible data with lzma,N (N = 0..9)
$ borg create --compression auto,lzma,N /path/to/repo::arch ~
# Use short hostname, user name and current time in archive name
$ borg create /path/to/repo::{hostname}-{user}-{now} ~
# Similar, use the same datetime format that is default as of borg 1.1
$ borg create /path/to/repo::{hostname}-{user}-{now:%Y-%m-%dT%H:%M:%S} ~
# As above, but add nanoseconds
$ borg create /path/to/repo::{hostname}-{user}-{now:%Y-%m-%dT%H:%M:%S.%f} ~
# Backing up relative paths by moving into the correct directory first
$ cd /home/user/Documents
# The root directory of the archive will be &quot;projectA&quot;
$ borg create /path/to/repo::daily-projectA-{now:%Y-%m-%d} projectA
# Use external command to determine files to archive
# Use --paths-from-stdin with find to only backup files less than 1MB in size
$ find ~ -size -1000k | borg create --paths-from-stdin /path/to/repo::small-files-only
# Use --paths-from-command with find to only backup files from a given user
$ borg create --paths-from-command /path/to/repo::joes-files -- find /srv/samba/shared -user joe
# Use --paths-from-stdin with --paths-delimiter (for example, for filenames with newlines in them)
$ find ~ -size -1000k -print0 | borg create \
    --paths-from-stdin \
    --paths-delimiter &quot;\0&quot; \
    /path/to/repo::smallfiles-handle-newline
</pre>
<h2>NOTES</h2>
<p>The <b>--exclude</b> patterns are not like tar. In tar <b>--exclude</b> .bundler/gems will exclude foo/.bundler/gems. In borg it will not, you need to use <b>--exclude</b> '*/.bundler/gems' to get the same effect.</p>
<p>In addition to using <b>--exclude</b> patterns, it is possible to use <b>--exclude-if-present</b> to specify the name of a filesystem object (e.g. a file or folder name) which, when contained within another folder, will prevent the containing folder from being backed up. By default, the containing folder and all of its contents will be omitted from the backup. If, however, you wish to only include the objects specified by <b>--exclude-if-present</b> in your backup, and not include any other contents of the containing folder, this can be enabled through using the <b>--keep-exclude-tags</b> option.</p>
<p>The <b>-x</b> or <b>--one-file-system</b> option excludes directories that are mount points (and everything in them). It detects mount points by comparing the device number from the output of <b>stat()</b> of the directory and its parent directory. Specifically, it excludes directories for which <b>stat()</b> reports a device number different from the device number of their parent. In general: be aware that there are directories with device numbers different from their parent, which the kernel does not consider mount points, and vice versa. Linux examples for this are bind mounts (possibly same device number, but always a mount point) and all subvolumes of a Btrfs file system (different device numbers from the parent but not necessarily mount points). macOS examples are the APFS mounts of a typical macOS installation. Therefore, when using <b>--one-file-system</b>, you should double-check that the backup works as intended.</p> <h3>Error handling</h3>
<p>When Borg encounters a file or directory it cannot read (e.g., due to permission denied, or another process holding an exclusive lock on Windows), it will:</p> <ul> <li>Log a warning message.</li> <li>Skip that file or directory and continue backing up the remaining files.</li> <li>Exit with a Warning RC at the end of the operation.</li>
</ul><p>This ensures that a single problematic file does not abort your entire backup. You should check your logs for these warnings to ensure that all important data is being backed up.</p> <h3>Item flags</h3>
<p><b>--list</b> outputs a list of all files, directories and other file system items it considered (no matter whether they had content changes or not). For each item, it prefixes a single-letter flag that indicates type and/or status of the item.</p>
<p>If you are interested only in a subset of that output, you can give e.g. <b>--filter=AME</b> and it will only show regular files with A, M or E status (see below).</p>
<p>A uppercase character represents the status of a regular file relative to the &quot;files&quot; cache (not relative to the repo -- this is an issue if the files cache is not used). Metadata is stored in any case and for 'A' and 'M' also new data chunks are stored. For 'U' all data chunks refer to already existing chunks.</p> <ul> <li>'A' = regular file, added (see also <i>a_status_oddity</i> in the FAQ)</li> <li>'M' = regular file, modified</li> <li>'U' = regular file, unchanged</li> <li>'C' = regular file, it changed while we backed it up</li> <li>'E' = regular file, an error happened while accessing/reading <i>this</i> file</li>
</ul><p>A lowercase character means a file type other than a regular file, borg usually just stores their metadata:</p> <ul> <li>'d' = directory</li> <li>'b' = block device</li> <li>'c' = char device</li> <li>'h' = regular file, hardlink (to already seen inodes)</li> <li>'s' = symlink</li> <li>'f' = fifo</li>
</ul><p>Other flags used include:</p> <ul> <li>'i' = backup data was read from standard input (stdin)</li> <li>'-' = dry run, item was <i>not</i> backed up</li> <li>'x' = excluded, item was <i>not</i> backed up</li> <li>'?' = missing status code (if you see this, please file a bug report!)</li>
</ul><h3>Reading backup data from stdin</h3>
<p>There are two methods to read from stdin. Either specify <b>-</b> as path and pipe directly to borg:</p> 
<pre>backup-vm --id myvm --stdout | borg create REPO::ARCHIVE -
</pre>
<p>Or use <b>--content-from-command</b> to have Borg manage the execution of the command and piping. If you do so, the first PATH argument is interpreted as command to execute and any further arguments are treated as arguments to the command:</p> 
<pre>borg create --content-from-command REPO::ARCHIVE -- backup-vm --id myvm --stdout
</pre>
<p><b>--</b> is used to ensure <b>--id</b> and <b>--stdout</b> are <b>not</b> considered arguments to <b>borg</b> but rather <b>backup-vm</b>.</p>
<p>The difference between the two approaches is that piping to borg creates an archive even if the command piping to borg exits with a failure. In this case, <b>one can end up with truncated output being backed up</b>. Using <b>--content-from-command</b>, in contrast, borg is guaranteed to fail without creating an archive should the command fail. The command is considered failed when it returned a non-zero exit code.</p>
<p>Reading from stdin yields just a stream of data without file metadata associated with it, and the files cache is not needed at all. So it is safe to disable it via <b>--files-cache disabled</b> and speed up backup creation a bit.</p>
<p>By default, the content read from stdin is stored in a file called 'stdin'. Use <b>--stdin-name</b> to change the name.</p> <h3>Feeding all file paths from externally</h3>
<p>Usually, you give a starting path (recursion root) to borg and then borg automatically recurses, finds and backs up all fs objects contained in there (optionally considering include/exclude rules).</p>
<p>If you need more control and you want to give every single fs object path to borg (maybe implementing your own recursion or your own rules), you can use <b>--paths-from-stdin</b> or <b>--paths-from-command</b> (with the latter, borg will fail to create an archive should the command fail).</p>
<p>Borg supports paths with the slashdot hack to strip path prefixes here also. So, be careful not to unintentionally trigger that.</p> <h2>SEE ALSO</h2>
<p><i>borg-common(1)</i>, <i>borg-delete(1)</i>, <i>borg-prune(1)</i>, <i>borg-check(1)</i>, <i>borg-patterns(1)</i>, <i>borg-placeholders(1)</i>, <i>borg-compression(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
