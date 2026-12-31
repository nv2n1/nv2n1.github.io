---

title: "bindfs(1)"
name: "bindfs"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bindfs/"
description: "bindfs ‐ mount --bind in user-space"
---

<p>bindfs ‐ mount --bind in user-space</p>

 <h2>SYNOPSIS</h2>
<pre><code>bindfs [options] dir mountpoint</code></pre><h2>DESCRIPTION</h2>
<p>A FUSE filesystem for mirroring the contents of a directory to another directory, with changes to permissions and other features.</p>
 <h2>FILE OWNERSHIP</h2>
<dl> 
<dt><b>-u, --force-user, -o force-user=...</b></dt> 
<dd>Makes all files owned by the specified user. Also causes chown on the mounted filesystem to always fail.  </dd> 
<dt><b>-g, --force-group=<i>group</i>, -o force-group=...</b></dt> 
<dd>Makes all files owned by the specified group. Also causes chgrp on the mounted filesystem to always fail.  </dd> 
<dt><b>-p, --perms=<i>permissions</i>, -o perms=...</b></dt> 
<dd>Takes a comma- or colon-separated list of chmod-like permission specifications to be applied to the permission bits in order. See <b>PERMISSION SPECIFICATION</b> below for details. <p>This only affects how the permission bits of existing files are altered when shown in the mounted directory. You can use --create-with-perms to change the permissions that newly created files get in the source directory.</p> <p>Note that, as usual, the root user isn't bound by the permissions set here. You can get a truly read-only mount by using <b>-r</b>.</p>  </dd> 
<dt><b>-m, --mirror=<i>user1:user2:...</i>, -o mirror=...</b></dt> 
<dd>Takes a comma- or colon-separated list of users who will see themselves as the owners of all files. Users who are not listed here will still be able to access the mount if the permissions otherwise allow them to. <p>You can also give a group name prefixed with an '@' to mirror all members of a group. This will not change which group the files are shown to have.</p>  </dd> 
<dt><b>-M, --mirror-only=<i>user1:user2:...</i>, -o mirror-only=...</b></dt> 
<dd>Like <b>--mirror</b> but disallows access for all other users (except root).  </dd> 
<dt><b>--map=<i>user1/user2:@group1/@group2:...</i>, -o map=...</b></dt> 
<dd>Given a mapping <i>user1/user2</i>, all files owned by user1 are shown as owned by user2. When user2 creates files, they are chowned to user1 in the underlying directory. When files are chowned to user2, they are chowned to user1 in the underlying directory. Works similarly for groups. <p>A single user or group may appear no more than once on the left and once on the right of a slash in the list of mappings. Currently, the options <b>--force-user</b>, <b>--force-group</b>, <b>--mirror</b>, <b>--create-for-*</b>, <b>--chown-*</b> and <b>--chgrp-*</b> override the corresponding behavior of this option.</p> <p>Requires mounting as root.</p>  </dd> 
<dt><b>--map-passwd=<i>&lt;passwdfile&gt;</i>, -o map-passwd=<i>&lt;passwdfile&gt;</i></b></dt> 
 
<dt><b>--map-group=<i>&lt;groupfile&gt;</i>, -o map-group=<i>&lt;groupfile&gt;</i></b></dt> 
<dd>Like <b>--map=...</b>, but reads the UID (GID) mapping from passwd (group) file (like <i>/etc/passwd</i> and <i>/etc/group</i>). Maps UID (GID) provided in the <i>&lt;passwdfile&gt;</i> (<i>&lt;groupfile&gt;</i>) to its corresponding user (group) name. Helpful to restore system backups where UIDs and GIDs differ. <p>Example usage:</p> <p> bindfs --map-passwd=/mnt/orig/etc/passwd \ <br/> --map-group=/mnt/orig/etc/group \ <br/> /mnt/orig /mnt/mapped</p> <p>Requires mounting as root.</p>  </dd> 
<dt><b>--map-passwd-rev=<i>&lt;passwdfile&gt;</i>, -o map-passwd-rev=<i>&lt;passwdfile&gt;</i></b></dt> 
 
