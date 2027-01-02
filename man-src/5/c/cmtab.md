---
title: "cmtab(5)"
name: "cmtab"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cmtab/"
description: "cmtab – static information about filesystems managed by cryptmount"
---

<p>cmtab – static information about filesystems managed by cryptmount</p>

 <h2>DESCRIPTION</h2>
<p>Information about the encrypted filesystems managed by <b>cryptmount</b> is contained in the file /etc/cryptmount/cmtab. Each filesystem is labelled by a target name which can be used as an argument to <b>cryptmount</b> and which appears in /etc/cryptmount/cmtab in front of a list of parameters describing where that filesystem is stored, and how it is encrypted.</p>
<p>The format of the cmtab is flexible, with the description of each target being delimited by braces, parameters being specified by KEY=VALUE pairs, and white-space being freely usable. Comments are prefixed by a '#' character, and can start at any point in a line, lasting to the end of the line. The backslash character '\' can be used to ignore any special significance of the following character, for example to include a space in a filename.</p>
<p>/etc/cryptmount/cmtab contains entries of the following form:</p>

<pre>    TARGET_NAME {
        dev=DEVICE                      # REQUIRED
        flags=FLAG,FLAG,...
        startsector=STARTSECTOR
        numsectors=NUMSECTORS
        loop=LOOPDEV
        dir=MOUNT_POINT                 # REQUIRED
        fstype=TYPE                     # REQUIRED
        mountoptions=MOPT,MOPT,...
        fsckoptions=FOPT;FOPT;...
        supath=SUPATH
        bootaction=BOOTACTION
        cipher=CIPHER
        ivoffset=IVOFFSET
        keyformat=KEYMANAGER
        keyfile=KEYFILE                 # REQUIRED
        keyhash=KEYHASH
        keycipher=KEYCIPHER
        keymaxlen=KEYMAXLEN
        passwdretries=NUMATTEMPTS
    }</pre>
<p>Some fields, such as 'dev' and 'fstype' are mandatory, although many fields have sensible default values. Depending on the choice of KEYMANAGER, fields such as 'keyhash', 'keycipher', 'keymaxlen' may need to be set explicitly.</p>
<p>Any field which contains non-numerical values (e.g. not 'startsector', 'ivoffset' etc.) can contain references to environmental variables of the form $(HOME). The following variables are recognized, all based on the characteristics of the user currently running <b>cryptmount :</b></p>

<pre>    $(HOME)         # the home directory, as obtained from /etc/passwd
    $(UID)          # the numerical identifier of the user
    $(USERNAME)     # the printable name of the user
    $(GID)          # the numerical identifier of the user's current group
    $(GROUPNAME)    # the printable name of the user's current group</pre>

 <h2>TARGET DEFINITIONS</h2>
<p>The components in each target definition have the following meaning:</p>

