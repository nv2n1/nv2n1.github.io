---
title: "mount.crypt_LUKS(8)"
name: "mount-crypt_luks"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mount-crypt_luks/"
description: "mount.crypt – mount a dm-crypt encrypted volume"
---

<p>mount.crypt - mount a dm-crypt encrypted volume</p> <h2>Syntax</h2>
<p><b>mount.crypt</b> [<b>-nrv</b>] [<b>-o</b> <i>options</i>] <i>device</i> <i>directory</i></p> <h2>Options</h2>
<dl> 
<dt><b>-o</b> <i>options</i></dt> 
<dd>Set further mount options. mount.crypt will take out its own options it recognizes and passes any remaining options on to the underlying mount program. See below for possible options.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not update /etc/mtab. Note that this makes it impossible to unmount the volume by naming the container - you will have to pass the mountpoint to umount.crypt.</dd> 
<dt><b>-r</b></dt> 
<dd>Set up the loop device (if necessary) and crypto device in read-only mode. (The mount itself will necessarily also be read-only.) Note that doing a remount using `mount /mnt -o remount,rw` will <b>not</b> make the mount readwrite. The crypto and loop devices will have to be disassociated first.</dd> 
<dt><b>-v</b></dt> 
<dd>Turn on debugging and be a bit more verbose.</dd>
</dl> <h2>Mount options</h2>
<dl> 
<dt><b>header</b></dt> 
<dd>A detached (separated) metadata file where the LUKS header is stored. It correlates with the `cryptsetup --header` option. If omitted, the detached LUKS header feature is not used.</dd> 
<dt><b>allow_discard</b></dt> 
<dd>Enables discard passthrough support. This option does not cause the filesystem to be mounted with discard enabled, but does allow fstrim to be manually run.</dd> 
<dt><b>no_read_workqueue</b></dt> 
<dd>Bypass internal workqueue and process read requests synchronously.</dd> 
<dt><b>no_write_workqueue</b></dt> 
<dd>Bypass internal workqueue and process write requests synchronously.</dd> 
<dt><b>cipher</b></dt> 
<dd>The cryptsetup cipher used for the encrypted volume. This option is mandatory for PLAIN (non-LUKS) volumes. <a href="/docs/linux/man/8-pmt-ehd/">pmt-ehd</a>(8) defaults to creating volumes with &quot;aes-cbc-essiv:sha256&quot; as a cipher.</dd> 
<dt><b>crypto_name</b></dt> 
<dd>Select the name for the crypto device (optional). This option is currently only usable with dm-crypt systems.</dd> 
<dt><b>fsck</b></dt> 
<dd>Run fsck on the container before mounting it.</dd> 
<dt><b>fsk_cipher</b></dt> 
<dd>The OpenSSL cipher used for the filesystem key. The special keyword &quot;none&quot; can be used to bypass decryption and pass the file contents directly to libcryptsetup.</dd> 
<dt><b>fsk_hash</b></dt> 
<dd>The OpenSSL hash used for producing key and IV.</dd> 
<dt><b>fstype</b></dt> 
<dd>The exact type of filesystem in the encrypted container. The default is to let the kernel autodetect.</dd> 
<dt><b>hash</b></dt> 
<dd>The cryptsetup hash used for the encrypted volume. This defaults to no hashing, because pam_mount assumes EHD volumes with strong and simple fskey generation.</dd> 
<dt><b>keyfile</b></dt> 
<dd>The path to the key file. This option is mandatory for &quot;normal&quot; crypto volumes and should not be used for LUKS volumes.</dd> 
<dt><b>remount</b></dt> 
<dd>Causes the filesystem to be remounted with new options. Note that mount.crypt cannot switch the underlying loop device (if applies) or the crypto device between read-only and read-write once it is created; only the actual filesystem mount can be changed, with limits. If the loop device is read-only, the crypto device will be read-only, and changing the mount to read-write is impossible. Similarly, going from rw to ro will only mark the mount read-only, but not the crypto or loop device, thus making it impossible to set the filesystem the crypto container is located on to read-only.</dd> 
<dt><b>ro</b></dt> 
<dd>Same as the <b>-r</b> option.</dd> 
<dt><b>verbose</b></dt> 
<dd>Same as the <b>-v</b> option.</dd>
</dl> <h2>Obsolete mount options</h2>
<p>This section is provided for reference.</p>
<dl> 
<dt><b>loop</b></dt> 
<dd>This option used to set up a loop device, because <a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a>(8) expects a block device. The option is ignored because mount.crypt can figure this out on its own.</dd>
</dl>
