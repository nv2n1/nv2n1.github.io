---
title: "systemd-storage-block@.service(8)"
name: "systemd-storage-block-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-storage-block-service/"
description: "systemd-storage-block@.service, systemd-storage-block.socket, systemd-storage-block – Storage provider exposing local block devices as storage volumes"
---

<p>systemd-storage-block@.service, systemd-storage-block.socket, systemd-storage-block – Storage provider exposing local block devices as storage volumes</p> <h2>SYNOPSIS</h2>
<p>systemd-storage-block@.service</p><p>systemd-storage-block.socket</p><h2>DESCRIPTION</h2>
<p>systemd-storage-block@.service is a system service that implements the <b>io.systemd.StorageProvider</b> <b>Varlink</b>[1] interface, exposing the system's block devices (such as disks, partitions, and device-mapper nodes) as storage volumes that may be acquired by other programs as file descriptors.</p>
<p>The service is socket-activated via systemd-storage-block.socket, which listens on the AF_UNIX socket /run/systemd/io.systemd.StorageProvider/block. The socket directory /run/systemd/io.systemd.StorageProvider/ is the well-known location where storage providers register, see <b><a href="/docs/linux/man/1-storagectl/">storagectl</a></b>(1) for an enumeration tool.</p>
<p>See also <b>systemd-storage-fs@.service</b>(8) for a complementary implementation that exposes regular files and directories from a backing file system.</p> <h2>VOLUMES</h2>
<p>The volumes exposed via the provider are identified by an absolute path (which must begin with /dev/), i.e. as a kernel block device node such as /dev/sda or /dev/disk/by-id/.... Volume names that are not normalized or that do not begin with /dev/ are not accepted.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>FILES</h2>
<p>/run/systemd/io.systemd.StorageProvider/block</p>
<p>AF_UNIX socket the service listens on. This is the canonical location for the &quot;block&quot; storage provider, and is enumerated by <b>storagectl providers</b>.</p><p>Added in version 261.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-storagectl/">storagectl</a></b>(1), <b>systemd-storage-fs@.service</b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Varlink</dd>
</dl>
<p>https://varlink.org/</p>
