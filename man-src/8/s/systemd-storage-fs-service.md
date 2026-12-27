---
title: "systemd-storage-fs@.service(8)"
name: "systemd-storage-fs-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-storage-fs-service/"
description: "systemd-storage-fs@.service, systemd-storage-fs.socket, systemd-storage-fs – Storage provider exposing regular files and directories as storage volumes"
---

<p>systemd-storage-fs@.service, systemd-storage-fs.socket, systemd-storage-fs – Storage provider exposing regular files and directories as storage volumes</p> <h2>SYNOPSIS</h2>
<p>systemd-storage-fs@.service</p><p>systemd-storage-fs.socket</p><h2>DESCRIPTION</h2>
<p>systemd-storage-fs@.service is a service that implements the <b>io.systemd.StorageProvider</b> <b>Varlink</b>[1] interface, exposing regular files and directories in /var/lib/storage/*.volume (if used in system mode) or $XDG_STATE_HOME/storage (when used in user mode) as storage volumes. Acquired volumes are returned to the caller as file descriptors. Unlike <b>systemd-storage-block@.service</b>(8), this implementation also supports creating new volumes on demand from a small set of built-in templates.</p>
<p>The service is socket-activated via systemd-storage-fs.socket. In system mode it listens on the AF_UNIX socket /run/systemd/io.systemd.StorageProvider/fs, in user mode on $XDG_RUNTIME_DIR/systemd/io.systemd.StorageProvider/fs. See <b><a href="/docs/linux/man/1-storagectl/">storagectl</a></b>(1) for an enumeration tool.</p>
<p>See also <b>systemd-storage-block@.service</b>(8) for a complementary implementation that exposes local block devices as storage volumes.</p> <h2>VOLUMES</h2>
<p>Volumes are stored below the storage directory:</p>

<p>•/var/lib/storage/ when run in system mode.</p>

<p>•$XDG_STATE_HOME/storage/ (typically ~/.local/state/storage/) when run in user mode.</p>
<p>Each volume on disk is stored as a directory entry with a .volume suffix in the storage directory. Entries which are regular files are exposed as volumes of type <b>reg</b>; entries which are directories are exposed as volumes of type <b>dir</b>. Moreover, block device nodes may be symlinked (or bind mounted) into the directory, which are then exposed as volumes of type <b>blk</b>.</p>
<p>For directory volumes, the root of the file system passed to clients is placed in a subdirectory root/ of the <i>NAME</i>.volume directory. The former (and all inodes below it) must be owned by the foreign UID range, the latter by the host's root.</p>
<p>When acquiring a volume, symlinks are followed.</p>
<p>An administrator is permitted to freely manipulate the volume hierarchy directly as long as the rules described above are followed. In particular, it's permitted to copy, mount or symlink arbitrary external resources (regardless if directory, regular file or block) into the volume directory, so that they are exposed as additional volumes.</p> <h2>TEMPLATES</h2>
<p>The provider supports creating new volumes automatically when they are acquired. The caller may select a <i>template</i> that determines configuration details of the volume to create. The following built-in templates are available:</p>
<p><b>sparse-file</b></p>
<p>Creates a volume backed by a sparsely populated regular file. This is the default template when creating a regular file volume. (Volume type is &quot;reg&quot;.)</p><p>Added in version 261.</p> <p><b>allocated-file</b></p>
<p>Creates a volume backed by a fully allocated regular file. (Volume type is &quot;reg&quot;.)</p><p>Added in version 261.</p> <p><b>directory</b></p>
<p>Creates a volume backed by a regular directory. (Volume type is &quot;dir&quot;.)</p><p>Added in version 261.</p> <p><b>subvolume</b></p>
<p>Creates a btrfs subvolume as backing inode (falling back to a regular directory if the storage directory is not on btrfs). This is the default template when creating a directory volume. (Volume type is &quot;dir&quot;.)</p><p>Added in version 261.</p> <h2>OPTIONS</h2>
<p>The following command-line options are understood:</p>
<p><b>--system</b></p>
<p>Operate in system mode. Volumes are stored below /var/lib/storage/. This is the default when invoked from systemd-storage-fs@.service in the system manager.</p><p>Added in version 261.</p> <p><b>--user</b></p>
<p>Operate in user mode. Volumes are stored below $XDG_STATE_HOME/storage/. This is the default when invoked from systemd-storage-fs@.service in the user manager.</p><p>Added in version 261.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>FILES</h2>
<p>/var/lib/storage/, $XDG_STATE_HOME/storage/</p>
<p>The storage directory used to back the system mode and user mode service instances respectively. Each volume is stored as an entry with a .volume suffix below this directory.</p><p>Added in version 261.</p> <p>/run/systemd/io.systemd.StorageProvider/fs, $XDG_RUNTIME_DIR/systemd/io.systemd.StorageProvider/fs</p>
<p>AF_UNIX sockets the service listens on, in system and user mode respectively. These are the canonical locations for the &quot;fs&quot; storage provider, and are enumerated by <b>storagectl providers</b>.</p><p>Added in version 261.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-storagectl/">storagectl</a></b>(1), <b>systemd-storage-block@.service</b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Varlink</dd>
</dl>
<p>https://varlink.org/</p>