<dt><b>--map-group-rev=<i>&lt;groupfile&gt;</i>, -o map-group-rev=<i>&lt;groupfile&gt;</i></b></dt> 
<dd>Reversed variant of <b>--map-passwd</b> and <b>--map-group</b>. Like <b>--map=...</b>, but reads the UID (GID) mapping from passwd (group) files (like <i>/etc/passwd</i> and <i>/etc/group</i>). Maps user (group) name provided in the <i>&lt;passwdfile&gt;</i> (<i>&lt;groupfile&gt;</i>) to its corresponding UID (GID). Helpful to create compatible chroot environments where UIDs and GIDs differ. <p>Example usage:</p> <p> bindfs --map-passwd-rev=/mnt/mapped/etc/passwd \ <br/> --map-group-rev=/mnt/mapped/etc/group \ <br/> /mnt/orig /mnt/mapped</p> <p>Requires mounting as root.</p>  </dd> 
<dt><b>--uid-offset=..., -o uid-offset=...</b></dt> 
<dd>Works like --map, but adds the given number to all file owner user IDs. For instance, <b>--uid-offset=100000</b> causes a file owned by user <i>123</i> to be shown as owned by user <i>100123</i>. <p>For now, this option cannot be used together with --map. Please file an issue with the desired semantics if you have a case for using them together.</p> <p>Requires mounting as root.</p>  </dd> 
<dt><b>--gid-offset=..., -o gid-offset=...</b></dt> 
<dd>Works exactly like <b>--uid-offset</b> but for groups.   </dd>
</dl> <h2>FILE CREATION POLICY</h2>
<p>New files and directories are created so they are owned by the mounter. bindfs can let this happen (the default for normal users), or it can try to change the owner to the uid/gid of the process that wants to create the file (the default for root). It is also possible to have bindfs try to change the owner to a particular user or group.</p>

<dl> 
<dt><b>--create-as-user, -o create-as-user</b></dt> 
<dd>Tries to change the owner and group of new files and directories to the uid and gid of the caller. This can work only if the mounter is root. It is also the default behavior (mimicking mount --bind) if the mounter is root.  </dd> 
<dt><b>--create-as-mounter, -o create-as-mounter</b></dt> 
<dd>All new files and directories will be owned by the mounter. This is the default behavior for non-root mounters.  </dd> 
<dt><b>--create-for-user=<i>user</i>, -o create-for-user=...</b></dt> 
<dd>Tries to change the owner of new files and directories to the user specified here. This can work only if the mounter is root. This option overrides the --create-as-user and --create-as-mounter options.  </dd> 
<dt><b>--create-for-group=<i>group</i>, -o create-for-group=...</b></dt> 
<dd>Tries to change the owning group of new files and directories to the group specified here. This can work only if the mounter is root. This option overrides the --create-as-user and --create-as-mounter options.  </dd> 
<dt><b>--create-with-perms=<i>permissions</i>, -o create-with-perms=...</b></dt> 
<dd>Works like --perms but is applied to the permission bits of new files get in the source directory. Normally the permissions of new files depend on the creating process's preferences and umask. This option can be used to modify those permissions or override them completely. See <b>PERMISSION SPECIFICATION</b> below for details.   </dd>
</dl> <h2>CHOWN/CHGRP POLICY</h2>
<p>The behaviour on chown/chgrp calls can be changed. By default they are passed through to the source directory even if bindfs is set to show a fake owner/group. A chown/chgrp call will only succeed if the user has enough mirrored permissions to chmod the mirrored file AND the mounter has enough permissions to chmod the real file.</p>