<dl> 
<dt><b>TARGET_NAME { ... }</b></dt> 
<dd>specifies the name that cryptmount uses to refer to a particular filesystem, with configuration options for that filesystem contained within the matching braces. The special name &quot;_DEFAULTS_&quot; may be used to set default values in subsequent targets for various parameters such as 'flags', 'fstype', 'mountoptions', 'cipher', 'keyformat', 'keyhash', 'keycipher', 'keymaxlen', 'passwdretries'. Note that if the &quot;_DEFAULTS_&quot; target appears more than once, each will undo the effects of previous default values - i.e. this pseudo-target does not operate incrementally.</dd> 
<dt><b>dev=DEVICE	(required)</b></dt> 
<dd>sets the name of the raw device (e.g. /dev/sdb63) or ordinary file (e.g. /home/secretiveuser/private.fs) that contains the encrypted filesystem. Note that it may be useful to use a symbolic name based on an entry beneath /dev/disk/by-id, /dev/disk/by-path, to reduce the risk of device nodes being renamed when new disks are added to the system, etc.</dd> 
<dt><b>flags=FLAG,FLAG,...</b></dt> 
<dd>sets configuration switches, such as <br/> * &quot;user&quot; (any user can mount), <br/> * &quot;nouser&quot; (only root can mount), <br/> * &quot;fsck&quot; (automatically check filesystem before mounting), <br/> * &quot;nofsck&quot; (don't check filesystem before mounting), <br/> * &quot;mkswap&quot; (format swap partition before use), <br/> * &quot;nomkswap&quot; (don't format swap partition) <br/> * &quot;trim&quot; (enable TRIM/discard support on solid-state disks), <br/> * &quot;notrim&quot; (disable SSD TRIM/discard support) <br/> This parameter is optional and defaults to &quot;user,fsck,nomkswap,notrim&quot;.</dd> 
<dt><b>startsector=STARTSECTOR</b></dt> 
<dd>gives the number of sectors (512-byte blocks) into <b>DEVICE</b> at which the filesystem is to start. This parameter is optional, and defaults to zero.</dd> 
<dt><b>numsectors=NUMSECTORS</b></dt> 
<dd>gives the total length of the filesystem in sectors (512-byte blocks). This parameter is optional, and defaults to -1 which is shorthand for the total available length of <b>DEVICE</b>.</dd> 
<dt><b>loop=LOOPDEV</b></dt> 
<dd>can be used to specify a particular loopback device (e.g. /dev/loop0) to be used when DEVICE is an ordinary file. This parameter is optional and defaults to &quot;auto&quot;.</dd> 
<dt><b>dir=MOUNT_POINT	(required)</b></dt> 
<dd>specifies the directory onto which the encrypted filesystem will be mounted.</dd> 
<dt><b>fstype=TYPE	(required)</b></dt> 
<dd>sets the filesystem type (as used by <b>mount</b> (8)). This must be set to &quot;swap&quot; if the device is to be used as an encrypted swap partition.</dd> 
<dt><b>mountoptions=MOPT,MOPT,...</b></dt> 
<dd>sets filesystem mounting options, as used by <b>mount</b> (8). MOPT can typically be &quot;default&quot;, &quot;noatime&quot;, &quot;noexec&quot;, &quot;nosuid&quot;, &quot;ro&quot;, &quot;sync&quot; etc.</dd> 
<dt><b>fsckoptions=FOPT;FOPT;...</b></dt> 
<dd>sets filesystem-checking options understood by <b>fsck</b> (8). FOPT can typically be &quot;-C&quot;, &quot;-V&quot; etc. Note that the list of fsck options uses semicolons as a separator to allow passing options that themselves contain commas.</dd> 
<dt><b>supath=SUPATH</b></dt> 
<dd>sets the PATH environment variable when running subprocesses as the super-user. This may be necessary when commands such as <b>fsck</b> and <b>mount</b> need to run subcommands (e.g. fsck.ext4). By default, this PATH is set to /sbin:/bin:/usr/sbin:/usr/bin.</dd> 
<dt><b>bootaction=BOOTACTION</b></dt> 
<dd>indicates what action, if any, should be taken for this target on system bootup. BOOTACTION can be one of &quot;none&quot;, &quot;mount&quot;, &quot;swap&quot; or &quot;prepare&quot;, with the default being &quot;none&quot;.</dd> 
<dt><b>cipher=CIPHER</b></dt> 
<dd>sets the encryption algorithm used on the <b>DEVICE</b>. The available algorithms are determined by the system kernel. This parameter is optional and defaults to &quot;aes-cbc-plain&quot;.</dd> 
<dt><b>keyformat=KEYMANAGER</b></dt> 
<dd>specifies the key management scheme used to interact with the <b>KEYFILE</b>, as discussed in the <b>CHOICE OF KEYMANAGER</b> section below. The set of available key management schemes is determined when <b>cryptmount</b> is built, but may include &quot;libgcrypt&quot;, &quot;luks&quot;, and &quot;openssl-compat&quot;, in addition to &quot;builtin&quot; and &quot;raw&quot;. This parameter is optional: if absent, &quot;builtin&quot; will be used on first generating the key, with an automatic choice being made when reading a pre-existing key.</dd> 
<dt><b>keyfile=KEYFILE	(required)</b></dt> 
<dd>gives the name of an ordinary file that contains the key used by the <b>CIPHER</b> algorithm to decrypt the filesystem. This key is itself encrypted in a way specified by the <b>KEYHASH</b> and <b>KEYCIPHER</b></dd> 
<dt><b>ivoffset=IVOFFSET</b></dt> 
<dd>sets the offset added to the sector-number used in constructing the cipher algorithm's initialization vector. This parameter is optional, and defaults to 0.</dd> 
<dt><b>keyhash=KEYHASH</b></dt> 
<dd>is the hashing algorithm used to turn the user's password into the decryption key used by the <b>KEYCIPHER</b> algorithm. The available hashing algorithms are determined by the chosen key-encryption engine specified by <b>KEYMANAGER</b>. This parameter is optional and the default depends on the value of <b>KEYMANAGER</b>.</dd> 
<dt><b>keycipher=KEYCIPHER</b></dt> 
<dd>is the encryption algorithm used to secure the decryption key of the filesystem itself. The available key-encryption algorithms are determined by the chosen key-encryption engine specified by <b>KEYMANAGER</b>. This parameter is optional and the default depends on the value of <b>KEYMANAGER</b>.</dd> 
<dt><b>keymaxlen=KEYMAXLEN</b></dt> 
<dd>is the maximum number of bytes of the decryption key that will be read from <b>KEYFILE</b>. This parameter is optional, and defaults to 0, indicating that the full length of <b>KEYFILE</b> should be read.</dd> 
<dt><b>passwdretries=NUMATTEMPTS</b></dt> 
<dd>is the number of password-entry attempts that can be made before cryptmount will exit with an error-code when trying to mount or configure the target.   </dd>
</dl> <h2>CHOICE OF KEYMANAGER</h2>
<p><b>cryptmount</b> supports a variety of different ways of protecting the access key associated with each encrypted filesystem. For most users, the default “builtin” keymanager will provide a good level of security and flexibility. Alternative keymanagers offer a wider choice of different password-hashing schemes and compatibility with other encryption tools. The strengths and weaknesses of the different keymanagers are discussed below.</p>

