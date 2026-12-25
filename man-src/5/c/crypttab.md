---
title: "crypttab(5)"
name: "crypttab"
section: "5"
letter: "c"
url: "/docs/linux/man/5-crypttab/"
description: "crypttab – static information about encrypted filesystems"
---

<p>crypttab – static information about encrypted filesystems</p> <h2>DESCRIPTION</h2>
<p>The file /etc/crypttab contains descriptive information about encrypted devices. crypttab is only read by programs (e.g. <b>cryptdisks_start</b> and <b>cryptdisks_stop</b>), and not written; it is the duty of the system administrator to properly create and maintain this file. crypttab entries are treated sequentially, so their order matters (dependencies need to listed first).</p>
<p>Each encrypted device is described on a separate line. Fields on each line are separated by tabs or spaces. Lines starting with '#' are comments, and blank lines are ignored. Octal sequences \0<i>num</i> within a field are decoded, which can be used for values containing spaces or special characters. A backslash which doesn't start an octal sequence yields undefined behavior.</p>
<p>The first field, <i>target</i>, describes the mapped device name. It must be a plain filename without any directory components. A mapped device which encrypts/decrypts data to/from the <i>source device</i> will be created at /dev/mapper/target by <b>cryptsetup</b>.</p>
<p>The second field, <i>source device</i>, describes either the block special device or file that contains the encrypted data. Instead of giving the <i>source device</i> explicitly, the UUID (resp. LABEL, PARTUUID and PARTLABEL) is supported as well, using “UUID=&lt;uuid&gt;” (resp. “LABEL=&lt;label&gt;”, “PARTUUID=&lt;partuuid&gt;” and “PARTLABEL=&lt;partlabel&gt;”).</p>
<p>The third field, <i>key file</i>, describes the file to use as a key for decrypting the data of the <i>source device</i>. In case of a <i>keyscript</i>, the value of this field is given as argument to the keyscript. Note that the <i>entire</i> key file will be used as the passphrase; the passphrase must <i>not</i> be followed by a newline character.</p>
<p>It can also be a device name (e.g. /dev/urandom), note however that LUKS requires a persistent key and therefore does <i>not</i> support random data keys.</p>
<p>If the <i>key file</i> is the string <i>none</i>, a passphrase will be read interactively from the console. In this case, the options check, checkargs and tries may be useful.</p>
<p>The fourth field, <i>options</i>, is an optional comma-separated list of options and/or flags describing the device type (<i>luks</i>, <i>tcrypt</i>, <i>bitlk</i>, <i>fvault2</i>, or <i>plain</i> which is also the default) and cryptsetup options associated with the encryption process. The supported options are described below. For plain dm-crypt devices the <i>cipher</i>, <i>hash</i> and <i>size</i> options are required. Some options can be changed on active mappings using <b>cryptsetup refresh [&lt;options&gt;] &lt;name&gt;</b>. Furthermore some options can be permanently written into metadata of LUKS2 headers using cryptsetup's <i>--persistent</i> flag.</p>
<p>Note that the first three fields are required and that a missing field will lead to unspecified behaviour.</p> <h2>ON DIFFERENT CRYPTTAB FORMATS</h2>
<p>Please note that there are several independent cryptsetup wrappers with their own <i>crypttab</i> format. This manpage covers Debian's implementation for <i>initramfs</i> scripts and <i>SysVinit</i> init scripts. <i>systemd</i> brings its own <i>crypttab</i> implementation. We try to cover the differences between the <i>systemd</i> and our implementation in this manpage, but if in doubt, better check the <i>systemd</i> <b><a href="/docs/linux/man/5-crypttab/">crypttab</a></b>(5) manpage, e.g. online at <b>https://www.freedesktop.org/software/systemd/man/crypttab.html</b>.</p> <h2>OPTIONS</h2>
<p><i>cipher</i>=&lt;cipher&gt;</p>
<p>Encryption algorithm (ignored for LUKS and TCRYPT devices). See <b>cryptsetup -c</b>.</p>
<p><i>size</i>=&lt;size&gt;</p>
<p>Encryption key size (ignored for LUKS and TCRYPT devices). See <b>cryptsetup -s</b>.</p>
<p><i>sector-size</i>=&lt;bytes&gt;</p>
<p>Sector size. See <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) for possible values and the default value of this option.</p>
<p><i>hash</i>=&lt;hash&gt;</p>
<p>Hash algorithm (ignored for LUKS and TCRYPT devices). See <b>cryptsetup -h</b>.</p>
<p><i>offset</i>=&lt;offset&gt;</p>
<p>Start offset (ignored for LUKS and TCRYPT devices). Uses <b>cryptsetup -o</b>.</p>
<p><i>skip</i>=&lt;skip&gt;</p>
<p>Skip sectors at the beginning (ignored for LUKS and TCRYPT devices). Uses <b>cryptsetup -p</b>.</p>
<p><i>keyfile-offset</i>=&lt;keyfile-offset&gt;</p>
<p>Specifies the number of bytes to skip at the start of the key file.</p>
<p><i>keyfile-size</i>=&lt;keyfile-size&gt;</p>
<p>Specifies the maximum number of bytes to read from the key file. The default is to read the whole file up to the compiled-in maximum, that can be queried with <b>cryptsetup --help</b>. This option is ignored for plain dm-crypt devices, as the key file size is then given by the encryption key size (option <i>size</i>).</p>
<p><i>keyslot</i>=&lt;slot&gt;, <i>key-slot</i>=&lt;slot&gt;</p>
<p>Key slot (ignored for non-LUKS devices). See <b>cryptsetup -S</b>.</p>
<p><i>header</i>=&lt;path&gt;</p>
<p>Detached header file (ignored for plain dm-crypt devices). See <b>cryptsetup --header</b>.</p>
<p><i>verify</i></p>
<p>Verify password. Uses <b>cryptsetup -y</b>.</p>
<p><i>readonly</i>, <i>read-only</i></p>
<p>Set up a read-only mapping.</p>
<p><i>tries</i>=&lt;num&gt;</p>
<p>Try to unlock the device &lt;num&gt; before failing. It's particularly useful when using a passphrase or a <i>keyscript</i> that asks for interactive input. If you want to disable retries, pass “tries=1”. Default is “3”. Setting “tries=0” means infinitive retries.</p>
<p><i>discard</i></p>
<p>Allow using of discards (TRIM) requests for device.</p><p>Starting with Debian 10 (Buster), this option is added per default to new dm-crypt devices by the Debian Installer. If you don't care about leaking access patterns (filesystem type, used space) and don't have hidden truecrypt volumes inside this volume, then it should be safe to enable this option. See the following warning for further information.</p>
<p><b>WARNING</b>: Assess the specific security risks carefully before enabling this option. For example, allowing discards on encrypted devices may lead to the leak of information about the ciphertext device (filesystem type, used space etc.) if the discarded blocks can be located easily on the device later.</p> <p><i>luks</i></p>
<p>Force LUKS mode. When this mode is used, the following options are ignored since they are provided by the LUKS header on the device: <i>cipher=</i>, <i>hash=</i>, <i>size=</i></p>
<p><i>plain</i></p>
<p>Force plain encryption mode.</p>
<p><i>bitlk</i></p>
<p>Force BITLK (Windows BitLocker-compatible) mode. WARNING: <i>crypttab</i> support is currently experimental.</p>
<p><i>fvault2</i></p>
<p>Force Apple's FileVault2 mode. Only the (legacy) FileVault2 format based on Core Storage and HFS+ filesystem (introduced in MacOS X 10.7 Lion) is currently supported; the new version of FileVault based on the APFS filesystem used in recent macOS versions is not supported.</p>
<p><i>tcrypt</i></p>
<p>Use TrueCrypt encryption mode. When this mode is used, the following options are ignored since they are provided by the TrueCrypt header on the device or do not apply: <i>cipher=</i>, <i>hash=</i>, <i>keyfile-offset=</i>, <i>keyfile-size=</i>, <i>size=</i></p>
<p><i>veracrypt</i>, <i>tcrypt-veracrypt</i></p>
<p>Use VeraCrypt extension to TrueCrypt device. Only useful in conjunction with <i>tcrypt</i> option (ignored for non-TrueCrypt devices).</p>
<p><i>tcrypthidden</i>, <i>tcrypt-hidden</i></p>
<p>Use hidden TCRYPT header (ignored for non-TCRYPT devices).</p>
<p><i>same-cpu-crypt</i></p>
<p>Perform encryption using the same cpu that IO was submitted on.</p>
<p><i>submit-from-crypt-cpus</i></p>
<p>Disable offloading writes to a separate thread after encryption.</p>
<p><i>no-read-workqueue</i>, <i>no-write-workqueue</i></p>
<p>Bypass dm-crypt internal workqueue and process read or write requests synchronously.</p>
<p><i>swap</i></p>
<p>Run <b>mkswap</b> on the created device.</p><p>This option is ignored for <i>initramfs</i> devices.</p> <p><i>tmp</i>[=&lt;tmpfs&gt;]</p>
<p>Run <b>mkfs</b> with filesystem type &lt;tmpfs&gt; (or ext4 if omitted) on the created device.</p><p>This option is ignored for <i>initramfs</i> devices.</p> <p><i>check</i>[=&lt;check&gt;]</p>
<p>Check the content of the target device by a suitable program; if the check fails, the device is closed immediately. The program is being run with decrypted volume (target device) as first positional argument and, if the <i>checkargs</i> option is used, its value as second argument. See the CHECKSCRIPTS section for more information.</p><p>The program is either specified by full path or relative to /lib/cryptsetup/checks/. If omitted, then the value of $CRYPTDISKS_CHECK set in /etc/default/cryptdisks is used (blkid by default).</p>
<p>This option is specific to the Debian <i>crypttab</i> format. It's not supported by <i>systemd</i>.</p> <p><i>checkargs</i>=&lt;arguments&gt;</p>
<p>Give &lt;arguments&gt; as the second argument to the check script. See the CHECKSCRIPTS section for more information.</p><p>This option is specific to the Debian <i>crypttab</i> format. It's not supported by <i>systemd</i>.</p> <p><i>initramfs</i></p>
<p>The initramfs hook processes the root device, any resume devices and any devices with the <i>initramfs</i> option set. These devices are processed within the initramfs stage of boot. As an example, that allows the use of remote unlocking using dropbear.</p><p>This option is specific to the Debian <i>crypttab</i> format. It's not supported by <i>systemd</i>.</p> <p><i>noearly</i></p>
<p>The cryptsetup init scripts are invoked twice during the boot process - once before lvm, raid, etc. are started and once again after that. Sometimes you need to start your encrypted disks in a special order. With this option the device is ignored during the first invocation of the cryptsetup init scripts.</p><p>This option is ignored for <i>initramfs</i> devices and specific to the Debian <i>crypttab</i> format. It's not supported by <i>systemd</i>.</p> <p><i>noauto</i></p>
<p>Entirely ignore the device at the boot process. It's still possible to map the device manually using cryptdisks_start.</p><p>This option is ignored for <i>initramfs</i> devices and specific to the Debian <i>crypttab</i> format.</p> <p><i>loud</i></p>
<p>Be loud. Print warnings if a device does not exist. This option overrides the option <i>quiet</i>.</p><p>This option is ignored for <i>initramfs</i> devices and specific to the Debian <i>crypttab</i> format. It's not supported by <i>systemd</i>.</p> <p><i>quiet</i></p>
<p>Be quiet. Don't print warnings if a device does not exist. This option overrides the option <i>loud</i>.</p><p>This option is ignored for <i>initramfs</i> devices and specific to the Debian <i>crypttab</i> format. It's not supported by <i>systemd</i>.</p> <p><i>keyscript</i>=&lt;path&gt;</p>
<p>The executable at the indicated path is executed with the value of the <i>third field</i> as only argument. The keyscript's standard output is passed to cryptsetup as decyption key. Its exit status is currently ignored, but no assumption should be made in that regard. When used in initramfs, the executable either needs to be self-contained (i.e. doesn't rely on any external program which is not present in the initramfs environment) or the dependencies have to added to the initramfs image by other means. The program is either specified by full path or relative to /lib/cryptsetup/scripts/.</p><p>LIMITATIONS: All binaries and files on which the keyscript depends must be available at the time of execution. Special care needs to be taken for encrypted filesystems like /usr or /var. As an example, unlocking encrypted /usr must not depend on binaries from /usr/(s)bin.</p>
<p>This option is specific to the Debian <i>crypttab</i> format. It's not supported by <i>systemd</i>.</p>
<p>WARNING: With systemd as init system, this option might be ignored. At the time this is written (December 2016), the systemd cryptsetup helper doesn't support the keyscript option to /etc/crypttab. For the time being, the only option to use keyscripts along with systemd is to force processing of the corresponding crypto devices in the initramfs. See the 'initramfs' option for further information.</p>
<p>All fields of the appropriate crypttab entry are available to the keyscript as exported environment variables:</p>
<p>CRYPTTAB_NAME, _CRYPTTAB_NAME</p>
<p>The target name (after resp. before octal sequence decoding).</p>
<p>CRYPTTAB_SOURCE, _CRYPTTAB_SOURCE</p>
<p>The source device (after resp. before octal sequence decoding and device resolution).</p>
<p>CRYPTTAB_KEY, _CRYPTTAB_KEY</p>
<p>The value of the third field (after resp. before octal sequence decoding).</p>
<p>CRYPTTAB_OPTIONS, _CRYPTTAB_OPTIONS</p>
<p>A list of exported crypttab options (after resp. before octal sequence decoding).</p>
<p>CRYPTTAB_OPTION_&lt;option&gt;</p>
<p>The value of the appropriate crypttab option, with value set to 'yes' in case the option is merely a flag. For option aliases, such as 'readonly' and 'read-only', the variable name refers to the first alternative listed (thus 'CRYPTTAB_OPTION_readonly' in that case). If the crypttab option name contains '-' characters, then they are replaced with '_' in the exported variable name. For instance, the value of the 'CRYPTTAB_OPTION_keyfile_offset' environment variable is set to the value of the 'keyfile-offset' crypttab option.</p>
<p>CRYPTTAB_TRIED</p>
<p>Number of previous tries since start of cryptdisks (counts until maximum number of tries is reached).</p>
 <h2>CHECKSCRIPTS</h2>
