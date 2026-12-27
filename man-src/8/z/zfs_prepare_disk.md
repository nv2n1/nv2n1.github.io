---
title: "zfs_prepare_disk(8)"
name: "zfs_prepare_disk"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs_prepare_disk/"
description: "zfs_prepare_disk – special script that gets run before bringing a disk into a pool"
---

<p><code>zfs_prepare_disk</code> – special script that gets run before bringing a disk into a pool</p> <h2>DESCRIPTION</h2>
<p><code>zfs_prepare_disk</code> is an optional script that gets called by libzfs before bringing a disk into a pool. It can be modified by the user to run whatever commands are necessary to prepare a disk for inclusion into the pool. For example, users can add lines to <code>zfs_prepare_disk</code> to do things like update the drive's firmware or check the drive's health. <code>zfs_prepare_disk</code> is optional and can be removed if not needed. libzfs will look for the script at /usr/lib/zfs-linux/zfs_prepare_disk.</p> <h3>Properties</h3>
<p><code>zfs_prepare_disk</code> will be passed the following environment variables:</p>

<dl> 
<dt><code>POOL_NAME</code></dt> 
<dd>Name of the pool</dd> 
<dt><code>VDEV_PATH</code></dt> 
<dd>Path to the disk (like /dev/sda)</dd> 
<dt><code>VDEV_PREPARE</code></dt> 
<dd>Reason why the disk is being prepared for inclusion ('create', 'add', 'replace', or 'autoreplace'). This can be useful if you only want the script to be run under certain actions.</dd> 
<dt><code>VDEV_UPATH</code></dt> 
<dd>Path to one of the underlying devices for the disk. For multipath this would return one of the /dev/sd* paths to the disk. If the device is not a device mapper device, then <code>VDEV_UPATH</code> just returns the same value as <code>VDEV_PATH</code></dd> 
<dt><code>VDEV_ENC_SYSFS_PATH</code></dt> 
<dd>Path to the disk's enclosure sysfs path, if available</dd>
</dl>
<p>Note that some of these variables may have a blank value. <code>POOL_NAME</code> is blank at pool creation time, for example.</p> <h2>ENVIRONMENT</h2>
<p><code>zfs_prepare_disk</code> runs with a limited $PATH.</p> <h2>EXIT STATUS</h2>
<p><code>zfs_prepare_disk</code> should return 0 on success, non-zero otherwise. If non-zero is returned, the disk will not be included in the pool.</p>
