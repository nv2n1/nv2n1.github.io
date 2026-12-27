---
title: "systemd-mountfsd.service(8)"
name: "systemd-mountfsd-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-mountfsd-service/"
description: "systemd-mountfsd.service, systemd-mountfsd – Disk Image File System Mount Service"
---

<p>systemd-mountfsd.service, systemd-mountfsd – Disk Image File System Mount Service</p> <h2>SYNOPSIS</h2>
<p>systemd-mountfsd.service</p><p>/usr/lib/systemd/systemd-mountfsd</p><h2>DESCRIPTION</h2>
<p><b>systemd-mountfsd</b> is a system service that dissects disk images, and returns mount file descriptors for the file systems contained therein to clients, via a Varlink IPC API.</p>
<p>The disk images provided must contain a raw file system image or must follow the <b>UAPI.2 Discoverable Partitions Specification</b>[1]. Before mounting any file systems authenticity of the disk image is established in one or a combination of the following ways:</p>

<p>1.If the disk image is located in a regular file in one of the directories /var/lib/machines/, /var/lib/portables/, /var/lib/extensions/, /var/lib/confexts/ or their counterparts in the /etc/, /run/, /usr/lib/ it is assumed to be trusted.</p>

<p>2.If the disk image contains a Verity enabled disk image, along with a signature partition with a key in the kernel keyring or in /etc/verity.d/*.crt (and related directories) the disk image is considered trusted. Note that the GPT partition table of the disk image is parsed by the kernel to discover its contents and <b>systemd-mountfsd</b> assumes that the GPT parser is robust against malformed input and applies no security policies or checks around it.</p>
<p>This service provides one <b>Varlink</b>[2] service: <b>io.systemd.MountFileSystem</b> which accepts a file descriptor to a regular file or block device, and returns a number of file descriptors referring to an <b>fsmount()</b> file descriptor the client may then attach to a path of their choice.</p>
<p>The returned mounts are automatically allowlisted in the per-user-namespace allowlist maintained by <b>systemd-nsresourced.service</b>(8).</p>
<p>The file systems are automatically <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8)'ed before mounting.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-nsresourced.service</b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>UAPI.2 Discoverable Partitions Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/discoverable_partitions_specification/</p>
<dl> 
<dt> 2.</dt> 
<dd>Varlink</dd>
</dl>
<p>https://varlink.org/</p>