<p><i>blkid</i></p>
<p>Checks for any known filesystem. Supports a filesystem type as argument via &lt;checkargs&gt;:</p>
<p>•no checkargs - succeeds if any valid filesystem is found on the device.</p>

<p>•&quot;none&quot; - succeeds if no valid filesystem is found on the device.</p>

<p>•&quot;ext4&quot; [or another filesystem type like xfs, swap, crypto_LUKS, ...] - succeeds if ext4 filesystem is found on the device.</p> <p><i>un_blkid</i></p>
<p>Checks for no known filesystem. Supports a filesystem type as argument via &lt;checkargs&gt;:</p>
<p>•no checkargs - succeeds if no valid filesystem is found on the device.</p>

<p>•&quot;ext4&quot; [or another filesystem type like xfs, swap, crypto_LUKS, ...] - succeeds if no ext4 filesystem is found on the device.</p> <h2>EXAMPLES</h2> <pre># Encrypted swap device
cswap /dev/sda6 /dev/urandom plain,cipher=aes-xts-plain64,size=256,hash=sha1,swap
# Encrypted LUKS disk with interactive password, identified by its UUID, discard enabled
cdisk0 UUID=12345678-9abc-def012345-6789abcdef01 none luks,discard
# Encrypted TCRYPT disk with interactive password, discard enabled
tdisk0 /dev/sr0 none tcrypt,discard
# Encrypted ext4 disk with interactive password, discard enabled
# - retry 5 times if the check fails
cdisk1 /dev/sda2 none plain,cipher=aes-xts-plain64,size=256,hash=sha1,check,checkargs=ext4,tries=5,discard
# Encrypted disk with interactive password, discard enabled
# - use a nondefault check script
# - no retries
cdisk2 /dev/sdc1 none plain,cipher=aes-xts-plain64,size=256,hash=sha1,check=customscript,tries=1,discard
# Encrypted disk with interactive password, discard enabled
# - Twofish as the cipher, RIPEMD-160 as the hash
cdisk3 /dev/sda3 none plain,cipher=twofish,size=256,hash=ripemd160,discard
   </pre>  <h2>ENVIRONMENT</h2>
