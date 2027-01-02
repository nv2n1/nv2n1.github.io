---
title: "fuse-overlayfs(1)"
name: "fuse-overlayfs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fuse-overlayfs/"
description: "fuse-overlayfs – overlayfs FUSE implementation"
---

<p>fuse-overlayfs – overlayfs FUSE implementation</p>

 <h2>SYNOPSIS</h2>
<p>mounting fuse-overlayfs [-f] [--debug] [-o OPTS] MOUNT_TARGET</p><p>unmounting fusermount -u mountpoint</p><h2>DESCRIPTION</h2>
<p>fuse-overlayfs provides an overlayfs FUSE implementation so that it can be used since Linux 4.18 by unprivileged users in an user namespace.</p>

 <h2>OPTIONS</h2>
<p><b>--debug</b> Enable debugging mode, can be very noisy.</p>

<p><b>-o lowerdir=low1[:low2...]</b> A list of directories separated by <b>:</b>. Their content is merged.</p>

<p><b>-o upperdir=upperdir</b> A directory merged on top of all the lowerdirs where all the changes done to the file system will be written.</p>

<p><b>-o workdir=workdir</b> A directory used internally by fuse-overlays, must be on the same file system as the upper dir.</p>

<p><b>-o uidmapping=UID:MAPPED-UID:LEN[,UID2:MAPPED-UID2:LEN2]</b> <b>-o gidmapping=GID:MAPPED-GID:LEN[,GID2:MAPPED-GID2:LEN2]</b> Specifies the dynamic UID/GID mapping used by fuse-overlayfs when reading/writing files to the system.</p>

<p>The fuse-overlayfs dynamic mapping is an alternative and cheaper way to chown'ing the files on the host to accommodate the user namespace settings.</p>

<p>It is useful to share the same storage among different user namespaces and counter effect the mapping done by the user namespace itself, and without requiring to chown the files.</p>

<p>For example, given on the host two files like:</p>

<p>$ stat -c %u:%g lower/a lower/b 0:0 1:1</p>

<p>When we run in a user namespace with the following configuration: $ cat /proc/self/uid_map <br/> 0 1000 1 <br/> 1 110000 65536</p>

<p>We would see:</p>

<p>$ stat -c %u:%g merged/a merged/b 65534:65534 65534:65534</p>

<p>65534 is the overflow id used when the UID/GID is not known inside the user namespace. This happens because both users 0:0 and 1:1 are not mapped.</p>

<p>In the above example, if we mount the fuse-overlayfs file system using: <b>-ouidmapping=0:1000:1:1:110000:65536,gidmapping=0:1000:1:1:110000:65536</b>, which is the namespace configuration specified on a single line, we'd see from the same user namespace:</p>

<p>$ stat -c %u:%g merged/a merged/b 0:0 1:1</p>

<p>Those are the same IDs visible from outside the user namespace.</p>

<p><b>-o squash_to_root</b> Every file and directory is owned by the root user (0:0).</p>

<p><b>-o squash_to_uid=uid</b> <b>-o squash_to_gid=gid</b> Every file and directory is owned by the specified uid or gid.</p>

<p>It has higher precedence over <b>squash_to_root</b>.</p>

<p><b>-o static_nlink</b> Set st_nlink to the static value 1 for all directories.</p>

<p>This can be useful for higher latency file systems such as NFS, where counting the number of hard links for a directory with many files can be a slow operation. With this option enabled, the number of hard links reported when running stat for any directory is 1.</p>

<p><b>-o noacl</b> Disable ACL support in the FUSE file system.</p>

 <h2>SEE ALSO</h2>
<p><b>fuse</b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)</p>

 <h2>AVAILABILITY</h2>
<p>The fuse-overlayfs command is available from <b>https://github.com/containers/fuse-overlayfs</b> under GNU GENERAL PUBLIC LICENSE Version 3 or later.</p>
