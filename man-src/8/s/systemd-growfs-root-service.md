---
title: "systemd-growfs-root.service(8)"
name: "systemd-growfs-root-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-growfs-root-service/"
description: "systemd-makefs@.service, systemd-mkswap@.service, systemd-growfs@.service, systemd-growfs-root.service, systemd-makefs, systemd-growfs – Creating and growing file systems on demand"
---

<p>systemd-makefs@.service, systemd-mkswap@.service, systemd-growfs@.service, systemd-growfs-root.service, systemd-makefs, systemd-growfs – Creating and growing file systems on demand</p> <h2>SYNOPSIS</h2>
<p>systemd-makefs@device.service</p><p>systemd-mkswap@device.service</p><p>systemd-growfs@mountpoint.service</p><p>systemd-growfs-root.service</p><p>/usr/lib/systemd/systemd-makefs</p><p>/usr/lib/systemd/systemd-growfs</p><h2>DESCRIPTION</h2>
<p>systemd-makefs@.service, systemd-mkswap@.service, systemd-growfs@.service, and systemd-growfs-root.service are used to implement the <b>x-systemd.makefs</b> and <b>x-systemd.growfs</b> options in <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), see <b>systemd.mount</b>(5). They are instantiated for each device for which the file system or swap structure needs to be initialized, and for each mount point where the file system needs to be grown.</p>
<p>These services are started at boot, either right before or right after the mount point or swap device are used.</p>
<p>systemd-makefs knows very little about specific file systems and swap devices, and after checking that the block device does not already contain a file system or other content, it will execute binaries specific to each filesystem type (/sbin/mkfs.<i>type</i> or /sbin/mkswap). For certain file system types (currently ext2/ext3/<b><a href="/docs/linux/man/5-ext4/">ext4</a></b>(5), <b><a href="/docs/linux/man/5-btrfs/">btrfs</a></b>(5), <b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5), f2fs, vfat) and for swap devices, it will configure reasonable defaults and set the file system label and UUID based on the device name.</p>
<p>systemd-growfs knows very little about specific file systems and swap devices, and will instruct the kernel to grow the mounted filesystem to full size of the underlying block device. Nevertheless, it needs to know the <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) number specific to each file system, so only certain types are supported. Currently: <b><a href="/docs/linux/man/5-ext4/">ext4</a></b>(5), <b><a href="/docs/linux/man/5-btrfs/">btrfs</a></b>(5), <b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5), and dm-crypt partitions (see <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8)).</p>
<p>If the creation of a file system or swap device fails, the mount point or swap is failed too. If the growing of a file system fails, a warning is emitted.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd.mount</b>(5), <b><a href="/docs/linux/man/8-systemd-fstab-generator/">systemd-fstab-generator</a></b>(8), <b>systemd-repart</b>(8), <b>mkfs.btrfs</b>(8), <b>mkfs.cramfs</b>(8), <b>mkfs.ext4</b>(8), <b>mkfs.fat</b>(8), <b>mkfs.hfsplus</b>(8), <b>mkfs.minix</b>(8), <b>mkfs.ntfs</b>(8), <b>mkfs.xfs</b>(8)</p>
