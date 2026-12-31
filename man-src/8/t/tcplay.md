---
title: "tcplay(8)"
name: "tcplay"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcplay/"
description: "tcplay – tool to manage TrueCrypt volumes"
---

<p><code>tcplay</code> – tool to manage TrueCrypt volumes</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tcplay</code></td> <td><code>-c</code> <code>-d</code> <var>device</var> [<code>-g</code>] [<code>-z</code>] [<code>-w</code>] [<code>-a</code> <var>pbkdf_hash</var>] [<code>-b</code> <var>cipher</var>] [<code>-f</code> <var>keyfile_hidden</var>] [<code>-k</code> <var>keyfile</var>] [<code>-x</code> <var>pbkdf_hash</var>] [<code>-y</code> <var>cipher</var>]</td> </tr>
</table><table> <tr> <td><code>tcplay</code></td> <td><code>-i</code> <code>-d</code> <var>device</var> [<code>-e</code>] [<code>-p</code>] [<code>-f</code> <var>keyfile_hidden</var>] [<code>-k</code> <var>keyfile</var>] [<code>-s</code> <var>system_device</var>] [<code>--fde</code>] [<code>--use-backup</code>] [<code>--use-hdr-file</code> <var>hdr_file</var>] [<code>--use-hidden-hdr-file</code> <var>hdr_file</var>]</td> </tr>
</table><table> <tr> <td><code>tcplay</code></td> <td><code>-j</code> <var>mapping</var></td> </tr>
</table><table> <tr> <td><code>tcplay</code></td> <td><code>-m</code> <var>mapping</var> <code>-d</code> <var>device</var> [<code>-e</code>] [<code>-p</code>] [<code>-f</code> <var>keyfile_hidden</var>] [<code>-k</code> <var>keyfile</var>] [<code>-s</code> <var>system_device</var>] [<code>-t</code>] [<code>--fde</code>] [<code>--use-backup</code>] [<code>--use-hdr-file</code> <var>hdr_file</var>] [<code>--use-hidden-hdr-file</code> <var>hdr_file</var>]</td> </tr>
</table><table> <tr> <td><code>tcplay</code></td> <td><code>--modify</code> <code>-d</code> <var>device</var> [<code>-k</code> <var>keyfile</var>] [<code>--new-keyfile</code> <var>new_keyfile</var>] [<code>--new-pbkdf-prf</code> <var>pbkdf_hash</var>] [<code>-s</code> <var>system_device</var>] [<code>--fde</code>] [<code>--use-backup</code>] [<code>--use-hdr-file</code> <var>hdr_file</var>] [<code>--use-hidden-hdr-file</code> <var>hdr_file</var>] [<code>--save-hdr-backup</code> <var>hdr_file</var>] [<code>-w</code>]</td> </tr>
</table><table> <tr> <td><code>tcplay</code></td> <td><code>--modify</code> <code>-d</code> <var>device</var> [<code>-k</code> <var>keyfile</var>] <code>--restore-from-backup-hdr</code> [<code>-w</code>]</td> </tr>
</table><table> <tr> <td><code>tcplay</code></td> <td><code>-u</code> <var>mapping</var></td> </tr>
</table><table> <tr> <td><code>tcplay</code></td> <td><code>-h</code> | <code>-v</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>tcplay</code> utility provides full support for creating and opening/mapping TrueCrypt-compatible volumes. It supports the following commands, each with a set of options detailed further below:</p>
<dl> 
<dt><code>-c</code>, <code>--create</code></dt> 
<dd>Create a new encrypted TrueCrypt volume on the device specified by <code>--device</code>.</dd> 
<dt><code>-h,</code> <code>--help</code></dt> 
<dd>Print help message and exit.</dd> 
<dt><code>-i</code>, <code>--info</code></dt> 
<dd>Print out information about the encrypted device specified by <code>--device</code>.</dd> 
<dt><code>-j</code> <var>mapping</var>, <code>--info-mapped</code>=<var>mapping</var></dt> 
<dd>Print out information about the mapped tcplay volume specified by <var>mapping</var>. Information such as key CRC and the PBKDF2 PRF is not available via this command.</dd> 
<dt><code>--modify</code></dt> 
<dd>Modify the volume header. This mode allows changing passphrase, keyfiles, PBKDF2 PRF as well as restoring from a backup header.</dd> 
<dt><code>-m</code> <var>mapping</var>, <code>--map</code>=<var>mapping</var></dt> 
<dd>Map the encrypted TrueCrypt volume on the device specified by <code>--device</code> as a dm(4) mapping called <var>mapping</var>. The <var>mapping</var> argument should not contain any spaces or special characters.</dd> 
<dt><code>-u</code> <var>mapping</var>, <code>--unmap</code>=<var>mapping</var></dt> 
<dd>Removes (unmaps) the dm(4) mapping specified by <var>mapping</var> as well as any related cascade mappings. If you mapped a volume using full disk encryption and created mapping for individual partitions using <a href="/docs/linux/man/8-kpartx/">kpartx</a>(8), you must remove these prior to unmapping the volume.</dd> 
<dt><code>-v,</code> <code>--version</code></dt> 
<dd>Print version message and exit.</dd>
</dl>
<p>Options common to all commands are:</p>
<dl> 
<dt><code>-d</code> <var>device</var>, <code>--device</code>=<var>device</var></dt> 
<dd>Specifies the disk <var>device</var> on which the TrueCrypt volume resides/will reside. This option is mandatory for all commands.</dd> 
<dt><code>-f</code> <var>keyfile_hidden</var>, <code>--keyfile-hidden</code>=<var>keyfile_hidden</var></dt> 
<dd>Specifies a keyfile to use in addition to the passphrase when either creating a hidden volume or when protecting a hidden volume while mapping or querying the outer volume. If you only intend to map a hidden volume, the <code>--keyfile</code> option has to be used. This option can appear multiple times; if so, multiple keyfiles will be used. This option is not valid in the <code>--modify</code> mode.</dd> 
<dt><code>-k</code> <var>keyfile</var>, <code>--keyfile</code>=<var>keyfile</var></dt> 
<dd>Specifies a <var>keyfile</var> to use in addition to the passphrase. This option can appear multiple times; if so, multiple keyfiles will be used.</dd>
</dl>
<p>Additional options for the <code>--create</code> command are:</p>
<dl> 
<dt><code>-a</code> <var>pbkdf_hash</var>, <code>--pbkdf-prf</code>=<var>pbkdf_hash</var></dt> 
<dd>Specifies which hash algorithm to use for the PBKDF2 password derivation. To see which algorithms are supported, specify <code>--pbkdf-prf</code>=<code>help</code>.</dd> 
<dt><code>-b</code> <var>cipher</var>, <code>--cipher</code>=<var>cipher</var></dt> 
<dd>Specifies which cipher algorithm or cascade of ciphers to use to encrypt the new volume. To see which algorithms are supported, specify <code>--cipher</code>=<code>help</code>.</dd> 
<dt><code>-g,</code> <code>--hidden</code></dt> 
<dd>Specifies that the newly created volume will contain a hidden volume. The keyfiles applied to the passphrase for the hidden volume are those specified by <code>--keyfile-hidden</code>. The user will be prompted for the size of the hidden volume interactively.</dd> 
<dt><code>-w,</code> <code>--weak-keys</code></dt> 
<dd>Use <a href="/docs/linux/man/4-urandom/">urandom</a>(4) for key material instead of a strong entropy source. This is in general a really bad idea and should only be used for testing.</dd> 
<dt><code>-x</code> <var>pbkdf_hash</var>, <code>--pbkdf-prf-hidden</code>=<var>pbkdf_hash</var></dt> 
<dd>Specifies which hash algorithm to use for the PBKDF2 password derivation for the hidden volume. Only valid in conjunction with <code>--hidden</code>. If no algorithm is specified, the same as for the outer volume will be used. To see which algorithms are supported, specify <code>--pbkdf-prf-hidden</code>=<code>help</code>.</dd> 
<dt><code>-y</code> <var>cipher</var>, <code>--cipher-hidden</code>=<var>cipher</var></dt> 
<dd>Specifies which cipher algorithm or cascade of ciphers to use to encrypt the hidden volume on the new TrueCrypt volume. Only valid in conjunction with <code>--hidden</code>. If no cipher is specified, the same as for the outer volume will be used. To see which algorithms are supported, specify <code>--cipher-hidden</code>=<code>help</code>.</dd> 
<dt><code>-z,</code> <code>--insecure-erase</code></dt> 
<dd>Skips the secure erase of the disk. Use this option carefully as it is a security risk!</dd>
</dl>
<p>Additional options for the <code>--info</code>, <code>--map</code> and <code>--modify</code> commands are:</p>
<dl> 
<dt><code>-e,</code> <code>--protect-hidden</code></dt> 
<dd>Specifies that an outer volume will be queried or mapped, but its reported size will be adjusted accordingly to the size of the hidden volume contained in it. Both the hidden volume and outer volume passphrase and keyfiles will be required. This option only applies to the <code>--info</code> and <code>--map</code> commands.</dd> 
<dt><code>-p,</code> <code>--prompt-passphrase</code></dt> 
<dd>This option causes <code>tcplay</code> to prompt for a passphrase immediately, even if a keyfile is provided. Normally, if a keyfile is supplied, <code>tcplay</code> will first attempt to unlock the volume using only the keyfile, and only prompt for a passphrase if that first unlocking attempt fails. However, since a failed unlocking attempt can take a non-trivial amount of time, specifying this option can reduce the total unlocking time if both a keyfile and passphrase are required. This option only makes sense if <code>-k</code> or <code>-f</code> are used.</dd> 
<dt><code>-s</code> <var>system_device</var>, <code>--system-encryption</code>=<var>system_device</var></dt> 
<dd>This option is required if you are attempting to access a device that uses system encryption, for example an encrypted Windows system partition. It does not apply to disks using full disk encryption. The <code>--device</code> option will point at the actual encrypted partition, while the <var>system_device</var> argument will point to the parent device (i.e. underlying physical disk) of the encrypted partition.</dd> 
<dt><code>--fde</code></dt> 
<dd>This option is intended to be used with disks using full disk encryption (FDE). When a disk has been encrypted using TrueCrypt's FDE, the complete disk is encrypted except for the first 63 sectors. The <code>--device</code> option should point to the whole disk device, not to any particular partition. The resultant mapping will cover the whole disk, and will not appear as separate partitions. To access individual partitions after mapping, <a href="/docs/linux/man/8-kpartx/">kpartx</a>(8) can be used.</dd> 
<dt><code>--use-backup</code></dt> 
<dd>This option is intended to be used when the primary headers of a volume have been corrupted. This option will force <code>tcplay</code> to use the backup headers, which are located at the end of the device, to access the volume.</dd>
</dl>
<p>Additional options only for the <code>--map</code> command are:</p>
<dl> 
<dt><code>-t</code>, <code>--allow-trim</code></dt> 
<dd>This option enables TRIM (discard) support on the mapped volume.</dd>
</dl>
<p>Additional options only for the <code>--modify</code> command are:</p>
<dl> 
<dt><code>--new-pbkdf-prf</code>=<var>pbkdf_hash</var></dt> 
<dd>Specifies which hash algorithm to use for the PBKDF2 password derivation on reencrypting the volume header. If this option is not specified, the reencrypted header will use the current PRF. To see which algorithms are supported, specify <code>--pbkdf-prf</code>=<code>help</code>.</dd> 
<dt><code>--new-keyfile</code>=<var>keyfile</var></dt> 
<dd>Specifies a <var>keyfile</var> to use in addition to the new passphrase on reencrypting the volume header. This option can appear multiple times; if so, multiple keyfiles will be used.</dd> 
<dt><code>--restore-from-backup-hdr</code></dt> 
<dd>If this option is specified, neither <code>--new-pbkdf-prf</code> nor <code>--new-keyfile</code> should be specified. This option implies <code>--use-backup</code>. Use this option to restore the volume headers from the backup header.</dd>
</dl>
<p>Sending a <code>SIGINFO</code> or <code>SIGUSR1</code> signal to a running <code>tcplay</code> process makes it print progress on slower tasks such as gathering entropy or wiping the volume.</p> <h2>NOTES</h2>
<p>TrueCrypt limits passphrases to 64 characters (including the terminating null character). To be compatible with it, <code>tcplay</code> does the same. All passphrases (excluding keyfiles) are trimmed to 64 characters. Similarly, keyfiles are limited to a size of 1 MB, but up to 256 keyfiles can be used.</p> <h2>PLAUSIBLE DENIABILITY</h2>
<p><code>tcplay</code> offers plausible deniability. Hidden volumes are created within an outer volume. Which volume is accessed solely depends on the passphrase and keyfile(s) used. If the passphrase and keyfiles for the outer volume are specified, no information about the existence of the hidden volume is exposed. Without knowledge of the passphrase and keyfile(s) of the hidden volume its existence remains unexposed. The hidden volume can be protected when mapping the outer volume by using the <code>--protect-hidden</code> option and specifying the passphrase and keyfiles for both the outer and hidden volumes.</p> <h2>VERACRYPT SUPPORT</h2>
<p><code>tcplay</code> offers both legacy TrueCrypt as well as VeraCrypt support. When creating a new volume, the selected PBKDF2 PRF determines whether the volume will use the TrueCrypt or VeraCrypt format. The formats are identical other than the rounds of the key derivation functions as well as the volume signature and minver fields in the header. Converting volumes from one format or another using <code>tcplay</code> is simply a matter of using the <code>--modify</code> option specifying a PBKDF2 PRF hash matching the intended target format with the <code>--new-pbkdf-prf</code> argument.</p>
<p>PBKDF2 PRFs suffixed with <code>-VC</code> are VeraCrypt PRFs, whilst all others are legacy TrueCrypt PRFs. By default, new volumes are created with a VeraCrypt PRF to offer better security.</p>
<p>NOTE: Failed unlocking attempts even for legacy TrueCrypt volumes now take significantly longer than before, as <code>tcplay</code> will cycle through all PRFs, including the VeraCrypt PRFs with much higher number of PRF iterations. Successful attempts should still take the same amount of time as before, as the legacy PRF settings are tried first. One notable exception is if both a keyfile and a passphrase is required. Normally, <code>tcplay</code> would first attempt an unlock attempt with just the keyfile, and only prompt for a passphrase after that attempt failed. If it is known in advance that both a keyfile and passphrase are required to unlock a volume, the <code>-p</code> option to <code>--info</code> and <code>--map</code> can more than halve the time required to unlock the volume.</p> <h2>EXAMPLES</h2>
<p>Create a new TrueCrypt volume on /dev/vn0 using the cipher cascade of AES and Twofish and the Whirlpool hash algorithm for PBKDF2 password derivation and two keyfiles, one.key and two.key:</p>
<p><code>tcplay</code> <code>--create</code> <code>--device</code>=<code>/dev/vn0</code> <code>--cipher</code>=<code>TWOFISH-256-XTS,AES-256-XTS</code> <code>--pbkdf-prf</code>=<code>whirlpool</code> <code>--keyfile</code>=<code>one.key</code> <code>--keyfile</code>=<code>two.key</code></p>
<p>Map the outer volume on the TrueCrypt volume on /dev/vn0 as <b>truecrypt1</b>, but protect the hidden volume, using the keyfile hidden.key, from being overwritten:</p>
<p><code>tcplay</code> <code>--map</code>=<code>truecrypt1</code> <code>--device</code>=<code>/dev/vn0</code> <code>--protect-hidden</code> <code>--keyfile-hidden</code>=<code>hidden.key</code></p>
<p>Map the hidden volume on the TrueCrypt volume on /dev/vn0 as <b>truecrypt2</b>, using the keyfile hidden.key:</p>
<p><code>tcplay</code> <code>--map</code>=<code>truecrypt2</code> <code>--device</code>=<code>/dev/vn0</code> <code>--keyfile</code>=<code>hidden.key</code></p>
<p>Map and mount the volume in the file secvol on Linux:</p>
<p><b>losetup</b> <code>/dev/loop1</code> <code>secvol</code></p>
<p><code>tcplay</code> <code>--map</code>=<code>secv</code> <code>--device</code>=<code>/dev/loop1</code></p>
<p><b>mount</b> <code>/dev/mapper/secv</code> <code>/mnt</code></p>
<p>Similarly on DragonFly:</p>
<p><b>vnconfig</b> <code>vn1</code> <code>secvol</code></p>
<p><code>tcplay</code> <code>--map</code>=<code>secv</code> <code>--device</code>=<code>/dev/vn1</code></p>
<p><b>mount</b> <code>/dev/mapper/secv</code> <code>/mnt</code></p>
<p>Unmapping the volume <b>truecrypt2</b> on both Linux and DragonFly after unmounting:</p>
<p><b>dmsetup</b> <code>remove</code> <code>truecrypt2</code></p>
<p>Or alternatively:</p>
<p><code>tcplay</code> <code>--unmap</code>=<code>truecrypt2</code></p>
<p>A hidden volume whose existence can be plausibly denied and its outer volume can for example be created with</p>
<p><code>tcplay</code> <code>--create</code> <code>--hidden</code> <code>--device</code>=<code>/dev/loop0</code> <code>--cipher</code>=<code>TWOFISH-256-XTS,AES-256-XTS</code> <code>--pbkdf-prf</code>=<code>whirlpool</code> <code>--keyfile</code>=<code>one.key</code> <code>--cipher-hidden</code>=<code>AES-256-XTS</code> <code>--pbkdf-prf-hidden</code>=<code>whirlpool</code> <code>--keyfile-hidden</code>=<code>hidden.key</code></p>
<p><code>tcplay</code> will prompt the user for the passphrase for both the outer and hidden volume as well as the size of the hidden volume inside the outer volume. The hidden volume will be created inside the area spanned by the outer volume. The hidden volume can optionally use a different cipher and prf function as specified by the <code>--cipher-hidden</code> and <code>--pbkdf-prf-hidden</code> options. Which volume is later accessed depends only on which passphrase and keyfile(s) are being used, so that the existence of the hidden volume remains unknown without knowledge of the passphrase and keyfile it is protected by since it is located within the outer volume. To map the outer volume without potentially damaging the hidden volume, the passphrase and keyfile(s) of the hidden volume must be known and provided alongside the <code>--protect-hidden</code> option.</p>
<p>A disk encrypted using full disk encryption can be mapped using</p>
<p><code>tcplay</code> <code>--map</code>=<code>tcplay_sdb</code> <code>--device</code>=<code>/dev/sdb</code> <code>--fde</code></p>
<p>To access individual partitions on the now mapped disk, the following command will generate mappings for each individual partition on the encrypted disk:</p>
<p><b>kpartx</b> <code>--av</code> <code>/dev/mapper/tcplay_sdb</code></p>
<p>To restore the main volume header from the backup header, the following command can be used:</p>
<p><code>tcplay</code> <code>--modify</code> <code>--device</code>=<code>/dev/sdb</code> <code>--restore-from-backup-hdr</code></p>
<p>As with most other commands, which header is saved (used as source) depends on the passphrase and keyfiles used.</p>
<p>To save a backup copy of a header, the following command can be used:</p>
<p><code>tcplay</code> <code>--modify</code> <code>--device</code>=<code>/dev/sdb</code> <code>--save-hdr-backup</code>=<code>/tmp/sdb_backup_header.hdr</code></p>
<p>As with most other commands, which header is saved (used as source) depends on the passphrase and keyfiles used.</p>
<p>To restore a header from a backup header file, the following command can be used:</p>
<p><code>tcplay</code> <code>--modify</code> <code>-use-hdr-file</code>=<code>/tmp/sdb_backup_header.hdr</code></p>
<p>Similarly, to restore a hidden header from a backup header file:</p>
<p><code>tcplay</code> <code>--modify</code> <code>-use-hidden-hdr-file</code>=<code>/tmp/sdb_backup_hidden_header.hdr</code></p>
<p>Which header is used as the source of the operation will still depend on the passphrase and keyfiles used. Even if you use the <code>--use-hidden-hdr-file</code> option, if you specify the passphrase and keyfiles for the main header, the main header will be used instead.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-crypttab/">crypttab</a>(5), <a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a>(8), <a href="/docs/linux/man/8-dmsetup/">dmsetup</a>(8), <a href="/docs/linux/man/8-kpartx/">kpartx</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>tcplay</code> utility appeared in DragonFly 2.11.</p> <h2>AUTHORS</h2>
<p>Alex Hornung</p>
