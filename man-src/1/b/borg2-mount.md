---
title: "borg2-mount(1)"
name: "borg2-mount"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-mount/"
description: "borg-mount – Mounts an archive or an entire repository as a FUSE filesystem."
---

<p>borg-mount - Mounts an archive or an entire repository as a FUSE filesystem.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] mount [options] MOUNTPOINT [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>This command mounts a repository or an archive as a FUSE filesystem. This can be useful for browsing or restoring individual files.</p>
<p>When restoring, take into account that the current FUSE implementation does not support special fs flags. On Linux, POSIX ACLs of the archived fs objects are exposed (read-only) via the <b>system.posix_acl_access</b> and <b>system.posix_acl_default</b> extended attributes, so tools like <b>getfacl</b> or <b>rsync -A</b> can read them from the mounted archive. Note that the mount does not enforce the ACLs for permission checks. On other platforms, ACLs are not supported.</p>
<p>When mounting a repository, there is one top directory per archive and the directory structure below these will be loaded on-demand from the repository when entering these directories, so expect some delay.</p>
<p>By default, these top directories are named like the archives; as the archives of a series all have the same name, <b>-{id:.8}</b> (the first 8 hex digits of the archive id) is appended whenever a name is not unique. To name them differently, set the <b>BORG_MOUNT_ARCHIVE_DIR_FORMAT</b> environment variable to a format string using the placeholders of <b>borg repo-list --format</b>, e.g. <b>{name}-{time:%Y-%m-%dT%H:%M:%S}</b> or <b>{hostname}-{name}</b>; names that are still not unique get <b>-{id:.8}</b> appended.</p>
<p><b>Note:</b></p> <p>Borg stores symbolic links as-is. Consequently, when an archive or repository is mounted, symbolic links may resolve to locations outside of the mountpoint, either because they are absolute or because relative links traverse outside of the mounted tree.</p><p>Normal UNIX pathname resolution applies: most tools follow symbolic links by default and may therefore access files or directories that are not part of the mounted archive. Consequently, operations intended to inspect archived data may instead access &quot;live&quot; data from the host filesystem.</p>
<p>On Linux, this can be prevented by remounting the mountpoint with the <b>nosymfollow</b> VFS mount option, for example:</p> <p>borg -r &lt;repo path&gt; mount &lt;mountpoint&gt; mount -o remount,nosymfollow &lt;mountpoint&gt;</p><p>Alternatively, access the mounted archive from an appropriately isolated environment (for example, a container or <b>chroot</b>).</p>
<p>Unless the <b>--foreground</b> option is given, the command will run in the background until the filesystem is <b>unmounted</b>.</p>
<p>Performance tips:</p> <ul> <li>When doing a &quot;whole repository&quot; mount: do not enter archive directories if not needed; this avoids on-demand loading.</li> <li>Only mount a specific archive, not the whole repository.</li> <li>Only mount specific paths in a specific archive, not the complete archive.</li>
</ul><p>The command <b>borgfs</b> provides a wrapper for <b>borg mount</b>. It is invoked as <b>borgfs [REPOSITORY] MOUNTPOINT [PATH...]</b>, taking the repository as its first positional argument (if it is not given, <b>-r</b> / <b>BORG_REPO</b> is used). This can also be used in fstab entries: <b>/path/to/repo /mnt/point fuse.borgfs defaults,noauto 0 0</b></p>
<p>To allow a regular user to use fstab entries, add the <b>user</b> option: <b>/path/to/repo /mnt/point fuse.borgfs defaults,noauto,user 0 0</b></p>
<p>For FUSE configuration and mount options, see the <a href="/docs/linux/man/8-mount-fuse/">mount.fuse</a>(8) manual page.</p>
<p>Borg's default behavior is to use the archived user and group names of each file and map them to the system's respective user and group IDs. Alternatively, using <b>numeric-ids</b> will instead use the archived user and group IDs without any mapping.</p>
<p>The <b>uid</b> and <b>gid</b> mount options (implemented by Borg) can be used to override the user and group IDs of all files (i.e., <b>borg mount -o</b> <b>uid=1000,gid=1000</b>).</p>
<p>The man page references <b>user_id</b> and <b>group_id</b> mount options (implemented by FUSE) which specify the user and group ID of the mount owner (also known as the user who does the mounting). It is set automatically by libfuse (or the filesystem if libfuse is not used). However, you should not specify these manually. Unlike the <b>uid</b> and <b>gid</b> mount options, which affect all files, <b>user_id</b> and <b>group_id</b> affect the user and group ID of the mounted (base) directory.</p>
<p>Additional mount options supported by Borg:</p> <ul> <li><b>versions</b>: when used with a repository mount, this gives a merged, versioned view of the files in the archives. EXPERIMENTAL; layout may change in the future.</li> <li><b>allow_damaged_files</b>: by default, damaged files (where chunks are missing or corrupted) will return EIO (I/O error) when trying to read the related parts of the file. Set this option to replace the damaged parts with all-zero bytes.</li> <li><b>ignore_permissions</b>: for security reasons the <b>default_permissions</b> mount option is internally enforced by Borg. <b>ignore_permissions</b> can be given to not enforce <b>default_permissions</b>.</li>
</ul><p>On Windows, <b>borg mount</b> needs WinFsp &lt;https://winfsp.dev/&gt; and mfusepy. MOUNTPOINT must either be an unused drive (like <b>X:</b>) or a not yet existing directory (WinFsp creates it when mounting and removes it when unmounting). <b>borg mount</b> always stays in the foreground there and <b>borg umount</b> is not supported: to unmount, stop <b>borg mount</b> using Ctrl-C or Ctrl-Break. All files belong to the user who mounts, unless the <b>uid</b> / <b>gid</b> mount options (which are implemented by WinFsp there, not by Borg) say otherwise. <b>ignore_permissions</b> has no effect. WinFsp does not support hard link counts (they are always 1).</p>
<p>The BORG_MOUNT_DATA_CACHE_ENTRIES environment variable is intended for advanced users to tweak performance. It sets the number of cached data chunks; additional memory usage can be up to ~8 MiB times this number. The default is the number of CPU cores.</p>
<p>When the daemonized process receives a signal or crashes, it does not unmount. Unmounting in these cases could cause an active rsync or similar process to delete data unintentionally.</p>
<p>When running in the foreground, ^C/SIGINT cleanly unmounts the filesystem, but other signals or crashes do not.</p>
<p>Debugging:</p>
<p><b>borg mount</b> usually daemonizes and the daemon process sends stdout/stderr to /dev/null. Thus, you need to either use <b>-f / --foreground</b> to make it stay in the foreground and not daemonize, or use <b>BORG_LOGGING_CONF</b> to reconfigure the logger to output to a file.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>MOUNTPOINT</b></dt> 
<dd>where to mount the filesystem</dd> 
<dt><b>PATH</b></dt> 
<dd>paths to extract; patterns are supported</dd>
</dl><h3>options</h3> <dl> 
<dt><b>-f<i>,</i><b> --foreground</b></b></dt> 
<dd>stay in foreground, do not daemonize</dd> 
<dt><b>-o</b></dt> 
<dd>extra mount options</dd> 
<dt><b>--numeric-ids</b></dt> 
<dd>use numeric user and group identifiers from archives</dd>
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
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-umount/">borg-umount</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-extract/">borg-extract</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