<p><b>builtin</b></p>
<p>This keymanager is supported by cryptmount-2.0 or later, and uses a separate key-file. A password-based key derivation function (PBKDF) using the SHA1 hashing algorithm, together with blowfish-cbc encryption is used to protect the filesystem key. That key-derivation function was changed in cryptmount-4.0 to improve the security of new keyfiles, while preserving compatibility with existing keyfiles. If you need to write keyfiles in the previous format, you can specify “keyformat=builtin:0”. The KEYHASH and KEYCIPHER parameters are ignored.</p>

<p><b>libgcrypt</b></p>
<p>This keymanager is supported by cryptmount-1.1 or later, and uses a separate key-file. A password-based key derivation function (PBKDF) is used to protect the filesystem key, with any hashing or cipher algorithm supported by the installed version of the libgcrypt library being available.</p>

<p><b>luks</b></p>
<p>This keymanager is supported by cryptmount-3.1 or later, and provided compatibility with the Linux Unified Key Setup (LUKS) disk-format. By default, LUKS uses a header within the encrypted filesystem itself, instead of a separate keyfile. In that case, it is advisable to choose the same value for both the 'dev' and 'keyfile' parameters, or leave 'keyfile' unspecified. Alternatively, LUKS can be configured to use a &quot;detached header&quot;, in which case the 'keyfile' parameter should be the detached header file. As with all cryptmount filesystems, the 'dev' parameter may point to either a raw disk partition or an ordinary file. However, because of the filesystem structure assumed by LUKS, it is strongly recommended that you do not use either the 'startsector' or 'numsector' parameters.</p>

