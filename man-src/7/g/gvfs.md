---
title: "gvfs(7)"
name: "gvfs"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gvfs/"
description: "gvfs – GIO virtual file system"
---

<p>gvfs – GIO virtual file system</p> <h2>DESCRIPTION</h2>
<p>GIO provides a VFS API to GLib applications. It includes a 'local' implementation using POSIX. gvfs provides implementations that go beyond that and allow to access files and storage using many protocols, such as ftp, http, sftp, dav, nfs, etc. It also provides support for trash folders, for cd burning and for monitoring interesting devices and volumes on the computer.</p>
<p>Applications use gvfs indirectly, by means of GIO loading the gvfs module that implements the GIO extension points. The gvfs support for volume monitoring is included in a separate loadable module.</p>
<p>The actual gvfs implementation is distributed over a number of processes. None of these are expected to be started from the commandline, except for debugging purposes.</p>
<p>Main processes:</p>

<p>•gvfsd - the main gvfs daemon</p>

<p>•gvfsd-fuse - mounts gvfs as a fuse filesystem</p>

<p>•gvfsd-metadata - writes gvfs metadata</p>
<p>Volume monitors:</p>

<p>•gvfs-afc-volume-monitor - a volume monitor for Apple iPhone/iPod Touch devices</p>

<p>•gvfs-goa-volume-monitor - a volume monitor for GNOME Online Accounts</p>

<p>•gvfs-gphoto2-volume-monitor - a volume monitor for PTP devices</p>

<p>•gvfs-mtp-volume-monitor - a volume monitor for MTP devices</p>

<p>•gvfs-udisks2-volume-monitor - a udisks2-based volume monitor</p>
<p>Mount backends:</p>

<p>•gvfsd-admin - mounts local filesystem with admin privileges</p>

<p>•gvfsd-afc - mounts iPhone/iPod touch volumes</p>

<p>•gvfsd-afp - mounts Apple Filing Protocol volumes</p>

<p>•gvfsd-afp-browse - browses Apple Filing Protocol volumes</p>

<p>•gvfsd-archive - mounts archive files in various formats</p>

<p>•gvfsd-burn - provides a location for burning CDs</p>

<p>•gvfsd-cdda - mounts audio CDs</p>

<p>•gvfsd-computer - provides computer://</p>

<p>•gvfsd-dav - mounts DAV filesystems</p>

<p>•gvfsd-dnssd - browses dnssd</p>

<p>•gvfsd-ftp - mounts over FTP</p>

<p>•gvfsd-google - mounts Google Drive shares</p>

<p>•gvfsd-gphoto2 - mounts over PTP</p>

<p>•gvfsd-http - mounts over HTTP</p>

<p>•gvfsd-localtest - a test backend</p>

<p>•gvfsd-mtp - mounts over MTP</p>

<p>•gvfsd-network - provides network://</p>

<p>•gvfsd-nfs - mounts over NFS</p>

<p>•gvfsd-recent - provides recent://</p>

<p>•gvfsd-sftp - mounts over sftp</p>

<p>•gvfsd-smb - mounts Windows Shares Filesystem volumes</p>

<p>•gvfsd-smb-browse - browses Windows Shares Filesystem volumes</p>

<p>•gvfsd-trash - provides trash://</p>
 <h2>ENVIRONMENT</h2>
<p><b>GIO_USE_VFS</b></p>
<p>If set, specifies the GIO vfs implementation to use. Possible values include 'local' and 'gvfs'.</p>
<p><b>GIO_USE_VOLUME_MONITOR</b></p>
<p>If set, specifies the GIO volume monitor implementation to use. Possible values include 'unix', 'GProxyVolumeMonitorUDisks2', as well as other native volume monitors that are described in the key files in <b>$XDG_DATA_DIRS</b>/gvfs/remote-volume-monitors.</p> <h2>FILES</h2>
<p><b>$XDG_DATA_DIRS</b>/gvfs/mounts</p>
<p>This directory contains key files describing mount daemons.</p>
<p><b>$XDG_DATA_DIRS</b>/gvfs/remote-volume-monitors</p>
<p>This directory contains key files describing remote volume monitors.</p> <h2>SEE ALSO</h2>
<p><b>GIO documentation</b>[1], <b><a href="/docs/linux/man/1-gvfsd/">gvfsd</a></b>(1), <b><a href="/docs/linux/man/1-gvfsd-fuse/">gvfsd-fuse</a></b>(1), <b><a href="/docs/linux/man/1-gvfsd-metadata/">gvfsd-metadata</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>GIO documentation</dd>
</dl>
<p>http://developer.gnome.org/gio</p>