<dl> 
<dt><b>--chown-normal, -o chown-normal</b></dt> 
<dd>Tries to chown the underlying file. This is the default.  </dd> 
<dt><b>--chown-ignore, -o chown-ignore</b></dt> 
<dd>Lets chown succeed (if the user has enough mirrored permissions) but actually does nothing. A combined chown/chgrp is effectively turned into a chgrp-only request.  </dd> 
<dt><b>--chown-deny, -o chown-deny</b></dt> 
<dd>Makes chown always fail with a 'permission denied' error. A combined chown/chgrp request will fail as well.  </dd> 
<dt><b>--chgrp-normal, -o chgrp-normal</b></dt> 
<dd>Tries to chgrp the underlying file. This is the default.  </dd> 
<dt><b>--chgrp-ignore, -o chgrp-ignore</b></dt> 
<dd>Lets chgrp succeed (if the user has enough mirrored permissions) but actually does nothing. A combined chown/chgrp is effectively turned into a chown-only request.  </dd> 
<dt><b>--chgrp-deny, -o chgrp-deny</b></dt> 
<dd>Makes chgrp always fail with a 'permission denied' error. A combined chown/chgrp request will fail as well.   </dd>
</dl> <h2>CHMOD POLICY</h2>
<p>Chmod calls are forwarded to the source directory by default. This may cause unexpected behaviour if bindfs is altering permission bits.</p>

<dl> 
<dt><b>--chmod-normal, -o chmod-normal</b></dt> 
<dd>Tries to chmod the underlying file. This will succeed if the user has the appropriate mirrored permissions to chmod the mirrored file AND the mounter has enough permissions to chmod the real file. This is the default (in order to behave like mount --bind by default).  </dd> 
<dt><b>--chmod-ignore, -o chmod-ignore</b></dt> 
<dd>Lets chmod succeed (if the user has enough mirrored permissions) but actually does nothing.  </dd> 
<dt><b>--chmod-deny, -o chmod-deny</b></dt> 
<dd>Makes chmod always fail with a 'permission denied' error.  </dd> 
<dt><b>--chmod-filter=<i>permissions</i>, -o chmod-filter=...</b></dt> 
<dd>Changes the permission bits of a chmod request before it is applied to the original file. Accepts the same permission syntax as --perms. See <b>PERMISSION SPECIFICATION</b> below for details.  </dd> 
<dt><b>--chmod-allow-x, -o chmod-allow-x</b></dt> 
<dd>Allows setting and clearing the executable attribute on files (but not directories). When used with --chmod-ignore, chmods will only affect execute bits on files and changes to other bits are discarded. With --chmod-deny, all chmods that would change any bits except execute bits on files will still fail with a 'permission denied'. This option does nothing with --chmod-normal.   </dd>
</dl> <h2>XATTR POLICY</h2>
<p>Extended attributes are mirrored by default, though not all underlying file systems support xattrs.</p>

<dl> 
<dt><b>--xattr-none, -o xattr-none</b></dt> 
<dd>Disable extended attributes altogether. All operations will return 'Operation not supported'.  </dd> 
<dt><b>--xattr-ro, -o xattr-ro</b></dt> 
<dd>Let extended attributes be read-only.  </dd> 
<dt><b>--xattr-rw, -o xattr-rw</b></dt> 
<dd>Let extended attributes be read-write (the default). The read/write permissions are checked against the (possibly modified) file permissions inside the mount.   </dd>
</dl> <h2>OTHER FILE OPERATIONS</h2>
<dl> 
<dt><b>--delete-deny, -o delete-deny</b></dt> 
<dd>Makes all file delete operations fail with a 'permission denied'. By default, files can still be modified if they have write permission, and renamed if the directory has write permission.  </dd> 
<dt><b>--rename-deny, -o rename-deny</b></dt> 
<dd>Makes all file rename/move operations <b>within the mountpoint</b> fail with a 'permission denied'. Programs that move files out of a mountpoint do so by copying and deleting the original.  </dd>
</dl> <h2>RATE LIMITS</h2>
<p>Reads and writes through the mount point can be throttled. Throttling works by sleeping the required amount of time on each read or write request. Throttling imposes one global limit on all readers/writers as opposed to a per-process or per-user limit.</p>
<p>Currently, the implementation is not entirely fair. See <b>BUGS</b> below.</p>

