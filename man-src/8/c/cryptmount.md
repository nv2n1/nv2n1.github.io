---
title: "cryptmount(8)"
name: "cryptmount"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptmount/"
description: "cryptmount – mount/unmount/configure an encrypted filesystem"
---

<p>cryptmount – mount/unmount/configure an encrypted filesystem</p>
 <h2>SYNOPSIS</h2>
<p>cryptmount TARGET [TARGET ...]</p><p>cryptmount --unmount TARGET [TARGET ...]</p><p>cryptmount --change-password TARGET</p><p>cryptmount --generate-key SIZE TARGET</p><p>cryptmount --swapon TARGET</p><p>cryptmount --swapoff TARGET</p><h2>DESCRIPTION</h2>
<p><b>cryptmount</b> allows an encrypted filesystem to be mounted or unmounted, without requiring superuser privileges, and assists the superuser in creating new encrypted filesystems. After initial configuration of the filesystem by the system administrator, the user needs only to provide the decryption password for that filing system in order for <b>cryptmount</b> to automatically configure device-mapper and loopback targets before mounting the filesystem.</p>
<p><b>cryptmount</b> was written in response to differences between the newer device-mapper infrastructure of the linux-2.6 kernel series, and the older cryptoloop infrastructure which allowed ordinary users access to encrypted filesystems directly through <b>mount</b> (8).</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a --all</b></dt> 
<dd>act on all available targets, e.g. for mounting all targets.</dd> 
<dt><b>-m --mount</b></dt> 
<dd>mount the specified target, configuring any required device-mapper or loopback devices. The user will be asked to supply a password to unlock the decryption key for the filesystem.</dd> 
<dt><b>-u --unmount</b></dt> 
<dd>unmount the specified target, and deconfigure any underlying device-mapper or loopback devices. No password is required, although the operation will fail if the filesystem is in use, or if a non-root user tries to unmount a filesystem mounted by a different user.</dd> 
<dt><b>-S --status</b></dt> 
<dd>provide information on whether the specified target is currently mounted or not</dd> 
<dt><b>-l --list</b></dt> 
<dd>lists all available targets, including basic information about the filesystem and mount point of each.</dd> 
<dt><b>-c --change-password</b></dt> 
<dd>change the password protecting the decryption key for a given filesystem.</dd> 
<dt><b>-g --generate-key <i>size</i></b></dt> 
<dd>setup a decryption key for a new filesystem. <i>size<i></i></i> <i>gives the length of the key in bytes.</i></dd> 
<dt><b>-e --reuse-key <i>existing-target</i></b></dt> 
<dd>setup a decryption key for a new filesystem, using an existing key from another filesystem, for example to translate between different file-formats for storing a single key. This option is only available to the superuser.</dd> 
<dt><b>-f --config-fd <i>num</i></b></dt> 
<dd>read configuration information about targets from file-descriptor <i>num<i></i></i> <i>instead of the default configuration file.</i> <i>This option is only available to the superuser.</i></dd> 
<dt><b>-w --passwd-fd <i>num</i></b></dt> 
<dd>read passwords from file-descriptor <i>num<i></i></i> <i>instead of from the terminal,</i> <i>e.g. for using cryptmount within scripts or GUI wrappers.</i> <i>Each password is read once only,</i> <i>in contrast to terminal-based operation</i> <i>where new passwords would be requested twice for verification.</i></dd> 
<dt><b>-p --prepare</b></dt> 
<dd>prepare all the device-mapper and loopback devices needed to access a target, but do not mount. This is intended to allow the superuser to install a filesystem on an encrypted device.</dd> 
<dt><b>-r --release</b></dt> 
<dd>releases all device-mapper and loopback devices associated with a particular target. This option is only available to the superuser.</dd> 
<dt><b>-s --swapon</b></dt> 
<dd>enable the specified target for paging and swapping. This option is only available to the superuser.</dd> 
<dt><b>-x --swapoff</b></dt> 
<dd>disable the specified target for paging and swapping. This option is only available to the superuser.</dd> 
<dt><b>-k --key-managers</b></dt> 
<dd>list all the available formats for protecting the filesystem access keys.</dd> 
<dt><b>-B --system-boot</b></dt> 
<dd>setup all targets which have declared a &quot;bootaction&quot; parameter. This will typically be used to automatically mount encrypted filesystems, or setup encrypted swap partitions, on system startup. This option is only available to the superuser.</dd> 
<dt><b>-Q --system-shutdown</b></dt> 
<dd>close-down all targets which have declared a &quot;bootaction&quot; parameter. This is essentially the opposite of the &quot;--system-boot&quot; option.</dd> 
<dt><b>-n --safetynet</b></dt> 
<dd>attempts to close-down any mounted targets that should normally have been shutdown with --unmount or --swapoff. This option is only available to the superuser, and intended <b>exclusively</b> for use during shutdown/reboot of the operating system.</dd> 
<dt><b>-v --version</b></dt> 
<dd>show the version-number of the installed program.   </dd>
</dl> <h2>RETURN CODES</h2>
<p><b>cryptmount</b> returns zero on success. A non-zero value indicates a failure of some form, as follows:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>unrecognized command-line option;</dd> 
<dt><b>2</b></dt> 
<dd>unrecognized filesystem target name;</dd> 
<dt><b>3</b></dt> 
<dd>failed to execute helper program;</dd> 
<dt><b>100</b></dt> 
<dd>insufficient privilege;</dd> 
<dt><b>101</b></dt> 
<dd>security failure in installation.   </dd>
</dl> <h2>EXAMPLE USAGE</h2>
<p>In order to create a new encrypted filesystem managed by cryptmount, you can use the supplied 'cryptmount-setup' program, which can be used by the superuser to interactively configure a basic setup.</p>
<p>Alternatively, a manual setup allows more control of configuration settings. Before doing so, one should ensure that kernel support for /dev/loop and /dev/mapper is available, e.g. via</p>

