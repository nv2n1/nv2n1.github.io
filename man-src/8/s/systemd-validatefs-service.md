---
title: "systemd-validatefs@.service(8)"
name: "systemd-validatefs-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-validatefs-service/"
description: "systemd-validatefs@.service – Validate File System Mount Constraint Data"
---

<p>systemd-validatefs@.service – Validate File System Mount Constraint Data</p> <h2>SYNOPSIS</h2>
<p>systemd-validatefs@.service</p><p>/usr/lib/systemd/systemd-validatefs [DEVICE]</p><h2>DESCRIPTION</h2>
<p>systemd-validatefs@.service is a system service template that can be instantiated for newly established mount points. It reads file system mount constraint data from the file system, and ensures the mount runtime setup matches it. If it doesn't the service fails, which effects an immediate reboot.</p>
<p>This functionality is supposed to ensure that trusted file systems cannot be used in a different context then what they were intended for. More specifically: in an <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8) based environment the file systems to mount are largely auto-discovered based on (unprotected) GPT partition table data. The mount constraint information can be used to validate the GPT partition data, based on the (protected) file system contents.</p>
<p>Specifically, the mount constraints are encoded in the following extended attributes on the root inode of the file systems:</p>

<p>1.<i>user.validatefs.mount_point</i>: this extended attribute shall contain one or more absolute, normalized paths, separated by NUL bytes. If set and the specified file system is mounted to a location not matching any of the listed paths the validation check will fail.</p>

<p>2.<i>user.validatefs.gpt_label</i>: this extended attribute may contain one or more free-form strings, separated by NUL bytes. If set, all backing partitions of the file system are checked against this list, and if any backing partition's label is not listed, the validation will fail. Note that there may be multiple backing partition in case of Verity setups, which combines a data and a hash partition.</p>

<p>3.<i>user.validatefs.gpt_type_uuid</i>: this extended attribute may contain one or more GPT partition type UUIDs, formatted as string, separated by NUL bytes. As above, all backing partitions of the file system are checked against this list, and if none is matching the validation will fail.</p>
<p>The systemd-validatefs@.service unit is automatically pulled into the initial transaction by <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8) for all file systems it discovers and generates mounts for. <b><a href="/docs/linux/man/8-systemd-fstab-generator/">systemd-fstab-generator</a></b>(8) will do this for all mounts with the <b>x-systemd.validatefs</b> mount option in /etc/fstab.</p>
<p>The <b>systemd-repart</b>(8) tool generates these extended attributes automatically for the file systems it puts together, which may be controlled with the <i>AddValidateFS=</i> configuration option.</p> <h2>OPTIONS</h2>
<p>The /usr/lib/systemd/systemd-validatefs executable may also be invoked from the command line, where it expects a path to a mount and the following options:</p>
<p><b>--root=</b></p>
<p>Takes an absolute path or the special string &quot;auto&quot;. The specified path is removed as prefix from the specified mount point argument before the validation. If set to &quot;auto&quot; defaults to unspecified on the host and /sysroot/ when run in initrd context, in order to validate the mount constraint data relative to the future file system root.</p><p>Added in version 258.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8), <b><a href="/docs/linux/man/8-systemd-fstab-generator/">systemd-fstab-generator</a></b>(8), <b>systemd-repart</b>(8)</p>