<dl> 
<dt><b>--read-rate=<i>N</i>, -o read-rate=<i>N</i></b></dt> 
<dd>Allow at most <i>N</i> bytes per second to be read. <i>N</i> may have one of the following (1024-based) suffixes: <b>k</b>, <b>M</b>, <b>G</b>, <b>T</b>.  </dd> 
<dt><b>--write-rate=<i>N</i>, -o write-rate=<i>N</i></b></dt> 
<dd>Same as above, but for writes.  </dd>
</dl> <h2>LINK HANDLING</h2>
<dl> 
<dt><b>--hide-hard-links, -o hide-hard-links</b></dt> 
<dd>Shows the hard link count of all files as 1.  </dd> 
<dt><b>--resolve-symlinks, -o resolve-symlinks</b></dt> 
<dd>Transparently resolves symbolic links. Disables creation of new symbolic links. <p>With the following exceptions, operations will operate directly on the target file instead of the symlink. Renaming/moving a resolved symlink (inside the same mount point) will move the symlink instead of the underlying file. Deleting a resolved symlink will delete the underlying symlink but not the destination file. This can be configured with <b>--resolved-symlink-deletion</b>.</p> <p>Note that when some programs, such as <b>vim</b>, save files, they actually move the old file out of the way, create a new file in its place, and finally delete the old file. Doing these operations on a resolved symlink will replace it with a regular file.</p> <p>Broken symlinks still show up as (unresolved) symlinks in this mode.</p> <p>Symlinks are not resolved recursively.</p> <p>Symlinks pointing outside the source directory are supported with the following exception: accessing the mountpoint recursively through a resolved symlink is not supported and will return an error. This is because a FUSE filesystem cannot reliably call itself recursively without deadlocking, especially in single-threaded mode.</p>  </dd> 
<dt><b>--resolved-symlink-deletion=<i>policy</i>, -o resolved-symlink-deletion=<i>policy</i></b></dt> 
<dd>If <b>--resolve-symlinks</b> is enabled, decides what happens when a resolved symlink is deleted. The options are: <b>deny</b> (resolved symlinks cannot be deleted), <b>symlink-only</b> (the underlying symlink is deleted, its target is not), <b>symlink-first</b> (the symlink is deleted, and if that succeeds, the target is deleted but no error is reported if that fails) or <b>target-first</b> (the target is deleted first, and the symlink is deleted only if deleting the target succeeded). The default is <b>symlink-only</b>. <p>Note that deleting files inside symlinked directories is always possible with all settings, including <b>deny</b>, unless something else protects those files.</p>   </dd>
</dl> <h2>MISCELLANEOUS OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Displays a help message and exits.  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Displays version information and exits. <p><b>--fuse-version</b> Displays the version of the FUSE library interface that was seen at compile-time, as well as the version that bindfs currently runs with.</p>  </dd> 
<dt><b>--no-allow-other, -o no-allow-other</b></dt> 
<dd>Does not add <b>-o allow_other</b> to FUSE options. This causes the mount to be accessible only by the current user. <p>(The deprecated shorthand <b>-n</b> is also still accepted.)</p>  </dd> 
<dt><b>--realistic-permissions, -o realistic-permissions</b></dt> 
<dd>Hides read/write/execute permissions for a mirrored file when the mounter doesn't have read/write/execute access to the underlying file. Useless when mounting as root, since root will always have full access. <p>(Prior to version 1.10 this option was the default behavior. I felt it violated the principle of least surprise badly enough to warrant a small break in backwards-compatibility.)</p>  </dd> 
<dt><b>--ctime-from-mtime, -o ctime-from-mtime</b></dt> 
<dd>Recall that a unix file has three standard timestamps: <b>atime</b> (last access i.e. read time), <b>mtime</b> (last content modification time) <b>ctime</b> (last content or metadata (inode) change time) <p>With this option, the ctime of each file and directory is read from its mtime. In other words, only content modifications (as opposed to metadata changes) will be reflected in a mirrored file's ctime. The underlying file's ctime will still be updated normally.</p>  </dd> 
<dt><b>--enable-lock-forwarding, -o enable-lock-forwarding</b></dt> 
<dd>Forwards <b>flock</b> and <b>fcntl</b> locking requests to the source directory. This way, locking a file in the bindfs mount will also lock the file in the source directory. <p>This option <b>must</b> be used with <b>--multithreaded</b> because otherwise bindfs will deadlock as soon as there is lock contention. However, see <b>BUGS</b> below for caveats about <b>--multithreaded</b> with the current implementation.</p>  </dd> 
<dt><b>--disable-lock-forwarding, -o disable-lock-forwarding</b></dt> 
<dd>Currently does nothing, but a future release may default to enabling lock forwarding. If you depend on this behaviour, it's recommended to set this flag explicitly.  </dd> 
<dt><b>--enable-ioctl, -o enable-ioctl</b></dt> 
<dd>Enables forwarding of ioctl, which is needed for some advanced features such as append-only files (<b>chattr +a</b>). Note that the ioctl action will be performed as the mounter, not the calling user. No efforts are made to check whether the calling user would ordinarily have the permissions to make the ioctl. This may be a security concern, especially when mounting as root.  </dd> 
<dt><b>--block-devices-as-files, -o block-devices-as-files</b></dt> 
<dd>Shows block devices as regular files.  </dd> 
<dt><b>--multithreaded, -o multithreaded</b></dt> 
<dd>Run bindfs in multithreaded mode. While bindfs is designed to be otherwise thread-safe, there is currently a race condition that may pose a security risk for some use cases. See <b>BUGS</b> below.  </dd> 
<dt><b>--direct-io, -o direct-io</b></dt> 
<dd> <p>Forwards each read/write operation 1:1 to the underlying FS, disabling batching and caching by the kernel. Some applications may require this, however it may be incompatible with other applications, as currently it has issues with <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) calls, at least.</p>  </dd> 
<dt><b>--no-direct-io, -o no-direct-io</b></dt> 
<dd> <p>This option is provided in case the default changes in the future.</p>  </dd> 
<dt><b>--forward-odirect=<i>alignment</i>, -o forward-odirect=<i>alignment</i></b></dt> 
<dd>Enable experimental <b>O_DIRECT</b> forwarding, with all read/write requests rounded to the given alignment (in bytes). By default, the <b>O_DIRECT</b> flag is not forwarded to the underlying FS. See <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for details about <b>O_DIRECT</b>. <p>Only works on Linux. Ignored on other platforms.</p>   </dd>
</dl> <h2>FUSE OPTIONS</h2>
<dl> 
<dt>See <b>fuse</b>(8) for the full list of FUSE options. Some of the more common ones are mentioned below.</dt> 
 