<pre>    modprobe -a loop dm-crypt</pre>
<p>Now suppose that we wish to setup a new encrypted filesystem, that will have a target-name of &quot;opaque&quot;. If we have a free disk partition available, say /dev/sdb63, then we can use this directly to store the encrypted filesystem. Alternatively, if we want to store the encrypted filesystem within an ordinary file, we need to create space using a recipe such as:</p>

<pre>    dd if=/dev/zero of=/home/opaque.fs bs=1M count=512</pre>
<p>and then replace all occurrences of '/dev/sdb63' in the following with '/home/opaque.fs'. (/dev/urandom can be used in place of /dev/zero, debatably for extra security, but is rather slower.)</p>
<p>First, we need to add an entry in /etc/cryptmount/cmtab, which describes the encryption that will be used to protect the filesystem itself and the access key, as follows:</p>

<pre>    opaque {
        dev=/dev/sdb63 dir=/home/crypt
        fstype=ext2 mountoptions=defaults cipher=twofish
        keyfile=/etc/cryptmount/opaque.key
        keyformat=builtin
    }</pre>
<p>Here, we will be using the &quot;twofish&quot; algorithm to encrypt the filesystem itself, with the built-in key-manager being used to protect the decryption key (to be stored in /etc/cryptmount/opaque.key).</p>
<p>In order to generate a secret decryption key (in /etc/cryptmount/opaque.key) that will be used to encrypt the filesystem itself, we can execute, as root:</p>

<pre>    cryptmount --generate-key 32 opaque</pre>
<p>This will generate a 32-byte (256-bit) key, which is known to be supported by the Twofish cipher algorithm, and store it in encrypted form after asking the system administrator for a password.</p>
<p>If we now execute, as root:</p>