<p><b>openssl/openssl-compat</b></p>
<p>This keymanager has been supported since the earliest release of cryptmount, and uses a separate keyfile which is compatible with the format used by the 'openssl' command-line encryption tool. Since cryptmount-3.0 this file-format has been provided via the libgcrypt library, and is preferably specified by “keyformat=openssl-compat”. A password-based key derivation function (PBKDF) is used to protect the filesystem key, with a choice of hashing or cipher algorithms being available. Most algorithms supported by the 'openssl' command-line tool should be available, provided the underlying algorithms are available within libgcrypt.</p>

<p><b>password</b></p>
<p>This keymanager is supported by cryptmount-4.0 or later, and does not require any separate keyfile, but instead derives the filesystem key directly from the user's password. This means that it is not possible to change the access password without re-encrypting the entire filesystem. The 'keyhash' and 'keycipher' parameters are ignored.</p>

<p><b>raw</b></p>
<p>This keymanager is supported by cryptmount-1.1 or later, and uses a separate keyfile where the access key is stored directly and <i>without any encryption</i>. This keymanager is most useful for managing encrypted swap partitions, where the keyfile can be chosen as /dev/random, and hence where the access key will be different every time it is read. If the keyfile is an ordinary file, it offers minimal security, and should preferably be stored separately from the disk containing the encrypted filesystem, e.g. on a USB flash disk.</p>

 <h2>SECURITY</h2>
<p>Because <b>cryptmount</b> needs to operate with setuid privileges, it is very important that its configuration file is kept secure. Ideally /etc/cryptmount/cmtab should be managed only by the system administrator, and all key-files should be readable only by their owner.</p>
<p><b>cryptmount</b> makes basic checks on the security of /etc/cryptmount/cmtab each time it runs, and will refuse to operate unless the following conditions are met: <br/> * cmtab must be owned by root <br/> * cmtab must be a regular file <br/> * cmtab must not be globally writable <br/> * the directory containing cmtab must be owned by root <br/> * the directory containing cmtab must not be globally writable <br/> In addition, for each target within /etc/cryptmount/cmtab, all paths must be absolute (i.e. starting with '/').</p>
<p>When using unencrypted keyfiles (i.e. when <b>KEYMANAGER</b> is &quot;raw&quot;), it is recommended that the <b>KEYFILE</b> is stored with access permissions no less restrictive than 0600, or on a removable device such as a USB flash-disk. (With recent versions of <b>cryptmount</b> the &quot;builtin&quot; key-format should be portable between different installations and vastly more secure than &quot;raw&quot; keyfiles.)</p>
<p>It is very important that you do not lose or damage the <b>KEYFILE</b> as this file is essential to providing access to your encrypted filesystem. You are strongly advised to consider keeping a backup of your <b>KEYFILE</b> in some form.</p>

 <h2>ENCRYPTED SWAP PARTITIONS &amp; AUTO-FORMATTING</h2>
<p>When the 'mkswap' option is selected for a particular target within /etc/cryptmount/cmtab, <b>cryptmount</b> will attempt to automatically format an encrypted swap partition whenever you run &quot;cryptmount --swapon &lt;target&gt;&quot;. This is often useful when there is no need to preserve swap data between reboots, such as when not using the kernel's hibernation features.</p>
<p>Because reformatting will destroy any existing data on the chosen swap partition, <b>cryptmount</b> will do some basic checking on the first megabyte of the partition, based on the degree of randomness (entropy) in the current contents. If the partition looks like it contains pure noise, or has been zeroed, then the partition will be formatted automatically. If <b>cryptmount</b> determines that the partition may contain non-random data, then it will ask you to run 'mkswap' manually.</p>
<p>As there is no fool-proof way of determining whether a partition (especially after encryption) contains valuable data, you should be very careful about the raw device chosen for any target on which you select the 'mkswap' option.</p>

 <h2>EXAMPLE FILE</h2>
<p>The following example of /etc/cryptmount/cmtab consists of five targets, using a variety of encryption algorithms and storing their filesystems in different ways, including a target representing an encrypted swap partition:</p>

