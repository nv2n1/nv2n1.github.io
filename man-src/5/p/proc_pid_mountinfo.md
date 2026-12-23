---
title: "proc_pid_mountinfo(5)"
name: "proc_pid_mountinfo"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_mountinfo/"
description: "/proc/pid/mountinfo – mount information"
---

<p>/proc/pid/mountinfo – mount information</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/mountinfo</i> (since Linux 2.6.26)</dt> 
<dd>This file contains information about mounts in the process's mount namespace (see <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7)). It supplies various information (e.g., propagation state, root of mount for bind mounts, identifier for each mount and its parent) that is missing from the (older) <i>/proc/</i>pid<i>/mounts</i> file, and fixes various other problems with that file (e.g., nonextensibility, failure to distinguish per-mount versus per-superblock options).</dd>
<dd>The file contains lines of the form:</dd> 
 
<dd> <pre>36 35 98:0 /mnt1 /mnt2 rw,noatime master:1 - ext3 /dev/root rw,errors=continue
(1)(2)(3)   (4)   (5)      (6)      (7)   (8) (9)   (10)         (11)
    </pre> </dd> 
 
<dd>The numbers in parentheses are labels for the descriptions below:</dd></dl> <dl> 
<dt>(1)</dt> 
<dd>mount ID: a unique ID for the mount (may be reused after <b><a href="/docs/linux/man/2-umount/">umount</a></b>(2)).</dd> 
<dt>(2)</dt> 
<dd>parent ID: the ID of the parent mount (or of self for the root of this mount namespace's mount tree).</dd>
<dd>If a new mount is stacked on top of a previous existing mount (so that it hides the existing mount) at pathname P, then the parent of the new mount is the previous mount at that location. Thus, when looking at all the mounts stacked at a particular location, the top-most mount is the one that is not the parent of any other mount at the same location. (Note, however, that this top-most mount will be accessible only if the longest path subprefix of P that is a mount point is not itself hidden by a stacked mount.)</dd> 
 
<dd>If the parent mount lies outside the process's root directory (see <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2)), the ID shown here won't have a corresponding record in <i>mountinfo</i> whose mount ID (field 1) matches this parent mount ID (because mounts that lie outside the process's root directory are not shown in <i>mountinfo</i>). As a special case of this point, the process's root mount may have a parent mount (for the initramfs filesystem) that lies outside the process's root directory, and an entry for that mount will not appear in <i>mountinfo</i>.</dd></dl>
<dl> 
<dt>(3)</dt> 
<dd>major:minor: the value of <i>st_dev</i> for files on this filesystem (see <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2)).</dd> 
<dt>(4)</dt> 
<dd>root: the pathname of the directory in the filesystem which forms the root of this mount.</dd> 
<dt>(5)</dt> 
<dd>mount point: the pathname of the mount point relative to the process's root directory.</dd> 
<dt>(6)</dt> 
<dd>mount options: per-mount options (see <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2)).</dd> 
<dt>(7)</dt> 
<dd>optional fields: zero or more fields of the form &quot;tag[:value]&quot;; see below.</dd> 
<dt>(8)</dt> 
<dd>separator: the end of the optional fields is marked by a single hyphen.</dd> 
<dt>(9)</dt> 
<dd>filesystem type: the filesystem type in the form &quot;type[.subtype]&quot;.</dd> 
<dt>(10)</dt> 
<dd>mount source: filesystem-specific information or &quot;none&quot;.</dd> 
<dt>(11)</dt> 
<dd>super options: per-superblock options (see <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2)).</dd>
<dd>Currently, the possible optional fields are <i>shared</i>, <i>master</i>, <i>propagate_from</i>, and <i>unbindable</i>. See <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7) for a description of these fields. Parsers should ignore all unrecognized optional fields.</dd> 
 
<dd>For more information on mount propagation see <i>Documentation/filesystems/sharedsubtree.rst</i> in the Linux kernel source tree.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