<pre>    cryptmount --prepare opaque</pre>
<p>we will then be asked for the password that we used when setting up /etc/cryptmount/opaque.key, which will enable <b>cryptmount</b> to setup a device-mapper target (/dev/disk/by-id/dm-name-opaque). (If you receive an error message of the form <b>device-mapper ioctl cmd 9 failed: Invalid argument ,</b> this may mean that you have chosen a key-size that isn't supported by your chosen cipher algorithm. You can get some information about suitable key-sizes by checking the output from &quot;more /proc/crypto&quot;, and looking at the &quot;min keysize&quot; and &quot;max keysize&quot; fields.)</p>

<p>We can now use standard tools to create the actual filesystem on /dev/disk/by-id/dm-name-opaque:</p>

<pre>    mke2fs /dev/disk/by-id/dm-name-opaque</pre>
<p>(It may be advisable, after the filesystem is first mounted, to check that the permissions of the top-level directory created by mke2fs are appropriate for your needs.)</p>
<p>After executing</p>

<pre>    cryptmount --release opaque
    mkdir /home/crypt</pre>
<p>the encrypted filesystem is ready for use. Ordinary users can mount it by typing</p>

<pre>    cryptmount -m opaque</pre>
<p>or</p>

<pre>    cryptmount opaque</pre>
<p>and unmount it using</p>

<pre>    cryptmount -u opaque</pre>
<p><b>cryptmount</b> keeps a record of which user mounted each filesystem in order to provide a locking mechanism to ensure that only the same user (or root) can unmount it.</p>

 <h2>PASSWORD CHANGING</h2>
<p>After a filesystem has been in use for a while, one may want to change the access password. For an example target called &quot;opaque&quot;, this can be performed by executing:</p>

<pre>    cryptmount --change-password opaque</pre>
<p>After successfully supplying the old password, one can then choose a new password which will be used to re-encrypt the access key for the filesystem. (The filesystem itself is not altered or re-encrypted.)</p>

 <h2>LUKS ENCRYPTED FILESYSTEMS</h2>
<p><b>cryptmount</b> can be used to provide easy access to encrypted filesystems compatible with the Linux Unified Key Setup (LUKS) capabilities of the <b>cryptsetup</b> application.</p>
<p>In order to access an existing LUKS partition, an entry needs to be created within /etc/cryptmount/cmtab. For example, if the hard-disk partition /dev/sdb62 is used to contain a LUKS encrypted ext3 filesystem, an entry of the form:</p>

<pre>    LUKS {
        keyformat=luks
        dev=/dev/sdb62          keyfile=/dev/sdb62
        dir=/home/luks-dir      fstype=ext3
    }</pre>
<p>would allow this to be mounted via <b>cryptmount</b> beneath /home/luks-dir by executing</p>

<pre>    cryptmount LUKS</pre>
<p><b>cryptmount</b> will also allow any user that knows one of the access-passwords to change their password via</p>

<pre>    cryptmount --change-password LUKS</pre>
<p><b>cryptmount</b> also provides basic support for creating new LUKS encrypted filesystems, which can be placed within ordinary files as well as disk partitions, via the '--generate-key' recipe shown above. However, to exploit the full range of functionality within LUKS, such as for adding multiple passwords, one needs to use <b>cryptsetup</b></p>
<p>It is strongly recommended that you do not attempt to use LUKS support in combination with cryptmount's features for storing <i>multiple</i> encrypted filesystems within a single disk partition or an ordinary file. This is because of assumptions within the cryptsetup-luks design that the LUKS key-material is always stored at the beginning of the disk partition.</p>

 <h2>FILES</h2>
<p><i>/etc/cryptmount/cmtab</i> - main configuration file</p>
<p><i>/run/cryptmount.status</i> - record of mounted filesystems</p>

 <h2>SEE ALSO</h2>
<p><b>cmtab</b>(5), <b>cryptmount-setup</b>(8), <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>

 <h2>BUGS</h2>
<p>The author would be grateful for any constructive suggestions and bug-reports, via https://github.com/rwpenney/cryptmount/issues</p>

 <h2>COPYRIGHT NOTICE</h2>
<p><b>cryptmount</b> is (C)Copyright 2005-2026, RW Penney <br/> and is supplied with NO WARRANTY. Licencing terms are as described in the file &quot;COPYING&quot; within the cryptmount source distribution.</p>
