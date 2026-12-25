---
title: "cryptsetup(8)"
name: "cryptsetup"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup/"
description: "cryptsetup – utility for configuring and managing encrypted storage devices"
---

<p>cryptsetup – utility for configuring and managing encrypted storage devices</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup &lt;action&gt; [&lt;options&gt;] &lt;action
    args&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>Cryptsetup</b> is a utility for configuring and managing full-disk encryption on storage devices. It can encrypt block devices (such as hard drives or partitions) and containers (disk images stored as files).</p>
<p>When you unlock an encrypted volume, <b>cryptsetup</b> creates a new device mapping that applications can access like any regular storage device. The actual encryption and decryption work is performed transparently by the kernel’s device-mapper dm-crypt driver.</p>
<p><b>Cryptsetup</b> works with two main volume types: plain encrypted volumes and LUKS (Linux Unified Key Setup) volumes. Plain volumes provide basic encryption, while LUKS volumes include a metadata header that enables advanced features like multiple keyslots and key management. Additionally, LUKS can be used to manage hardware-based encryption on OPAL-capable storage drives.</p>
<p><b>Cryptsetup</b> also provides limited support for volumes created by other encryption systems, including <b>loop-AES</b>, <b>TrueCrypt</b>, <b>VeraCrypt</b>, <b>BitLocker</b>, and <b>FileVault2</b>.</p>
<p>For more information about a specific cryptsetup action, see <b>cryptsetup-&lt;action&gt;</b>(8), where <b>&lt;action&gt;</b> is the name of the cryptsetup action.</p>
<p>Cryptsetup devices can be activated during boot through <b><a href="/docs/linux/man/5-crypttab/">crypttab</a></b>(5), which is part of <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) or other system init scripts.</p> <h2>BASIC ACTIONS</h2>
<p>The following are valid actions for all supported device types.</p> <h3>OPEN</h3>
<p><b>open &lt;device&gt; &lt;name&gt; --type &lt;device_type&gt;</b></p>
<p>Opens (creates a mapping with) &lt;name&gt; backed by device &lt;device&gt;. See <b>cryptsetup-open</b>(8).</p> <h3>CLOSE</h3>
<p><b>close &lt;name&gt;</b></p>
<p>Removes the existing mapping &lt;name&gt; and wipes the key from kernel memory. See <b>cryptsetup-close</b>(8).</p> <h3>STATUS</h3>
<p><b>status &lt;name&gt;</b></p>
<p>Reports the status for the mapping &lt;name&gt;. See <b>cryptsetup-status</b>(8).</p> <h3>RESIZE</h3>
<p><b>resize &lt;name&gt;</b></p>
<p>Resizes an active mapping &lt;name&gt;. See <b>cryptsetup-resize</b>(8).</p> <h3>REFRESH</h3>
<p><b>refresh &lt;name&gt;</b></p>
<p>Refreshes parameters of active mapping &lt;name&gt;. See <b>cryptsetup-refresh</b>(8).</p> <h3>REENCRYPT</h3>
<p><b>reencrypt &lt;device&gt; or --active-name &lt;name&gt; [&lt;new_name&gt;]</b></p>
<p>Run LUKS device reencryption. See <b><a href="/docs/linux/man/8-cryptsetup-reencrypt/">cryptsetup-reencrypt</a></b>(8).</p> <h2>PLAIN MODE</h2>
<p>Plain dm-crypt encrypts the device sector-by-sector with a single, non-salted hash of the passphrase. No checks are performed, and no metadata is used. There is no formatting operation. When the raw device is mapped (opened), the usual device operations can be used on the mapped device, including filesystem creation. Mapped devices usually reside in /dev/mapper/&lt;name&gt;.</p>
<p>The following are valid plain device type actions:</p> <h3>OPEN</h3>
<p><b>open --type plain &lt;device&gt; &lt;name&gt;</b> <br/> create &lt;name&gt; &lt;device&gt; (<b>OBSOLETE syntax</b>)</p>
<p>Opens (creates a mapping with) &lt;name&gt; backed by device &lt;device&gt;. See <b>cryptsetup-open</b>(8).</p> <h2>LUKS EXTENSION</h2>
<p>LUKS, the Linux Unified Key Setup, is a standard for disk encryption. It adds a standardized header at the start of the device, a keyslot area directly behind the header and the bulk data area behind that. The whole set is called a 'LUKS container'. The device that a LUKS container resides on is called a 'LUKS device'. For most purposes, both terms can be used interchangeably.</p>
<p>LUKS can manage multiple passphrases that can be individually revoked or changed. Each passphrase uses an individual keyslot containing a volume key for data encryption. Keyslots can be securely scrubbed from persistent media due to the use of anti-forensic stripes. Passphrases are protected against brute-force attacks by the Password-Based Key Derivation Function (PBKDF). A passphrase stored in a file is called a key file. The only difference between a passphrase and a key file is that a key file can contain binary data. Both are processed the same.</p>
<p>LUKS version 1 (or LUKS1) is the original metadata format, while LUKS2 is a new version that allows additional extensions like different PBKDF algorithms or authenticated encryption. You can format the device with a specific LUKS version with <b>--type luks1</b> or <b>--type luks2</b> in the <b>luksFormat</b> command. Normally, you do not need to specify any version as it is recognized automatically. The default format is LUKS2.</p>
<p>The <b>&lt;device&gt;</b> parameter can also be specified by a LUKS UUID in the format UUID=&lt;uuid&gt;.</p>
<p>The LUKS header can be detached from data (stored separately). To specify a detached header, the --header parameter can be used in all LUKS commands and always takes precedence over the positional <b>&lt;device&gt;</b> parameter.</p>
<p>The following are valid LUKS actions:</p> <h3>FORMAT</h3>
<p><b>luksFormat &lt;device&gt; [&lt;key file&gt;]</b></p>
<p>Initializes a LUKS partition and sets the initial passphrase (for keyslot 0). See <b>cryptsetup-luksFormat</b>(8).</p> <h3>OPEN</h3>
<p><b>open --type luks &lt;device&gt; &lt;name&gt;</b> <br/> luksOpen &lt;device&gt; &lt;name&gt; (<b>old syntax</b>)</p>
<p>Opens the LUKS device &lt;device&gt; and sets up a mapping &lt;name&gt; after successful verification of the supplied passphrase. See <b>cryptsetup-open</b>(8).</p> <h3>SUSPEND</h3>
<p><b>luksSuspend &lt;name&gt;</b></p>
<p>Suspends an active device (all IO operations will block and accesses to the device will wait indefinitely) and wipes the encryption key from kernel memory. See <b>cryptsetup-luksSuspend</b>(8).</p> <h3>RESUME</h3>
<p><b>luksResume &lt;name&gt;</b></p>
<p>Resumes a suspended device and reinstates the encryption key. See <b>cryptsetup-luksResume</b>(8).</p> <h3>ADD KEY</h3>
<p><b>luksAddKey &lt;device&gt; [&lt;key file with new key&gt;]</b></p>
<p>Adds a new passphrase using an existing passphrase. See <b>cryptsetup-luksAddKey</b>(8).</p> <h3>REMOVE KEY</h3>
<p><b>luksRemoveKey &lt;device&gt; [&lt;key file with passphrase to be removed&gt;]</b></p>
<p>Removes the supplied passphrase from the LUKS device. See <b>cryptsetup-luksRemoveKey</b>(8).</p> <h3>CHANGE KEY</h3>
<p><b>luksChangeKey &lt;device&gt; [&lt;new key file&gt;]</b></p>
<p>Changes an existing passphrase. See <b>cryptsetup-luksChangeKey</b>(8).</p> <h3>CONVERT KEY</h3>
<p><b>luksConvertKey &lt;device&gt;</b></p>
<p>Converts an existing LUKS2 keyslot to new PBKDF parameters. See <b>cryptsetup-luksConvertKey</b>(8).</p> <h3>KILL SLOT</h3>
<p><b>luksKillSlot &lt;device&gt; &lt;number&gt;</b></p>
<p>Wipe the keyslot with the &lt;number&gt; from the LUKS device. See <b>cryptsetup-luksKillSlot</b>(8).</p> <h3>ERASE</h3>
<p><b>erase &lt;device&gt;</b> <br/> luksErase &lt;device&gt; (<b>old syntax</b>)</p>
<p>Erase all keyslots and make the LUKS container permanently inaccessible. See <b>cryptsetup-erase</b>(8).</p> <h3>UUID</h3>
<p><b>luksUUID &lt;device&gt;</b></p>
<p>Print or set the UUID of a LUKS device. See <b>cryptsetup-luksUUID</b>(8).</p> <h3>IS LUKS</h3>
<p><b>isLuks &lt;device&gt;</b></p>
<p>Returns true, if &lt;device&gt; is a LUKS device, false otherwise. See <b>cryptsetup-isLuks</b>(8).</p> <h3>DUMP</h3>
<p><b>luksDump &lt;device&gt;</b></p>
<p>Dump the header information of a LUKS device. See <b>cryptsetup-luksDump</b>(8).</p> <h3>HEADER BACKUP</h3>
<p><b>luksHeaderBackup &lt;device&gt; --header-backup-file &lt;file&gt;</b></p>
<p>Stores a binary backup of the LUKS header and keyslot area. See <b>cryptsetup-luksHeaderBackup</b>(8).</p> <h3>HEADER RESTORE</h3>
<p><b>luksHeaderRestore &lt;device&gt; --header-backup-file &lt;file&gt;</b></p>
<p>Restores a binary backup of the LUKS header and keyslot area from the specified file. See <b>cryptsetup-luksHeaderRestore</b>(8).</p> <h3>TOKEN</h3>
<p><b>token &lt;add|remove|import|export&gt; &lt;device&gt;</b></p>
<p>Manipulate token objects used for obtaining passphrases. See <b>cryptsetup-token</b>(8).</p> <h3>CONVERT</h3>
<p><b>convert &lt;device&gt; --type &lt;format&gt;</b></p>
<p>Converts the device between LUKS1 and LUKS2 format (if possible). See <b>cryptsetup-convert</b>(8).</p> <h3>CONFIG</h3>
<p><b>config &lt;device&gt;</b></p>
<p>Set permanent configuration options (store to LUKS header). See <b>cryptsetup-config</b>(8).</p> <h2>LOOP-AES EXTENSION</h2>
<p>Cryptsetup supports mapping a loop-AES encrypted partition using a compatibility mode.</p> <h3>OPEN</h3>
<p><b>open --type loopaes &lt;device&gt; &lt;name&gt; --key-file &lt;keyfile&gt;</b> <br/> loopaesOpen &lt;device&gt; &lt;name&gt; --key-file &lt;keyfile&gt; (<b>old syntax</b>)</p>
<p>Opens the loop-AES &lt;device&gt; and sets up a mapping &lt;name&gt;. See <b>cryptsetup-open</b>(8).</p>
<p>See also section 7 of the FAQ and <i>loop-AES</i> &lt;http://loop-aes.sourceforge.net&gt; for more information regarding loop-AES.</p> <h2>TCRYPT (TRUECRYPT AND VERACRYPT COMPATIBLE) EXTENSION</h2>
<p>Cryptsetup supports mapping of TrueCrypt, tcplay, or VeraCrypt encrypted partitions using a native Linux kernel API. Header formatting and TCRYPT header change are not supported; cryptsetup never changes the TCRYPT header on-device.</p>
<p>TCRYPT extension requires the kernel userspace crypto API to be available. If you are configuring the kernel yourself, enable &quot;User-space interface for symmetric key cipher algorithms&quot; in &quot;Cryptographic API&quot; section (CRYPTO_USER_API_SKCIPHER .config option).</p>
<p>Because the TCRYPT header is encrypted, you must always provide a valid passphrase and keyfiles.</p>
<p>Cryptsetup should recognize all header variants, except legacy cipher chains using LRW encryption mode with a 64-bit encryption block (namely, Blowfish in LRW mode is not recognized; this is a limitation of the kernel crypto API).</p>
<p>VeraCrypt is an extension of TrueCrypt with an increased iteration count, so unlocking can take quite a lot of time.</p>
<p>To open a VeraCrypt device with a custom Personal Iteration Multiplier (PIM) value, use either the --veracrypt-pim PIM option to directly specify the PIM on the command line or use --veracrypt-query-pim to be prompted for the PIM.</p>
<p>The PIM value affects the number of iterations applied during key derivation. Please refer to <i>PIM</i> &lt;https://veracrypt.io/en/Personal%20Iterations%20Multiplier%20(PIM).html&gt; for more detailed information.</p>
<p>If you need to disable VeraCrypt device support, use --disable-veracrypt option.</p>
<p>Activation with <b>tcryptOpen</b> is supported only for cipher chains using LRW or XTS encryption modes.</p>
<p>The <b>tcryptDump</b> command should work for all recognized TCRYPT devices and doesn’t require superuser privilege.</p>
<p>To map the system device (device with boot loader where the whole encrypted system resides), use --tcrypt-system option. Please read specific info in <b>cryptsetup-tcryptOpen</b>(8) --tcrypt-system option section as mapping system-encrypted device is tricky.</p>
<p>To use a hidden header (and map hidden device, if available), use --tcrypt-hidden option.</p>
<p>To explicitly use the backup (secondary) header, use --tcrypt-backup option.</p>
<p>There is no protection for a hidden volume if the outer volume is mounted. The reason is that if there were any protection, it would require some metadata describing what to protect in the outer volume, and the hidden volume would become detectable.</p> <h3>OPEN</h3>
<p><b>open --type tcrypt &lt;device&gt; &lt;name&gt;</b> <br/> tcryptOpen_ &lt;device&gt; &lt;name&gt; (<b>old syntax</b>)</p>
<p>Opens the TCRYPT (a TrueCrypt-compatible) &lt;device&gt; and sets up a mapping &lt;name&gt;. See <b>cryptsetup-open</b>(8).</p> <h3>DUMP</h3>
<p><b>tcryptDump &lt;device&gt;</b></p>
<p>Dump the header information of a TCRYPT device. See <b>cryptsetup-tcryptDump</b>(8).</p>
<p>See also <i>TrueCrypt</i> &lt;https://en.wikipedia.org/wiki/TrueCrypt&gt; and <i>VeraCrypt</i> &lt;https://en.wikipedia.org/wiki/VeraCrypt&gt; pages for more information.</p>
<p>Please note that cryptsetup does not use TrueCrypt or VeraCrypt code; please report all problems related to this compatibility extension to the cryptsetup project.</p> <h2>BITLK (WINDOWS BITLOCKER COMPATIBLE) EXTENSION</h2>
<p>Cryptsetup supports mapping of BitLocker and BitLocker to Go encrypted partitions using a native Linux kernel API. Header formatting and BITLK header changes are not supported; cryptsetup never changes the BITLK header on-device.</p>
<p>BITLK extension requires the kernel userspace crypto API to be available (for details, see the TCRYPT section).</p>
<p>Cryptsetup should recognize all BITLK header variants, except the legacy header used in Windows Vista systems and partially decrypted BitLocker devices. Activation of legacy devices encrypted in CBC mode requires at least a Linux kernel version 5.3, and for devices using the Elephant diffuser, kernel 5.6.</p>
<p>The <b>bitlkDump</b> command should work for all recognized BITLK devices and doesn’t require superuser privilege.</p>
<p>For unlocking with the <b>open</b>, a password, a recovery passphrase, or a startup key must be provided.</p>
<p>Additionally, unlocking using the volume key is supported. You must provide BitLocker Full Volume Encryption Key (FVEK) using the --volume-key-file option. The key must be decrypted and without the header (only 128/256/512 bits of key data depending on the used cipher and mode).</p>
<p>Other unlocking methods (TPM, SmartCard) are not supported.</p> <h3>OPEN</h3>
<p><b>open --type bitlk &lt;device&gt; &lt;name&gt;</b> <br/> bitlkOpen &lt;device&gt; &lt;name&gt; (<b>old syntax</b>)</p>
<p>Opens the BITLK (a BitLocker-compatible) &lt;device&gt; and sets up a mapping &lt;name&gt;. See <b>cryptsetup-open</b>(8).</p> <h3>DUMP</h3>
<p><b>bitlkDump &lt;device&gt;</b></p>
<p>Dump the header information of a BITLK device. See <b>cryptsetup-bitlkDump</b>(8).</p>
<p>Please note that cryptsetup does not use any Windows BitLocker code; please report all problems related to this compatibility extension to the cryptsetup project.</p> <h2>FVAULT2 (APPLE MACOS FILEVAULT2 COMPATIBLE) EXTENSION</h2>
<p>Cryptsetup supports the mapping of FileVault2 (FileVault2 full-disk encryption) by Apple for the macOS operating system using a native Linux kernel API.</p>
<p>Cryptsetup supports only FileVault2 based on Core Storage and HFS+ filesystem (introduced in MacOS X 10.7 Lion). It does NOT support the new version of FileVault based on the APFS filesystem used in recent macOS versions.</p>
<p>Header formatting and FVAULT2 header changes are not supported; cryptsetup never changes the FVAULT2 header on-device.</p>
<p>FVAULT2 extension requires the kernel userspace crypto API to be available (for details, see the TCRYPT section) and a kernel driver for the HFS+ (hfsplus) filesystem.</p>
<p>Cryptsetup should recognize the basic configuration for portable drives.</p>
<p>The <b>fvault2Dump</b> command should work for all recognized FVAULT2 devices and doesn’t require superuser privilege.</p>
<p>For unlocking with the <b>open</b>, a password must be provided. Other unlocking methods are not supported.</p> <h3>OPEN</h3>
<p><b>open --type fvault2 &lt;device&gt; &lt;name&gt;</b> <br/> fvault2Open &lt;device&gt; &lt;name&gt; (<b>old syntax</b>)</p>
<p>Opens the FVAULT2 (a FileVault2-compatible) &lt;device&gt; (usually the second partition on the device) and sets up a mapping &lt;name&gt;. See <b>cryptsetup-open</b>(8).</p> <h2>SED (SELF ENCRYPTING DRIVE) OPAL EXTENSION</h2>
<p>Cryptsetup supports using native hardware encryption on drives that provide an <b>OPAL</b> interface, both nested with <b>dm-crypt</b> and standalone. Passphrases, tokens and metadata are stored using the LUKS2 header format, and are thus compatible with any software or system that uses LUKS2 (e.g., tokens).</p>
<p>OPAL support requires at least kernel v6.4. Resizing devices is not supported.</p>
<p>The --hw-opal can be specified for OPAL + dm-crypt, and --hw-opal-only can be specified to use OPAL only, without a dm-crypt layer.</p>
<p>Opening, closing and enrolling tokens work the same way as with LUKS2 and dm-crypt. The new parameters are only necessary when formatting; the LUKS2 metadata will ensure the right setup is performed when opening or closing.</p>
<p>If no <b>subsystem</b> label is specified, it will be automatically set to <b>HW-OPAL</b> so that it is immediately apparent when a device uses OPAL.</p> <h3>FORMAT</h3>
<p><b>luksFormat --type luks2 --hw-opal &lt;device&gt; [&lt;key file&gt;]</b></p>
<p>Additionally specify --hw-opal-only instead of --hw-opal to avoid the dm-crypt layer. Other than the usual passphrase, an admin password will have to be specified when formatting the drive’s first partition, and will have to be re-supplied when formatting any other partition until a factory reset is performed.</p> <h3>ERASE</h3>
<p><b>erase &lt;device&gt;</b></p>
<p>Securely erase a partition or device. Requires admin password. Additionally specify --hw-opal-factory-reset for a FULL factory reset of the drive, using the drive’s <b>PSID</b> (typically printed on the label) instead of the admin password.</p>
<p>PSID must be entered without dashes, spaces or underscores.</p>
<p><b>WARNING</b>: A factory reset will cause ALL data on the device to be lost, regardless of the partition it is run on, if any, and regardless of any LUKS2 header backup.</p> <h2>MISCELLANEOUS ACTIONS</h2> <h3>REPAIR</h3>
<p><b>repair &lt;device&gt;</b></p>
<p>Tries to repair the device metadata if possible. Currently supported only for LUKS device type. See <b>cryptsetup-repair</b>(8).</p> <h3>BENCHMARK</h3>
<p><b>benchmark &lt;options&gt;</b></p>
<p>Benchmarks, ciphers and KDF (key derivation function). See <b>cryptsetup-benchmark</b>(8).</p> <h2>PLAIN MODE OR LUKS?</h2>
<p>Unless you understand the cryptographic background well, use LUKS. With plain mode, there are a number of possible user errors that massively decrease security. While LUKS cannot fix them all, it can lessen the impact for many of them.</p> <h2>WARNINGS</h2>
<p>A lot of good information on the risks of using encrypted storage, on handling problems and on security aspects can be found in the Cryptsetup FAQ. Read it. Nonetheless, some risks deserve to be mentioned here.</p>
<p><b>Backup:</b> Storage media die. Encryption has no influence on that. Backup is mandatory for encrypted data as well, if the data has any worth. See the Cryptsetup FAQ for advice on how to back up an encrypted volume.</p>
<p><b>Character encoding:</b> If you enter a passphrase with special symbols, the passphrase can change depending on character encoding. Keyboard settings can also be changed, which can make blind input hard or impossible. For example, switching from some ASCII 8-bit variant to UTF-8 can lead to a different binary encoding and hence a different passphrase seen by cryptsetup, even if what you see on the terminal is exactly the same. It is therefore highly recommended to select passphrase characters only from 7-bit ASCII, as the encoding for 7-bit ASCII stays the same for all ASCII variants and UTF-8.</p>
<p><b>LUKS header:</b> If the header of a LUKS volume gets damaged, all data is permanently lost unless you have a header backup. If a keyslot is damaged, it can only be restored from a header backup or if another active keyslot with a known passphrase is undamaged. This risk is the result of a trade-off between security and safety, as LUKS is designed for fast and secure wiping by just overwriting the header and keyslot area.</p>
<p><b>Previously used partitions:</b> If a partition was previously used, it is a very good idea to wipe filesystem signatures, data, etc., before creating a LUKS or plain dm-crypt container. For a quick removal of filesystem signatures, use <b><a href="/docs/linux/man/8-wipefs/">wipefs</a></b>(8) with the --all option. Note that it does not remove data; it only invalidates known format signatures. For a full wipe, overwrite the whole partition before creating a container. If you do not know how to do that, the cryptsetup FAQ describes several options.</p> <h2>EXAMPLES</h2>
<p>Example 1: Create LUKS 2 container on block device /dev/sdX.</p>
<p>sudo cryptsetup --type luks2 luksFormat /dev/sdX</p>
<p>Example 2: Add an additional passphrase to keyslot 5.</p>
<p>sudo cryptsetup luksAddKey --key-slot 5 /dev/sdX</p>
<p>Example 3: Create LUKS header backup and save it to a file.</p>
<p>sudo cryptsetup luksHeaderBackup /dev/sdX --header-backup-file /var/tmp/NameOfBackupFile</p>
<p>Example 4: Open LUKS container on /dev/sdX and map it to sdX_crypt.</p>
<p>sudo cryptsetup open /dev/sdX sdX_crypt</p>
<p><b>WARNING: The command in example 5 will erase all keyslots.</b></p>
<p>You cannot use your LUKS container afterward anymore unless you have a backup to restore.</p>
<p>Example 5: Erase all keyslots on /dev/sdX.</p>
<p>sudo cryptsetup erase /dev/sdX</p>
<p>Example 6: Restore LUKS header from backup file.</p>
<p>sudo cryptsetup luksHeaderRestore /dev/sdX --header-backup-file /var/tmp/NameOfBackupFile</p> <h2>RETURN CODES</h2>
<p>Cryptsetup returns <b>0</b> on success and a non-zero value on error.</p>
<p>Error codes are: <b>1</b> wrong parameters, <b>2</b> no permission (bad passphrase), <b>3</b> out of memory, <b>4</b> wrong device specified, <b>5</b> device already exists or device is busy.</p> <h2>NOTES</h2> <h3>Passphrase processing for PLAIN mode</h3>
<p>Note that no iterated hashing or salting is done in plain mode. If hashing is done, it is a single direct hash. This means that low-entropy passphrases are easy to attack in plain mode.</p>
<p><b>From a terminal</b>: The passphrase is read until the first newline, i.e., '\n'. The input without the newline character is processed with the default hash or the hash specified with --hash. The hash result will be truncated to the key size of the used cipher, or the size specified with -s.</p>
<p><b>From stdin</b>: Reading will continue until a newline (or until the maximum input size is reached), with the trailing newline stripped. The maximum input size is defined by the same compiled-in default as the maximum key file size and can be overwritten using the --keyfile-size option.</p>
<p>The data read will be hashed with the default hash or the hash specified with --hash. The hash result will be truncated to the key size of the used cipher, or the size specified with -s.</p>
<p>Note that if --key-file=- is used for reading the key from stdin, trailing newlines are not stripped from the input.</p>
<p>If &quot;plain&quot; is used as an argument to --hash, the input data will not be hashed. Instead, it will be zero-padded (if shorter than the key size) or truncated (if longer than the key size) and used directly as the binary key. This is useful for directly specifying a binary key. No warning will be given if the amount of data read from stdin is less than the key size.</p>
<p><b>From a key file</b>: It will be truncated to the key size of the used cipher or the size given by -s and directly used as a binary key.</p>
<p>The --hash argument is being ignored. The --hash option is usable only for stdin input in plain mode.</p>
<p>If the key file is shorter than the key, cryptsetup will quit with an error. The maximum input size is defined by the same compiled-in default as the maximum key file size and can be overwritten using the --keyfile-size option.</p> <h3>Passphrase processing for LUKS</h3>
<p><b>From a terminal</b>: The passphrase is read until the first newline and then processed by PBKDF2 without the newline character.</p>
<p><b>From stdin</b>: LUKS will read passphrases from stdin up to the first newline character or the compiled-in maximum key file length. If --keyfile-size is given, it is ignored.</p>
<p><b>From key file</b>: The complete keyfile is read up to the compiled-in maximum size. Newline characters do not terminate the input. The --keyfile-size option can be used to limit what is read.</p>
<p>LUKS uses <b>Password-Based Key Derivation Function</b> (PBKDF) to protect against brute-force attacks and to give some protection to low-entropy passphrases (see cryptsetup FAQ). LUKS1 supports the PBKDF2 algorithm only, while LUKS2 also supports memory-hard Argon2. PBKDFs are configured with costs: how long the iteration should run (CPU cost or iteration count), how much memory is used (memory cost), and how many parallel processes are used (parallel cost). PBKDF2 supports only iteration count. Cryptsetup uses PBKDF benchmarking to calculate optimal costs based on the computer where the new passphrase is being initialized. If needed, these costs can also be overwritten. Note that there are some hardcoded limits, for details see <b>MINIMAL AND MAXIMAL PBKDF COSTS</b> section in --pbkdf option description.</p>
<p>Whenever a passphrase is added to a LUKS header (luksAddKey, luksFormat), the user may specify how much time the passphrase processing should consume. The time is used to determine the iteration count for PBKDF2, and higher times will offer better protection for low-entropy passphrases, but the open command will take longer to complete. For passphrases that have entropy higher than the used key length, higher iteration times will not increase security.</p>
<p>The default setting of one or two seconds is sufficient for most practical cases. The only exception is a low-entropy passphrase used on a device with a slow CPU, as this will result in a low iteration count. On a slow device, it may be advisable to increase the iteration time using the --iter-time option to obtain a higher iteration count. This does slow down all later luksOpen operations accordingly.</p> <h3>Incoherent behavior for invalid passphrases/keys</h3>
<p>LUKS checks for a valid passphrase when a keyslot is decrypted.</p>
<p>The behavior of plain dm-crypt is different. It will always unlock the device with the passphrase given. If the given passphrase is wrong, the device mapped by plain dm-crypt will use the wrong encryption key, and the data will be unreadable.</p> <h3>Supported ciphers, modes, hashes and key sizes</h3>
<p>The available combinations of ciphers, modes, hashes and key sizes depend on kernel support. See /proc/crypto for a list of available options. You might need to load additional kernel crypto modules to get more options.</p>
<p>Cryptsetup processes many operations outside of the kernel, so the configured cryptographic library must also support selected algorithms. Some algorithms may be missing as cryptsetup can be compiled with various cryptographic backends (libraries).</p> <h3>Notes on passphrases</h3>
<p>Mathematics can’t be bribed. Make sure you keep your passphrases safe. There are a few nice tricks for constructing a fallback when suddenly, out of the blue, your brain refuses to cooperate. These fallbacks need LUKS, as it’s only possible with LUKS to have multiple passphrases. Still, if your attacker model does not prevent it, storing your passphrase in a sealed envelope somewhere may be a good idea as well.</p> <h3>Notes on Random Number Generators</h3>
<p>Random Number Generators (RNGs) used in cryptsetup are always the kernel RNGs without any modifications or additions to the data stream produced.</p>
<p>There are two types of randomness that cryptsetup/LUKS needs. One type is used for salts, the AF splitter and for wiping deleted keyslots. The second type is used for the volume key.</p>
<p>With recent kernels (Linux kernel 5.6), you do not need to worry about selecting RNG (/dev/random or /dev/urandom). In a low-entropy situation (embedded system), initialization of the kernel RNG can take a very long time, but this happens before cryptsetup can even be started. Use <i>cryptsetup --help</i> to show the compiled-in default random number generator. See <b><a href="/docs/linux/man/4-urandom/">urandom</a></b>(4) for more information.</p> <h3>Authenticated disk encryption (EXPERIMENTAL)</h3>
<p>Normal disk encryption modes are length-preserving (the plaintext sector is the same size as a ciphertext sector) and can provide only confidentiality protection, not cryptographically sound data integrity protection.</p>
<p>Authenticated modes require additional space per-sector for the authentication tag and use Authenticated Encryption with Additional Data (AEAD) algorithms.</p>
<p>If you configure a LUKS2 device with data integrity protection, there will be an underlying dm-integrity device, which provides additional per-sector metadata space and data journal protection to ensure atomicity of data and metadata updates. Because there must be additional space for metadata and journal, the available space for the device will be smaller than for length-preserving modes.</p>
<p>The dm-crypt device then resides on top of such a dm-integrity device. All activation and deactivation of this device stack is performed by cryptsetup; there is no difference in using <b>luksOpen</b> for integrity-protected devices. If you want to format a LUKS2 device with data integrity protection, use --integrity option (see <b>cryptsetup-luksFormat</b>(8)).</p>
<p>Albeit Linux kernel 5.7 added TRIM support for standalone dm-integrity devices, <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) can’t offer support for discards (TRIM) in authenticated encryption mode, because the underlying dm-crypt kernel module does not support this functionality when dm-integrity is used as auth tag space allocator (see --allow-discards in <b>cryptsetup-open</b>(8)).</p>
<p>Some integrity modes require two independent keys (a key for encryption and authentication). Both these keys are stored in one LUKS keyslot.</p>
<p>Support for authenticated modes is experimental, and only some modes are available now. Note that very few authenticated encryption algorithms are suitable for disk encryption. You also cannot use CRC32 or other non-cryptographic checksums (other than the special integrity mode &quot;none&quot;). If, for some reason, you want to have integrity control without using authentication mode, then you should separately configure dm-integrity independently of LUKS2.</p> <h3>Notes on loopback device use</h3>
<p>Cryptsetup is usually used directly on a block device (disk partition or LVM volume). However, if the device argument is a file, cryptsetup tries to allocate a loopback device and map it into this file. Of course, you can always map a file to a loop device manually. See the cryptsetup FAQ for an example.</p>
<p>When device mapping is active, you can see the loop backing file in the status command output. Also see <a href="/docs/linux/man/8-losetup/">losetup</a>(8).</p> <h3>LUKS2 header locking</h3>
<p>The LUKS2 on-disk metadata is updated in several steps, and to achieve a proper atomic update, there is a locking mechanism. For an image in a file, the code uses the <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) system call. For a block device, lock is performed over a special file stored in a locking directory (by default <b>/run/cryptsetup</b>). The locking directory should be created with the proper security context by the distribution during the boot-up phase. Only LUKS2 uses locks; other formats do not use this mechanism.</p> <h3>LUKS on-disk format specification</h3>
<p>For LUKS on-disk metadata specification, see <i>LUKS1</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/Specification&gt; and <i>LUKS2</i> &lt;https://gitlab.com/cryptsetup/LUKS2-docs&gt;.</p> <h2>AUTHORS</h2>
<p>Cryptsetup was originally written by <i>Jana Saout</i> &lt;jana@saout.de&gt;. The LUKS extensions and original man page were written by <i>Clemens Fruhwirth</i> &lt;clemens@endorphin.org&gt;. Man page extensions by <i>Milan Broz</i> &lt;gmazyland@gmail.com&gt;. Man page rewrite and extension by <i>Arno Wagner</i> &lt;arno@wagner.name&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