<dt><b>-r, -o ro</b></dt> 
<dd>Make the mount strictly read-only. This even prevents root from writing to it. If this is all you need, then (since Linux 2.6.26) you can get a more efficient mount with <b>mount --bind</b> and then <b>mount -o remount,ro</b>.  </dd> 
<dt><b>-d, -o debug</b></dt> 
<dd>Enable debug output (implies -f).  </dd> 
<dt><b>-o fsname=<i>name</i></b></dt> 
<dd>Sets the source directory name in /proc/mounts (returned by <b>mount</b>). This is automatically set as long as the source path has no special characters.  </dd> 
<dt><b>-f</b></dt> 
<dd>Foreground operation.   </dd>
</dl> <h2>PERMISSION SPECIFICATION</h2>
<p>The <b>-p</b> option takes a comma- or colon-separated list of either octal numeric permission bits or symbolic representations of permission bit operations. The symbolic representation is based on that of the <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1) command. setuid, setgid and sticky bits are ignored.</p>
<p>This program extends the chmod symbolic representation with the following operands:</p>
<p>`<b>D</b>' (right hand side) <br/> Works like <b>X</b> but applies only to directories (not to executables).</p>
<p>`<b>d</b>' and `<b>f</b>' (left hand side) <br/> Makes this directive only apply to directories (d) or files (f). <br/> e.g. <b>gd-w</b> would remove the group write bit from all directories.</p>
<p>`<b>u</b>', `<b>g</b>', `<b>o</b>' (right hand side) <br/> Uses the user (u), group (g) or others (o) permission bits of <br/> the original file. <br/> e.g. <b>g=u</b> would copy the user's permission bits to the group. <br/> <b>ug+o</b> would add the others' permissions to the owner and group.</p>

