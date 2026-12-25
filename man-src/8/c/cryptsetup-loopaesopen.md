---
title: "cryptsetup-loopaesOpen(8)"
name: "cryptsetup-loopaesopen"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup-loopaesopen/"
description: "cryptsetup-open, cryptsetup-create, cryptsetup-plainOpen, cryptsetup-luksOpen, cryptsetup-loopaesOpen, cryptsetup-tcryptOpen, cryptsetup-bitlkOpen, cryptsetup-fvault2Open – open an encrypted device and create a mapping with a specified name"
---

<p>cryptsetup-open, cryptsetup-create, cryptsetup-plainOpen, cryptsetup-luksOpen, cryptsetup-loopaesOpen, cryptsetup-tcryptOpen, cryptsetup-bitlkOpen, cryptsetup-fvault2Open – open an encrypted device and create a mapping with a specified name</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup open --type &lt;device_type&gt;
    [&lt;options&gt;] &lt;device&gt; &lt;name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Opens (creates a mapping with) &lt;name&gt; backed by device &lt;device&gt;.</p>
<p>Device type can be <i>plain</i>, <i>luks</i> (default), <i>luks1</i>, <i>luks2</i>, <i>loopaes</i> or <i>tcrypt</i>.</p>
<p>For backward compatibility, there are <b>open</b> command aliases:</p>
<p><b>create</b> (argument-order &lt;name&gt; &lt;device&gt;): open --type plain <br/> <b>plainOpen</b>: open --type plain <br/> <b>luksOpen</b>: open --type luks <br/> <b>loopaesOpen</b>: open --type loopaes <br/> <b>tcryptOpen</b>: open --type tcrypt <br/> <b>bitlkOpen</b>: open --type bitlk</p>
<p><b>&lt;options&gt;</b> are type-specific and are described below for individual device types. For <b>create</b>, the order of the &lt;name&gt; and &lt;device&gt; options is inverted for historical reasons; all other aliases use the standard <b>&lt;device&gt; &lt;name&gt;</b> order.</p> <h3>PLAIN</h3>
<p><b>open --type plain &lt;device&gt; &lt;name&gt;</b> --cipher &lt;spec&gt; --key-size &lt;bits&gt; --hash &lt;alg&gt; <br/> plainOpen &lt;device&gt; &lt;name&gt; (old syntax) <br/> create &lt;name&gt; &lt;device&gt; (OBSOLETE syntax)</p>
<p>Opens (creates a mapping with) &lt;name&gt; backed by device &lt;device&gt;.</p>
<p>You should always specify options --cipher, --key-size and (if no keyfile or keyring is used) then also --hash to avoid incompatibility, as default values can differ in older cryptsetup versions.</p>
<p>The plain format also allows retrieving a volume key from a kernel keyring specified by --volume-key-keyring. The key in the kernel keyring must be configured before issuing cryptsetup commands, as cryptsetup does not upload any keys to the keyring in plain mode. For subsequent commands (like resize), the user must ensure that the key in the keyring is unchanged. Otherwise, reloading the key can cause data corruption after an unexpected key change.</p>
<p><b>&lt;options&gt;</b> can be [--hash, --cipher, --sector-size, --key-file, --keyfile-size, --keyfile-offset, --key-size, --offset, --skip, --device-size, --size, --readonly, --shared, --allow-discards, --refresh, --timeout, --verify-passphrase, --iv-large-sectors, --volume-key-keyring].</p>
<p><b>EXAMPLES:</b></p>
<p>To map the encrypted device /dev/sda10 to the decrypted device /dev/mapper/e1, you can use:</p>
<p><b>cryptsetup open --type plain --cipher aes-cbc-essiv:sha256 --key-size 256 --hash sha256 /dev/sda10 e1</b></p>
<p>The decrypted device can then be used as a normal block device to mount a filesystem.</p>
<p>To map a device with a volume key in the preconfigured trusted or encrypted keyring, you need to specify the keyring with the key and remove the hash specification, for example, to use <b>%trusted:mykey</b>:</p>
<p><b>cryptsetup open --type plain /dev/sda10 e1 --volume-key-keyring=%trusted:mykey --cipher aes-xts-plain64 --key-size 256</b></p>
<p>Note that the key size must match the preconfigured key in the keyring.</p> <h3>LUKS</h3>
<p><b>open &lt;device&gt; &lt;name&gt;</b> <br/> open --type &lt;luks1|luks2&gt; &lt;device&gt; &lt;name&gt; (explicit version request) <br/> luksOpen &lt;device&gt; &lt;name&gt; (old syntax)</p>
<p>Opens the LUKS device &lt;device&gt; and sets up a mapping &lt;name&gt; after successful verification of the supplied passphrase.</p>
<p>First, the passphrase is searched in LUKS2 tokens unprotected by PIN. If such a token does not exist (or fails to unlock keyslot) and the passphrase is not supplied via --key-file, the command prompts for passphrase interactively.</p>
<p>If there is a valid LUKS2 token but it requires a PIN to unlock the assigned keyslot, it is not used unless one of the following options is added: --token-only, --token-type where type matches the desired PIN-protected token or --token-id with id matching the PIN-protected token.</p>
<p><b>&lt;options&gt;</b> can be [--key-file, --keyfile-offset, --keyfile-size, --readonly, --test-passphrase, --allow-discards, --header, --key-slot, --volume-key-file, --token-id, --token-only, --token-type, --disable-external-tokens, --disable-keyring, --disable-locks, --type, --refresh, --serialize-memory-hard-pbkdf, --unbound, --tries, --timeout, --verify-passphrase, --persistent, --volume-key-keyring, --link-vk-to-keyring, --external-tokens-path].</p> <h3>loopAES</h3>
<p><b>open --type loopaes &lt;device&gt; &lt;name&gt; --key-file &lt;keyfile&gt;</b> <br/> loopaesOpen &lt;device&gt; &lt;name&gt; --key-file &lt;keyfile&gt; (old syntax)</p>
<p>Opens the loop-AES &lt;device&gt; and sets up a mapping &lt;name&gt;.</p>
<p>If the key file is encrypted with GnuPG, then you have to use --key-file=- and decrypt it before use, e.g., like this: <b>gpg --decrypt &lt;keyfile&gt; | cryptsetup loopaesOpen --key-file=- &lt;device&gt; &lt;name&gt;</b>.</p>
<p>The loop-AES extension cannot use the direct input of the key file on the real terminal because the keys are separated by end-of-line, and only part of the multi-key file would be read. If you need it in script, just use the pipe redirection: <b>echo $keyfile | cryptsetup loopaesOpen --key-file=- &lt;device&gt; &lt;name&gt;</b>.</p>
<p>Use --keyfile-size to specify the proper key length if needed.</p>
<p>Use --offset to specify device offset. Note that the units need to be specified in terms of 512-byte sectors.</p>
<p>Use --skip to specify the IV offset. If the original device used an offset but did not use it in IV sector calculations, you must explicitly use --skip 0 in addition to the offset parameter.</p>
<p>Use --hash to override the default hash function for passphrase hashing (otherwise it is detected according to key size).</p>
<p><b>&lt;options&gt;</b> can be [--cipher, --key-file, --keyfile-size, --keyfile-offset, --key-size, --offset, --skip, --hash, --readonly, --allow-discards, --refresh].</p> <h3>TrueCrypt and VeraCrypt</h3>
<p><b>open --type tcrypt &lt;device&gt; &lt;name&gt;</b> <br/> tcryptOpen &lt;device&gt; &lt;name&gt; (old syntax)</p>
<p>Opens the TCRYPT (TrueCrypt and VeraCrypt compatible) &lt;device&gt; and sets up a mapping &lt;name&gt;.</p>
<p>The --key-file option allows a combination of file content with the passphrase The --key-file option can be repeated. Note that using keyfiles differs from LUKS keyfile logic.</p>
<p>If --cipher or --hash options are used, only cipher chains or PBKDF2 variants with the specified hash algorithms are checked. This could speed up unlocking the device (but also reveals some information about the container).</p>
<p>If you use --header in combination with hidden or system options, the header file must contain specific headers in the same positions as the original encrypted container.</p>
<p>Option --allow-discards cannot be combined with option --tcrypt-hidden. For normal mapping, it can cause the destruction of hidden volume (hidden volume appears as unused space for outer volume, so this space can be discarded).</p>
<p><b>&lt;options&gt;</b> can be [--key-file, --tcrypt-hidden, --tcrypt-system, --tcrypt-backup, --readonly, --test-passphrase, --allow-discards, --veracrypt (ignored), --disable-veracrypt, --veracrypt-pim, --veracrypt-query-pim, --header, --cipher, --hash, --tries, --timeout, --verify-passphrase].</p> <h3>BitLocker</h3>
<p><b>open --type bitlk &lt;device&gt; &lt;name&gt;</b> <br/> bitlkOpen &lt;device&gt; &lt;name&gt; (old syntax)</p>
<p>Opens the BITLK (a BitLocker compatible) &lt;device&gt; and sets up a mapping &lt;name&gt;.</p>
<p>Note that --test-passphrase doesn’t work with --volume-key-file because we cannot check whether the provided volume key is correct for this device. When using --volume-key-file, the device will be opened even if the provided key is incorrect.</p>
<p><b>&lt;options&gt;</b> can be [--key-file, --keyfile-offset, --keyfile-size, --key-size, --readonly, --test-passphrase, --allow-discards --volume-key-file, --tries, --timeout, --verify-passphrase].</p> <h3>FileVault2</h3>
<p><b>open --type fvault2 &lt;device&gt; &lt;name&gt;</b> <br/> fvault2Open &lt;device&gt; &lt;name&gt; (old syntax)</p>
<p>Opens the FVAULT2 (a FileVault2 compatible) &lt;device&gt; and sets up a mapping &lt;name&gt;.</p>
<p><b>&lt;options&gt;</b> can be [--key-file, --keyfile-offset, --keyfile-size, --key-size, --readonly, --test-passphrase, --allow-discards --volume-key-file, --tries, --timeout, --verify-passphrase].</p> <h2>OPTIONS</h2>
<p><b>--allow-discards</b></p>
<p>Allow the use of discard (TRIM) requests for the device. This is also not supported for LUKS2 devices with data integrity protection.</p><p><b>WARNING:</b> This command can have a negative security impact because it can make filesystem-level operations visible on the physical device. For example, information leaking filesystem type, used space, etc., may be extractable from the physical device if the discarded blocks can be located later. If in doubt, do not use it.</p>
<p>A kernel version of 3.1 or later is needed. For earlier kernels, this option is ignored.</p> <p><b>--batch-mode</b>, <b>-q</b></p>
<p>Suppresses all confirmation questions. Use with care!</p><p>If the --verify-passphrase option is not specified, this option also switches off the passphrase verification.</p> <p><b>--cipher</b>, <b>-c</b> <i>&lt;cipher-spec&gt;</i></p>
<p>Set the cipher specification string for the <i>plain</i> device type.</p><p>For the <i>tcrypt</i> device type, it restricts checked cipher chains when looking for the header.</p>
<p><i>cryptsetup --help</i> shows the compiled-in defaults.</p>
<p>If a hash is part of the cipher specification, then it is used as part of the IV generation. For example, ESSIV needs a hash function, while &quot;plain64&quot; does not and hence none is specified.</p>
<p>For XTS mode, you can optionally set a key size of 512 bits with the -s option. Key size for XTS mode is twice that for other modes for the same security level.</p> <p><b>--debug</b> or <b>--debug-json</b></p>
<p>Run in debug mode with full diagnostic logs. Debug output lines are always prefixed by <b>#</b>.</p><p>If --debug-json is used, additional LUKS2 JSON data structures are printed.</p> <p><b>--device-size</b> <i>size[units]</i></p>
<p>Instead of the real device size, use the specified value. Usable only with <i>plain</i> device type.</p><p>If no unit suffix is specified, the size is in bytes.</p>
<p>Unit suffix can be S for 512 byte sectors, K/M/G/T (or KiB, MiB, GiB, TiB) for units with 1024 base or KB/MB/GB/TB for 1000 base (SI scale).</p> <p><b>--disable-external-tokens</b></p>
<p>Disable loading of plugins for external LUKS2 tokens.</p>
<p><b>--disable-keyring</b></p>
<p>Do not load the volume key in the kernel keyring; store it directly in the dm-crypt target instead. This option is supported only for the LUKS2 type.</p>
<p><b>--disable-locks</b></p>
<p>Disable lock protection for metadata on disk. This option is valid only for LUKS2 and is ignored for other formats.</p><p><b>WARNING:</b> Do not use this option unless you run cryptsetup in a restricted environment where locking is impossible to perform (where /run directory cannot be used).</p> <p><b>--disable-veracrypt</b></p>
<p>This option can be used to disable VeraCrypt compatible mode (only TrueCrypt devices are recognized). See the <i>TCRYPT</i> section in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) for more info.</p>
<p><b>--external-tokens-path</b> <i>&lt;absolute path&gt;</i></p>
<p>Override the system directory path where cryptsetup searches for external token handlers (or token plugins). It must be an absolute path (starting with '/' character).</p>
<p><b>--hash</b>, <b>-h</b> <i>&lt;hash-spec&gt;</i></p>
<p>Specifies the passphrase hash. Applies to <i>plain</i> and <i>loopaes</i> device types only.</p><p>For the <i>tcrypt</i> device type, it restricts the checked PBKDF2 variants when looking for the header.</p> <p><b>--header</b> <i>&lt;device or file storing the LUKS header&gt;</i></p>
<p>Specify a detached (separated) metadata device or file where the header is stored.</p><p><b>WARNING:</b> There is no check whether the ciphertext device specified actually belongs to the header given. In fact, you can specify an arbitrary device as the ciphertext device with the --header option. Use with care.</p> <p><b>--help</b>, <b>-?</b></p>
<p>Show help text and default parameters.</p>
<p><b>--iv-large-sectors</b></p>
<p>Count Initialization Vector (IV) in larger sector size (if set) instead of 512-byte sectors. This option can be used only with the <i>plain</i> device type.</p><p>This option does not have any performance or security impact; use it only for accessing incompatible existing disk images from other systems that require this option.</p> <p><b>--key-description</b> <i>text</i></p>
<p>Set the key description in the keyring that will be used for passphrase retrieval.</p>
<p><b>--key-file</b>, <b>-d</b> <i>file</i></p>
<p>Read the passphrase from the file.</p><p>If the name given is &quot;-&quot;, then the passphrase will be read from stdin. In this case, reading will not stop at newline characters.</p>
<p>With <i>plain</i> device type, the passphrase obtained via --key-file option is passed directly in dm-crypt. Unlike the interactive mode (stdin), where the digest of the passphrase is passed in dm-crypt instead.</p>
<p>See section <i>NOTES ON PASSPHRASE PROCESSING</i> in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) for more information.</p> <p><b>--keyfile-offset</b> <i>value</i></p>
<p>Skip <i>value</i> bytes at the beginning of the key file.</p>
<p><b>--keyfile-size</b>, <b>-l</b> <i>value</i></p>
<p>Read a maximum of <i>value</i> bytes from the key file. The default is to read the whole file up to the compiled-in maximum that can be queried with --help. Supplying more data than the compiled-in maximum aborts the operation.</p><p>This option is useful to cut trailing newlines, for example. If --keyfile-offset is also given, the size count starts after the offset.</p> <p><b>--key-size</b>, <b>-s</b> <i>bits</i></p>
<p>Sets key size in <i>bits</i>. The argument has to be a multiple of 8. The possible key sizes are limited by the cipher and mode used.</p><p>See /proc/crypto for more information. Note that the key size in /proc/crypto is stated in bytes.</p>
<p>This option can be used for <i>plain</i> and <i>luks</i> devices. For LUKS2 devices in reencryption, you may use the parameter twice to specify both old and new volume key sizes. Each --key-size option corresponds to the respective --volume-key-file parameter (also allowed to be used up to two times).</p> <p><b>--key-slot</b>, <b>-S</b> <i>&lt;0-N&gt;</i></p>
<p>This option selects a specific keyslot to compare the passphrase against. If the given passphrase would only matches a different keyslot, the operation fails.</p><p>The maximum number of keyslots depends on the LUKS version. LUKS1 can have up to 8 keyslots. LUKS2 can have up to 32 keyslots based on keyslot area size and key size, but a valid keyslot ID can always be between 0 and 31 for LUKS2.</p> <p><b>--link-vk-to-keyring</b> <i>&lt;keyring description&gt;::&lt;key description&gt;</i></p>
<p>Link the volume key in a keyring with the specified key name. The volume key is linked only if the requested action is successfully finished (with --test-passphrase, the verified volume key is linked in a keyring without taking further action).</p><p>The <i>&lt;keyring description&gt;</i> string has to contain the existing kernel keyring description. The keyring name may be optionally prefixed with &quot;%:&quot; or &quot;%keyring:&quot; type descriptions. Or, the keyring may also be specified directly by numeric key id. Also, special keyring notations starting with &quot;@&quot; may be used to select existing predefined kernel keyrings.</p>
<p>The string &quot;::&quot; is a delimiter used to separate the keyring description and key description.</p>
<p><i>&lt;key description&gt;</i> part describes key type and key name of volume key linked in the keyring described in <i>&lt;keyring description&gt;</i>. The type may be specified by adding a &quot;%&lt;type_name&gt;:&quot; prefix in front of the key name. If the type is missing, the default <i>user</i> type is applied. If the key of the same name and type already exists (already linked in the keyring), it will get replaced in the process.</p>
<p>See also the <b>KEY IDENTIFIERS</b> section of <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1).</p> <p><b>--offset</b>, <b>-o</b> <i>&lt;number of 512 byte sectors&gt;</i></p>
<p>Start offset in the backend device in 512-byte sectors. This option is only relevant with plain or loopaes device types.</p>
<p><b>--perf-high_priority</b></p>
<p>Set dm-crypt workqueues and the writer thread to high priority. This improves throughput and latency of dm-crypt while degrading the general responsiveness of the system.</p><p>This option is available only for low-level dm-crypt performance tuning, use only if you need a change to the default dm-crypt behaviour. Needs kernel 6.10 or later.</p> <p><b>--perf-no_read_workqueue</b>, <b>--perf-no_write_workqueue</b></p>
<p>Bypass dm-crypt internal workqueue and process read or write requests synchronously.</p><p>These options are available only for low-level dm-crypt performance tuning, use only if you need a change to the default dm-crypt behaviour. Needs kernel 5.9 or later.</p> <p><b>--perf-same_cpu_crypt</b></p>
<p>Perform encryption using the same CPU on which that IO was submitted. The default is to use an unbound workqueue so that encryption work is automatically balanced between available CPUs.</p><p>This option is available only for low-level dm-crypt performance tuning, use only if you need a change to the default dm-crypt behaviour.</p> <p><b>--perf-submit_from_crypt_cpus</b></p>
<p>Disable offloading writes to a separate thread after encryption. There are some situations where offloading write bios from the encryption threads to a single thread degrades performance significantly. The default is to offload write bios to the same thread.</p><p>This option is available only for low-level dm-crypt performance tuning, use only if you need a change to the default dm-crypt behaviour.</p> <p><b>--persistent</b></p>
<p>If used with LUKS2 devices and activation commands like <i>open</i> or <i>refresh</i>, the specified activation flags are persistently written into metadata and used next time automatically, even for normal activation. (No need to use cryptab or other system configuration files.)</p><p>If you need to remove a persistent flag, use --persistent without the flag you want to remove (e.g., to disable the persistently stored discard flag, use --persistent without --allow-discards).</p>
<p>Only --allow-discards, --perf-same_cpu_crypt, --perf-submit_from_crypt_cpus, --perf-no_read_workqueue, --perf-no_write_workqueue and --integrity-no-journal can be stored persistently.</p> <p><b>--readonly</b>, <b>-r</b></p>
<p>Set up a read-only mapping.</p>
<p><b>--refresh</b></p>
<p>Refreshes an active device with a new set of parameters. See <b><a href="/docs/linux/man/8-cryptsetup-refresh/">cryptsetup-refresh</a></b>(8) for more details.</p>
<p><b>--sector-size</b> <i>bytes</i></p>
<p>Set encryption sector size for use with <i>plain</i> device type. It must be a power of two and in the 512 - 4096 bytes range. The default encryption sector size is 512 bytes.</p><p>Increasing sector size from 512 to 4096 bytes can provide better performance on most modern storage devices and with some hardware encryption accelerators.</p>
<p>Note that using a sector size larger than the underlying storage device’s physical sector size may result in data corruption during unexpected power failures. A power failure during write operations may result in only partial completion of the encryption sector write, leaving encrypted data in an inconsistent state that cannot be properly decrypted.</p> <p><b>--serialize-memory-hard-pbkdf</b></p>
<p>Use a global lock to serialize unlocking of keyslots using memory-hard PBKDF.</p><p>This is a workaround for a specific situation when multiple devices are activated in parallel, and the system, instead of reporting out of memory, starts unconditionally stop processes using the out-of-memory killer.</p>
<p><b>DO NOT USE</b> this switch until you are implementing the boot environment with parallel devices activation!</p> <p><b>--shared</b></p>
<p>Creates an additional mapping for one common ciphertext device. Arbitrary mappings are supported. This option is only relevant for the <i>plain</i> device type. Use --offset, --size and --skip to specify the mapped area.</p>
<p><b>--size</b>, <b>-b</b> <i>&lt;number of 512 byte sectors&gt;</i></p>
<p>Set the size of the device in sectors of 512 bytes. Usable only with <i>plain</i> device type.</p>
<p><b>--skip</b>, <b>-p</b> <i>&lt;number of 512 byte sectors&gt;</i></p>
<p>Start offset used in IV calculation in 512-byte sectors (how many sectors of the encrypted data to skip at the beginning). This option is only relevant with plain or loopaes device types.</p><p>Hence, if --offset <i>n</i>, and --skip <i>s</i>, sector <i>n</i> (the first sector of the encrypted device) will get a sector number of <i>s</i> for the IV calculation.</p> <p><b>--tcrypt-backup</b>, <b>--tcrypt-hidden</b>, <b>--tcrypt-system</b></p>
<p>Specify which TrueCrypt on-disk header will be used to open the device. See the <i>TCRYPT</i> section in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) for more info.</p><p>Using a system-encrypted device with the --tcrypt-system option requires specific settings to work as expected.</p>
<p>TrueCrypt/VeraCrypt supports full system encryption (only a partition table is not encrypted) or system partition encryption (only a system partition is encrypted). The metadata header then contains the offset and size of the encrypted area. Cryptsetup needs to know the specific partition offset to calculate encryption parameters. To properly map a partition, you must specify a real partition device so cryptsetup can calculate this offset.</p>
<p>While you can use a full device as a parameter (/dev/sdb), always prefer to specify the partition you want to map (/dev/sdb1), as only the system partition mode can be detected this way.</p>
<p>For mapping images (stored in a file), you can use the additional --header option with the real partition device. If the --header is used (and it is different from the data image), cryptsetup expects that the data image contains a snapshot of the data partition only.</p>
<p>If --header is not used (or points to the same image), cryptsetup expects that the image contains a full disk (including the partition table). This can map a full encrypted area that is not directly mountable as a filesystem. Please prefer creating a loop device with partitions (<b>losetup -P</b>, see <b><a href="/docs/linux/man/8-losetup/">losetup</a></b>(8) man page) and use a real partition (/dev/loopXp1) as the device parameter.</p> <p><b>--test-passphrase</b></p>
<p>Do not activate the device, just verify the passphrase. The device mapping name is not mandatory if this option is used.</p>
<p><b>--timeout</b>, <b>-t</b> <i>seconds</i></p>
<p>The number of seconds to wait before a timeout on passphrase input via terminal. It is relevant every time a passphrase is asked. It has no effect if used in conjunction with --key-file.</p><p>This option is useful when the system should not stall if the user does not input a passphrase, e.g., during boot. The default is a value of 0 seconds, which means to wait forever.</p> <p><b>--token-id</b></p>
<p>Specify what token to use and allow the token PIN prompt to take precedence over the interactive keyslot passphrase prompt. If omitted, all available tokens (not protected by PIN) will be checked before proceeding further with the passphrase prompt.</p>
<p><b>--token-only</b></p>
<p>Do not proceed further with the action if the token-based keyslot unlock failed. Without the option, the action asks for a passphrase to proceed further.</p><p>It allows LUKS2 tokens protected by PIN to take precedence over the interactive keyslot passphrase prompt.</p> <p><b>--token-type</b> <i>type</i></p>
<p>Restrict tokens eligible for operation to a specific token <i>type</i>. Mostly useful when no --token-id is specified.</p><p>It allows LUKS2 <i>type</i> tokens protected by PIN to take precedence over the interactive keyslot passphrase prompt.</p> <p><b>--tries</b>, <b>-T</b></p>
<p>How often the input of the passphrase shall be retried. The default is 3 tries.</p>
<p><b>--type</b> <i>type</i></p>
<p>Specifies required device type, for more info, read the <i>BASIC ACTIONS</i> section in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8).</p>
<p><b>--unbound</b></p>
<p>Allowed only together with --test-passphrase parameter, it allows one to test the passphrase for an unbound LUKS2 keyslot. Otherwise, an unbound keyslot passphrase can be tested only when a specific keyslot is selected via --key-slot parameter.</p>
<p><b>--usage</b></p>
<p>Show short option help.</p>
<p><b>--veracrypt</b></p>
<p>This option is ignored as VeraCrypt compatible mode is supported by default.</p>
<p><b>--veracrypt-pim</b>, <b>--veracrypt-query-pim</b></p>
<p>Use a custom Personal Iteration Multiplier (PIM) for the VeraCrypt device. See the <i>TCRYPT</i> section in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) for more info.</p>
<p><b>--verify-passphrase</b>, <b>-y</b></p>
<p>When interactively asking for a passphrase, ask for it twice and complain if both inputs do not match. Advised when creating a <i>plain</i> type mapping for the first time. Ignored on input from file or stdin.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show the program version.</p>
<p><b>--volume-key-file</b> <i>file</i>, --master-key-file file (OBSOLETE alias)</p>
<p>Use a volume key stored in a file.</p><p>This allows one to open <i>luks</i> and <i>bitlk</i> device types without giving a passphrase.</p>
<p>For devices in reencryption, the option may be used twice to specify both old and new volume keys. When using the option twice, make sure you pair each --volume-key-file option with the respective --key-size parameter as well.</p> <p><b>--volume-key-keyring</b> <i>&lt;key description&gt;</i></p>
<p>Use a volume key stored in a keyring. This allows one to open <i>luks</i> and <i>plain</i> device types without giving a passphrase.</p><p>For LUKS, the key and associated type have to be readable from userspace so that the volume key digest may be verified before activation. For devices in reencryption, the option may be used twice to specify both old and new volume keys.</p>
<p>For PLAIN type, the user must ensure that the key in the keyring is unchanged since activation. Otherwise, reloading the key can cause data corruption after an unexpected key change.</p>
<p>The <i>&lt;key description&gt;</i> uses keyctl-compatible syntax. This can either be a numeric key ID or a string name in the format <i>%&lt;key type&gt;:&lt;key name&gt;</i>. See also the <b>KEY IDENTIFIERS</b> section of <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1). When no <i>%&lt;key type&gt;:</i> prefix is specified, we assume the key type is <i>user</i> (default type).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