<pre>    # /etc/cryptmount/cmtab
    # example file - please modify before use
    _DEFAULTS_ {
        passwdretries=3     # allow 3 password attempts by default
    }
    luks {                          # partition created by cryptsetup-luks
        dev=/dev/sdb63
        dir=/mnt/luks-partition-$(USERNAME)
        keyformat=luks
        fstype=ext3
    }
    basic {
        dev=/home/secretiveuser/crypt.fs
        dir=/home/secretiveuser/crypt           # where to mount
        loop=auto                               # find free loop-device
        fstype=ext3     mountoptions=default
        cipher=aes-cbc-plain                    # filesystem encryption
        keyfile=/home/secretiveuser/crypt.key
        # use default sha1/blowfish key-encryption:
        keyformat=builtin
    }
    partition {
        dev=/dev/sdb62                      # use whole disk partition
        dir=/mnt/crypt62
        fstype=ext3     mountoptions=nosuid,noexec
        cipher=serpent-cbc-plain
        # information about file used to store decryption key:
        keyfile=/etc/cryptmount/crypt_sdb62.key
        keyformat=openssl                   # use OpenSSL key-encryption
        keyhash=md5 keycipher=bf-cbc        # encryption of key file
    }
    subset {
        dev=/dev/sdb63
        startsector=512 numsectors=16384    # use subset of partition
        dir=/mnt/encrypted\ subset\ of\ sdb
        fstype=reiserfs     mountoptions=defaults
        cipher=twofish-cbc-plain            # filesystem encryption
        # information about file used to store decryption key:
        keyfile=/etc/cryptmount/crypt_sdb63.key
        keyformat=libgcrypt
        keyhash=md5 keycipher=blowfish-cbc # encryption of key file
    }
    encswap {                               # encrypted swap partition
        bootaction=swap
        dev=/dev/disk/by-id/scsi-SATA_ST500_ABCDEFG-part37
        startsector=16896 numsectors=1024   # use subset of partition
        fstype=swap        flags=mkswap       cipher=twofish-cbc-plain
        # read fresh 16-byte key from /dev/random whenever used:
        keyfile=/dev/random        keymaxlen=16     keyformat=raw
    }
    # end of cmtab</pre>
<p>The 'basic' target uses an ordinary file &quot;/home/secretiveuser/crypt.fs&quot; to store the encrypted filesystem, perhaps within a normal user's home directory. A loopback device will be automatically allocated (because of the &quot;loop=auto&quot;) by <b>cryptmount</b> to turn this into a block-special device, before mounting. The decryption key for the filesystem is also stored in this user's home directory, making it easier for them to change the password protecting the key.</p>
<p>The 'partition' target uses a whole disk partition to store the encrypted filesystem, with the decryption key stored in the main <b>cryptmount</b> configuration directory.</p>
<p>The 'subset' target is similar to the 'partition' target except that it does not use a whole disk partition. This would allow other groups of blocks within that partition to be used for other filesystems managed via <b>cryptmount</b> or <b>dmsetup.</b></p>
<p>The 'encswap' target uses a subset of blocks within a disk partition to form an encrypted swap device. A new encryption key is read from the system random-number generator /dev/random every time the target is used.</p>
<p>The 'luks' target provides access to an encrypted partition created by the 'cryptsetup-luks' utility. By using the environmental variable $(USERNAME), the filesystem's mount-point will vary depending on which user invokes <b>cryptmount.</b> For example, user 'joe' would find the filesystem mounted below /mnt/luks-partition-joe. <b>cryptmount</b> will be able to mount and unmount the partition, but various advanced LUKS features must be accessed through <b>cryptsetup</b></p>
 <h2>FILES</h2>
<p><i>/etc/cryptmount/cmtab</i> - main configuration file</p>

 <h2>SEE ALSO</h2>
<p><b>cryptmount</b>(8), <b>cryptmount-setup</b>(8), <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-dmsetup/">dmsetup</a></b>(8), <b>openssl</b>(1)</p>

 <h2>COPYRIGHT NOTICE</h2>
<p><b>cryptmount</b> is (C)Copyright 2005-2026, RW Penney <br/> and is supplied with NO WARRANTY. Licencing terms are as described in the file &quot;COPYING&quot; within the cryptmount source distribution.</p>