<p><i>Examples</i></p>
<dl> 
<dt><b>o-rwx</b></dt> 
<dd>Removes all permission bits from others.  </dd> 
<dt><b>g=rD</b></dt> 
<dd>Allows group to read all files and enter all directories, but nothing else.  </dd> 
<dt><b>0644,a+X</b></dt> 
<dd>Sets permission bits to 0644 and adds the execute bit for everyone to all directories and executables.  </dd> 
<dt><b>og-x:og+rD:u=rwX:g+rw</b></dt> 
<dd>Removes execute bit for others and group, adds read and directory execute for others and group, sets user permissions to read, write and execute directory/executable, adds read and write for group.   </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>bindfs -u www -g nogroup -p 0000,u=rD ~/mywebsite ~/public_html/mysite</b></dt> 
<dd> <p>Publishes a website in public_html so that only the 'www' user can read the site.</p>  </dd> 
<dt><b>bindfs -M foo,bar,1007,@mygroup -p 0600,u+X dir mnt</b></dt> 
<dd> <p>Gives access to 'foo', 'bar', the user with the UID 1007 as well as everyone in the group 'mygroup'. Sets the permission bits to 0600, thus giving the specified users read/write access, and adds the user execute bit for directories and executables.</p>  </dd> 
<dt><b>bindfs -ono-allow-other,perms=a-w somedir somedir</b></dt> 
<dd> <p>Makes a directory read-only and accessible only by the current user.</p>  </dd> 
<dt><b>/home/bob/shared /var/www/shared/bob fuse.bindfs perms=0000:u+rD 0 0</b></dt> 
<dd> <p>An example <i>/etc/fstab</i> entry. Note that the colon must be used to separate arguments to perms, because the comma is an option separator in <i>/etc/fstab</i>.</p>  </dd> 
<dt><b>bindfs#/home/bob/shared /var/www/shared/bob fuse perms=0000:u+rD 0 0</b></dt> 
<dd> <p>Older systems may require this deprecated fstab syntax.</p>   </dd>
</dl> <h2>NOTES</h2>
<p>Setuid and setgid bits have no effect inside the mount. This is a necessary security feature of FUSE.</p>
<p>Access to device files is denied by default by FUSE as a security precaution. Use <b>-o dev</b> to enable access (requires mounting as root). This may not be supported on all operating systems.</p>
<p>MacFuse caches file contents by default. This means that changes in source files are not always immediately visible under the mount point. <b>-o nolocalcaches</b> can be used to disable the cache.</p>
<p>When using <b>--mirror[-only] @somegroup</b>, bindfs won't see changes to the group's member list. Sending bindfs a <b>SIGUSR1</b> signal will make it reread the user database.</p>
<p>The following extra options may be useful under osxfuse: <b>-o local,allow_other,extended_security,noappledouble</b> See <b>https://github.com/osxfuse/osxfuse/wiki/Mount-options</b> for details.</p>
 <h2>BUGS</h2>
<p>If bindfs is run in multithreaded mode (with the <b>--multithreaded</b> option) then it's possible for another process to briefly see a file with an incorrect owner, group or permissions. This may constitute a security risk if you rely on bindfs to reduce permissions on new files. For this reason, as of version 1.11 bindfs runs in single-threaded mode by default.</p>
<p>Rate limiting favors the process with the larger block size. If two processes compete for read/write access, the one whose read()/write() calls specify the larger block size gets to read/write faster. The total rate limit is maintained though, and clients with equal block sizes and a similar rate of requests are treated fairly as long as the kernel orders their requests fairly.</p>
<p>Some features relying on xattrs might not work properly on OS X (<b>https://github.com/mpartel/bindfs/issues/21</b>). For instance, Finder tags seem to work but comments might not.</p>
<p>Please report bugs and/or send pull requests to <b>https://github.com/mpartel/bindfs/issues</b>.</p>

 <h2>DEPRECATIONS</h2>
<p>The option names <b>--user</b> and <b>--group</b> were deprecated and replaced with <b>--force-user</b> and <b>--force-group</b> in version 1.12. The former names clashed with standard option names. They are still available but their use is discouraged and prints a warning. The synonym <b>--owner</b> is also deprecated for consistency.</p>

 <h2>AUTHOR</h2>
<p>Martin Pärtel &lt;martin dot partel at gmail dot com&gt;</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b><a href="/docs/linux/man/1-fusermount/">fusermount</a></b>(1), <b>fuse</b>(8), <b>http://bindfs.org/</b></p>