<p><i>CRYPTDISKS_ENABLE</i></p>
<p>Set to <i>yes</i> to run cryptdisks initscripts at startup. Set to <i>no</i> to disable cryptdisks initscripts. Default is <i>yes</i>.</p>
<p><i>CRYPTDISKS_MOUNT</i></p>
<p>Specifies the mountpoints that are mounted before cryptdisks is invoked. Takes mountpoints configured in /etc/fstab as arguments. Separate mountpoints by space. This is useful for keys on removable devices, such as cdrom, usbstick, flashcard, etc. Default is unset.</p>
<p><i>CRYPTDISKS_CHECK</i></p>
<p>Specifies the default checkscript to be run against the target device, after cryptdisks has been invoked. The target device is passed as the first and only argument to the checkscript. Takes effect if the <i>check</i> option is given in crypttab with no value. See documentation for <i>check</i> option above for more information.</p> <h2>KNOWN UPGRADE ISSUES</h2>
<p>The upstream defaults for encryption cipher, hash and keysize have changed several times in the past, and they're expected to change again in future, for example if security issues arise. On LUKS devices, the used settings are stored in the LUKS header, and thus don't need to be configured in /etc/crypttab. For plain dm-crypt devices, no information about used cipher, hash and keysize are available at all. Therefore we strongly suggest to configure the cipher, hash and keysize in /etc/crypttab for plain dm-crypt devices, even if they match the current default.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-cryptdisks_start/">cryptdisks_start</a></b>(8), <b><a href="/docs/linux/man/8-cryptdisks_stop/">cryptdisks_stop</a></b>(8), /usr/share/doc/cryptsetup-initramfs/README.initramfs.gz</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by Bastian Kleineidam &lt;calvin@debian.org&gt; for the Debian distribution of cryptsetup. It has been further improved by Michael Gebetsroither &lt;michael.geb@gmx.at&gt;, David Härdeman &lt;david@hardeman.nu&gt; and Jonas Meurer &lt;jonas@freesources.org&gt;.</p>
