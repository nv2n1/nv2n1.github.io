---
title: "borg-mount(1)"
name: "borg-mount"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-mount/"
description: "borg-mount – Mount archive or an entire repository as a FUSE filesystem"
---

<p>borg-mount - Mount archive or an entire repository as a FUSE filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] mount [options] REPOSITORY_OR_ARCHIVE
    MOUNTPOINT [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>This command mounts a repository or an archive as a FUSE filesystem. This can be useful for browsing or restoring individual files.</p>
<p>When restoring, take into account that the current FUSE implementation does not support special filesystem flags and ACLs.</p>
<p>When mounting a repository, the top directories will be named like the archives and the directory structure below these will be loaded on-demand from the repository when entering these directories, so expect some delay.</p>
<p><b>Note:</b></p> <p>Borg stores symbolic links as-is. Consequently, when an archive or repository is mounted, symbolic links may resolve to locations outside of the mountpoint, either because they are absolute or because relative links traverse outside of the mounted tree.</p><p>Normal UNIX pathname resolution applies: most tools follow symbolic links by default and may therefore access files or directories that are not part of the mounted archive. Consequently, operations intended to inspect archived data may instead access &quot;live&quot; data from the host filesystem.</p>
<p>On Linux, this can be prevented by remounting the mountpoint with the <b>nosymfollow</b> VFS mount option, for example:</p> <p>borg mount &lt;repo path&gt; &lt;mountpoint&gt; mount -o remount,nosymfollow &lt;repo path&gt; &lt;mountpoint&gt;</p><p>Alternatively, access the mounted archive from an appropriately isolated environment (for example, a container or <b>chroot</b>).</p>
<p>Unless the <b>--foreground</b> option is given the command will run in the background until the filesystem is <b>unmounted</b>.</p>
<p>Performance tips:</p> <ul> <li>when doing a &quot;whole repository&quot; mount: do not enter archive directories if not needed; this avoids on-demand loading.</li> <li>only mount a specific archive, not the whole repository.</li> <li>only mount specific paths in a specific archive, not the complete archive.</li>
</ul><p>The command <b>borgfs</b> provides a wrapper for <b>borg mount</b>. This can also be used in fstab entries: <b>/path/to/repo /mnt/point fuse.borgfs defaults,noauto 0 0</b></p>
<p>To allow a regular user to use fstab entries, add the <b>user</b> option: <b>/path/to/repo /mnt/point fuse.borgfs defaults,noauto,user 0 0</b></p>
<p>For FUSE configuration and mount options, see the <a href="/docs/linux/man/8-mount-fuse/">mount.fuse</a>(8) manual page.</p>
<p>Borg's default behavior is to use the archived user and group names of each file and map them to the system's respective user and group ids. Alternatively, using <b>numeric-ids</b> will instead use the archived user and group ids without any mapping.</p>
<p>The <b>uid</b> and <b>gid</b> mount options (implemented by Borg) can be used to override the user and group ids of all files (i.e., <b>borg mount -o</b> <b>uid=1000,gid=1000</b>).</p>
<p>The man page references <b>user_id</b> and <b>group_id</b> mount options (implemented by FUSE) which specify the user and group id of the mount owner (aka, the user who does the mounting). It is set automatically by libfuse (or the filesystem if libfuse is not used). However, you should not specify these manually. Unlike the <b>uid</b> and <b>gid</b> mount options which affect all files, <b>user_id</b> and <b>group_id</b> affect the user and group id of the mounted (base) directory.</p>
<p>Additional mount options supported by borg:</p> <ul> <li><b>versions</b>: when used with a repository mount, this gives a merged, versioned view of the files in the archives. EXPERIMENTAL; the layout may change in the future.</li> <li><b>allow_damaged_files</b>: by default damaged files (where missing chunks were replaced with runs of zeros by <b>borg check --repair</b>) are not readable and return EIO (I/O error). Set this option to read such files.</li> <li><b>ignore_permissions</b>: for security reasons the <b>default_permissions</b> mount option is internally enforced by borg. <b>ignore_permissions</b> can be given to not enforce <b>default_permissions</b>.</li>
</ul><p>The BORG_MOUNT_DATA_CACHE_ENTRIES environment variable is meant for advanced users to tweak the performance. It sets the number of cached data chunks; additional memory usage can be up to ~8 MiB times this number. The default is the number of CPU cores.</p>
<p>When the daemonized process receives a signal or crashes, it does not unmount. Unmounting in these cases could cause an active rsync or similar process to unintentionally delete data.</p>
<p>When running in the foreground, ^C/SIGINT cleanly unmounts the filesystem, but other signals or crashes do not.</p>
<p>Debugging:</p>
<p><b>borg mount</b> usually daemonizes and the daemon process sends stdout/stderr to /dev/null. Thus, you need to either use <b>-f / --foreground</b> to make it stay in the foreground and not daemonize, or use <b>BORG_LOGGING_CONF</b> to reconfigure the logger to output to a file.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPOSITORY_OR_ARCHIVE</b></dt> 
<dd>repository or archive to mount</dd> 
<dt><b>MOUNTPOINT</b></dt> 
<dd>where to mount filesystem</dd> 
<dt><b>PATH</b></dt> 
<dd>paths to extract; patterns are supported</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--consider-checkpoints</b></dt> 
<dd>Show checkpoint archives in the repository contents list (default: hidden).</dd> 
<dt><b>-f<i>,</i><b> --foreground</b></b></dt> 
<dd>stay in foreground, do not daemonize</dd> 
<dt><b>-o</b></dt> 
<dd>Extra mount options</dd> 
<dt><b>--numeric-owner</b></dt> 
<dd>deprecated, use <b>--numeric-ids</b> instead</dd> 
<dt><b>--numeric-ids</b></dt> 
<dd>use numeric user and group identifiers from archive(s)</dd>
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
<dt><b>--strip-components</b><i> NUMBER</i></dt> 
<dd>Remove the specified number of leading path elements. Paths with fewer elements will be silently skipped.</dd>
</dl><h2>SEE ALSO</h2>
<p><i>borg-common(1)</i>, <i>borg-umount(1)</i>, <i>borg-extract(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
