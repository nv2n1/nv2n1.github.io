---
title: "cryptsetup-reencrypt(8)"
name: "cryptsetup-reencrypt"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup-reencrypt/"
description: "cryptsetup-reencrypt – reencrypt LUKS encrypted volumes in-place"
---

<p>cryptsetup-reencrypt – reencrypt LUKS encrypted volumes in-place</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup reencrypt [&lt;options&gt;]
    &lt;device&gt; or --active-name &lt;name&gt;
  [&lt;new_name&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Run LUKS device reencryption.</p>
<p>There are 3 basic modes of operation:</p>

<p>•device reencryption (<i>reencrypt</i>)</p>

<p>•device encryption (<i>reencrypt</i> --encrypt/--new/-N)</p>

<p>•device decryption (<i>reencrypt</i> --decrypt)</p>
<p>&lt;device&gt; or --active-name &lt;name&gt; (LUKS2 only) is mandatory parameter.</p>
<p>Cryptsetup <i>reencrypt</i> action can be used to change reencryption parameters, which otherwise require full on-disk data change (re-encryption). The <i>reencrypt</i> action reencrypts data on the LUKS device in-place.</p>
<p>You can regenerate <b>volume key</b> (the real key used in on-disk encryption unlocked by passphrase), <b>cipher</b>, <b>cipher mode</b> or <b>encryption sector size</b> (LUKS2 only).</p>
<p>If you need to use both luksChangeKey and reencrypt (e.g., to recover from a leak), you need to use them in that order to avoid leaking the new volume key.</p>
<p>The reencryption process may be safely interrupted by a user via SIGINT signal (ctrl+c). The same applies to the SIGTERM signal (i.e., issued by systemd during system shutdown).</p>
<p>For in-place encryption mode, the <i>reencrypt</i> action additionally takes all options available for the <i>luksFormat</i> action for the respective LUKS version (see cryptsetup-luksFormat man page for more details). See <b>cryptsetup-luksFormat</b>(8).</p>
<p>Note that for encrypt and decrypt mode, the whole device must be treated as unencrypted — there are no guarantees of confidentiality as part of the device contains plaintext.</p>
<p><b>ALWAYS BE SURE YOU HAVE RELIABLE BACKUP BEFORE USING THIS ACTION ON LUKS DEVICE.</b></p>
<p><b>&lt;options&gt;</b> can be [--batch-mode, --block-size, --cipher, --debug, --debug-json, --decrypt, --device-size, --disable-locks, --encrypt, --force-offline-reencrypt, --hash, --header, --hotzone-size, --iter-time, --init-only, --keep-key, --key-file, --key-size, --key-slot, --keyfile-offset, --keyfile-size, --tries, --timeout, --pbkdf, --pbkdf-force-iterations, --pbkdf-memory, --pbkdf-parallel, --progress-frequency, --progress-json, --reduce-device-size, --resilience, --resilience-hash, --resume-only, --sector-size, --use-directio, --use-random, --use-urandom, --use-fsync, --uuid, --verbose, --volume-key-file, --write-log].</p> <h2>LUKS2 REENCRYPTION</h2>
<p>With the &lt;device&gt; parameter, cryptsetup looks up the active &lt;device&gt; dm mapping. If no active mapping is detected, it starts offline LUKS2 reencryption; otherwise, online reencryption occurs.</p>
<p>To resume already initialized or interrupted reencryption, just run the cryptsetup <i>reencrypt</i> command again to continue the reencryption operation. Reencryption may be resumed with different --resilience or --hotzone-size unless implicit datashift resilience mode is used: either encrypt mode with --reduce-device-size option or decrypt mode with original LUKS2 header exported in --header file.</p>
<p>If the reencryption process was interrupted abruptly (reencryption process crash, system crash, or power off), it may require recovery. The recovery is run automatically on next activation (action <i>open</i>) when needed or explicitly by the user (action <i>repair</i>).</p>
<p>The optional parameter &lt;new_name&gt; takes effect only with the encrypt option, and it activates device &lt;new_name&gt; immediately after encryption initialization is finished. That’s useful when the device needs to be ready as soon as possible and mounted (used) before full data area encryption is completed.</p> <h2>LUKS1 REENCRYPTION</h2>
<p>The current working directory must be writable, and temporary files created during reencryption must be present. During reencryption, the LUKS1 device is marked unavailable and must be offline (no dm-crypt mapping or mounted filesystem).</p>
<p><b>WARNING</b>: The LUKS1 reencryption code is not resistant to hardware or kernel failures during reencryption (you can lose your data in this case).</p> <h2>OPTIONS</h2>
<p><b>--align-payload</b> <i>&lt;number of 512 byte sectors&gt;</i> (DEPRECATED, use --offset)</p>
<p>Align payload at a boundary of <i>value</i> 512-byte sectors.</p><p>If not specified, cryptsetup tries to use the topology info provided by the kernel for the underlying device to get the optimal alignment. If not available (or the calculated value is a multiple of the default), data is by default aligned to a 1MiB boundary (i.e., 2048 512-byte sectors).</p>
<p>For a detached LUKS header, this option specifies the offset on the data device. See also the --header option.</p>
<p>This option is DEPRECATED and has an unexpected impact on the data offset and keyslot area size (for LUKS2) due to the complex rounding. For fixed data device offset, use --offset option instead.</p> <p><b>--batch-mode</b>, <b>-q</b></p>
<p>Suppresses all confirmation questions. Use with care!</p><p>If the --verify-passphrase option is not specified, this option also switches off the passphrase verification.</p> <p><b>--block-size</b> <i>value</i> (LUKS1 only)</p>
<p>Use re-encryption block size of <i>value</i> in MiB.</p><p>Values can be between 1 and 64 MiB.</p> <p><b>--cipher</b>, <b>-c</b> <i>&lt;cipher-spec&gt;</i></p>
<p><b>LUKS2</b>: Set the cipher specification string for the data segment only.</p><p><b>LUKS1</b>: Set the cipher specification string for the data segment and keyslots.</p>
<p>The default cipher is applied if the cipher specification is omitted in encrypt mode.</p>
<p>In reencrypt mode, if no new cipher specification is requested, the existing cipher will remain. The only exception is if the cipher is &quot;cipher_null&quot;, then the default cipher is used.</p>
<p><i>cryptsetup --help</i> shows the compiled-in defaults.</p>
<p>If a hash is part of the cipher specification, then it is used as part of the IV generation. For example, ESSIV needs a hash function, while &quot;plain64&quot; does not and hence none is specified.</p>
<p>For XTS mode, you can optionally set a key size of 512 bits with the -s option. Key size for XTS mode is twice that for other modes for the same security level.</p> <p><b>--debug</b> or <b>--debug-json</b></p>
<p>Run in debug mode with full diagnostic logs. Debug output lines are always prefixed by <b>#</b>.</p><p>If --debug-json is used, additional LUKS2 JSON data structures are printed.</p> <p><b>--decrypt</b></p>
<p>Initialize (and run) device decryption mode.</p>
<p><b>--device-size</b> <i>size[units]</i></p>
<p>Instead of the real device size, use the specified value. It means that only the specified area (from the start of the device to the specified size) will be reencrypted.</p><p><b>LUKS2</b>: When used together with --reduce-device-size, only the initial <i>size</i> value (--device-size parameter) of data is shifted backwards while being encrypted.</p>
<p>The sum of --device-size and --reduce-device-size values must not exceed the real device size.</p>
<p><b>WARNING:</b> This is a destructive operation. Data beyond --device-size limit may be lost after the operation is finished.</p>
<p>If no unit suffix is specified, the size is in bytes.</p>
<p>Unit suffix can be S for 512 byte sectors, K/M/G/T (or KiB, MiB, GiB, TiB) for units with 1024 base or KB/MB/GB/TB for 1000 base (SI scale).</p> <p><b>--disable-blkid</b></p>
<p>Disable use of the blkid library for checking and wiping on-disk signatures.</p>
<p><b>--disable-keyring</b></p>
<p>Do not load the volume key in the kernel keyring; store it directly in the dm-crypt target instead. This option is supported only for the LUKS2 type.</p>
<p><b>--disable-locks</b></p>
<p>Disable lock protection for metadata on disk. This option is valid only for LUKS2 and is ignored for other formats.</p><p>With locking disabled, LUKS2 images in files can be fully (re)encrypted offline without the need for superuser privileges provided that the used block ciphers are available in the crypto backend.</p>
<p><b>WARNING:</b> Do not use this option unless you run cryptsetup in a restricted environment where locking is impossible to perform (where /run directory cannot be used).</p> <p><b>--encrypt</b>, <b>--new</b>, <b>-N</b></p>
<p>Initialize (and run) the device in-place encryption mode.</p>
<p><b>--force-no-keyslots</b> (LUKS2 only)</p>
<p>Enforce initialization of reencryption operation with additional --volume-key-file, --new-volume-key-file, --volume-key-keyring or --new-volume-key-keyring parameters. It would result in the deletion of all remaining LUKS2 keyslots containing the volume key.</p><p>LUKS2 keyslot with the new volume key may be added after the reencryption operation is finished. See <b>cryptsetup-luksAddKey</b>(8) command.</p>
<p><b>WARNING:</b> Use with extreme caution! If you lose the volume key stored in a file or in a kernel keyring before adding the LUKS2 keyslot containing the new volume key, the device will become unusable, and all data will be lost.</p> <p><b>--force-offline-reencrypt</b> (LUKS2 only)</p>
<p>Bypass active device auto-detection and enforce offline reencryption.</p><p>This option is useful especially for reencryption of LUKS2 images put in files (auto-detection is not reliable in this scenario).</p>
<p>It may also help in case active device auto-detection on a particular data device does not work or report errors.</p>
<p><b>WARNING:</b> Use with extreme caution! This may destroy data if the device is activated and/or actively used.</p> <p><b>--force-password</b></p>
<p>Do not use password quality checking for new LUKS passwords.</p><p>This option is ignored if cryptsetup is built without password quality checking support.</p>
<p>For more info about password quality check, see the manual page for <b><a href="/docs/linux/man/5-pwquality-conf/">pwquality.conf</a></b>(5) and <b><a href="/docs/linux/man/5-passwdqc-conf/">passwdqc.conf</a></b>(5).</p> <p><b>--hash</b>, <b>-h</b> <i>&lt;hash-spec&gt;</i></p>
<p><b>LUKS1:</b> Specifies the hash used in the LUKS1 key setup scheme and volume key digest.</p><p>If this parameter is not specified, the default hash algorithm is always used for a new LUKS1 device header.</p>
<p><b>LUKS2:</b> Ignored unless new keyslot pbkdf algorithm is set to PBKDF2 (see --pbkdf).</p> <p><b>--header</b> <i>&lt;device or file storing the LUKS header&gt;</i></p>
<p>Use a detached (separated) metadata device or file where the LUKS header is stored. This option allows one to store the ciphertext and LUKS header on different devices.</p><p>If used with --encrypt/--new option, the header file will be created (or overwritten). Use with care.</p>
<p><b>LUKS2</b>: For decryption mode, the option may be used to export the original LUKS2 header to a detached file. The passed future file must not exist at the time of initializing the decryption operation. This frees space in the head of the data device so that data can be moved at the original LUKS2 header location. Later on, the decryption operation continues as if the ordinary detached header was passed.</p>
<p><b>WARNING:</b> Never put an exported header file in a filesystem on top of the device you are about to decrypt! It would cause a deadlock.</p> <p><b>--help</b>, <b>-?</b></p>
<p>Show help text and default parameters.</p>
<p><b>--hotzone-size</b> <i>size</i> (LUKS2 only)</p>
<p>This option can be used to set an upper limit on the size of the reencryption area (hotzone). The <i>size</i> can be specified with a unit suffix (for example, 50M). Note that the actual hotzone size may be less than specified &lt;size&gt; due to other limitations (free space in keyslots area or available memory).</p><p>With decryption mode for devices with LUKS2 header placed in the head of the data device, the option specifies how large is the first data segment moved from the original data offset pointer.</p> <p><b>--init-only</b> (LUKS2 only)</p>
<p>Initialize reencryption (any mode) operation in LUKS2 metadata only and exit. If any reencrypt operation is already initialized in metadata, the command with --init-only parameter fails.</p>
<p><b>--iter-time</b>, <b>-i</b> <i>&lt;number of milliseconds&gt;</i></p>
<p>The number of milliseconds to spend with PBKDF passphrase processing for the new LUKS header.</p>
<p><b>--keep-key</b></p>
<p><b>LUKS2</b>: Do not change the effective volume key, and change other parameters if requested.</p><p><b>LUKS1</b>: Reencrypt only the LUKS1 header and keyslots. Skips data in-place reencryption.</p> <p><b>--key-file</b>, <b>-d</b> <i>file</i></p>
<p>Read the passphrase from the file.</p><p>If the name given is &quot;-&quot;, then the passphrase will be read from stdin. In this case, reading will not stop at newline characters.</p>
<p>The --key-file option can be used only if there is only one active keyslot, or alternatively, also if --key-slot option is specified (then all other keyslots will be disabled in the new LUKS device).</p>
<p>If this option is not used, cryptsetup will ask for all active keyslot passphrases.</p> <p><b>--keyfile-offset</b> <i>value</i></p>
<p>Skip <i>value</i> bytes at the beginning of the key file.</p>
<p><b>--keyfile-size</b>, <b>-l</b> <i>value</i></p>
<p>Read a maximum of <i>value</i> bytes from the key file. The default is to read the whole file up to the compiled-in maximum that can be queried with --help. Supplying more data than the compiled-in maximum aborts the operation.</p><p>This option is useful to cut trailing newlines, for example. If --keyfile-offset is also given, the size count starts after the offset.</p> <p><b>--key-size</b>, <b>-s</b> <i>bits</i></p>
<p><b>LUKS2</b>: Provide current key size in <i>bits</i>. The argument has to be a multiple of 8. Useful when specifying the size of the current volume key when no keyslot is active.</p><p><b>LUKS1</b>: See --new-key-size.</p> <p><b>--key-slot</b>, <b>-S</b> <i>&lt;0-N&gt;</i></p>
<p>For LUKS operations that add key material, this option allows you to specify which keyslot is selected for the new key.</p><p>For reencryption mode, it selects a specific keyslot (and passphrase) that can be used to unlock the new volume key. If used, all other keyslots get removed after the reencryption operation is finished.</p>
<p>The maximum number of keyslots depends on the LUKS version. LUKS1 can have up to 8 keyslots. LUKS2 can have up to 32 keyslots based on keyslot area size and key size, but a valid keyslot ID can always be between 0 and 31 for LUKS2.</p> <p><b>--keyslot-cipher</b> <i>&lt;cipher-spec&gt;</i></p>
<p>This option can be used to set specific cipher encryption for the LUKS2 keyslot area.</p>
<p><b>--keyslot-key-size</b> <i>&lt;bits&gt;</i></p>
<p>This option can be used to set a specific key size for the LUKS2 keyslot area.</p>
<p><b>--label</b> <i>&lt;label&gt;</i>, <b>--subsystem</b> <i>&lt;subsystem&gt;</i></p>
<p>Set label and subsystem description for LUKS2 device. These are similar to filesystem labels. The label and subsystem are optional fields and can be later used in udev scripts to trigger user actions once the device marked by these labels is detected.</p>
<p><b>--luks2-keyslots-size</b> <i>size</i></p>
<p>This option can be used to set a specific size of the LUKS2 binary keyslot area (key material is encrypted there). The value must be aligned to a multiple of 4096 bytes with a maximum size 128MB. The &lt;size&gt; can be specified with a unit suffix (for example, 128k).</p>
<p><b>--luks2-metadata-size</b> <i>size</i></p>
<p>This option can be used to enlarge the LUKS2 metadata (JSON) area. The size includes 4096 bytes for binary metadata (usable JSON area is smaller of the binary area). According to the LUKS2 specification, only these values are valid: 16, 32, 64, 128, 256, 512, 1024, 2048 and 4096 kB. The &lt;size&gt; can be specified with a unit suffix (for example, 128k).</p>
<p><b>--new-key-size</b> <i>bits</i></p>
<p>Sets new key size in <i>bits</i>. The argument has to be a multiple of 8. The possible key sizes are limited by the new cipher and mode used in reencryption.</p><p>See /proc/crypto for more information. Note that the key size in /proc/crypto is stated in bytes.</p>
<p><b>LUKS1</b>: If you are increasing key size, there must be enough space in the LUKS header for enlarged keyslots (data offset must be large enough), or reencryption cannot be performed.</p>
<p>If there is not enough space for keyslots with the new key size, you can destructively shrink the device with --reduce-device-size option.</p> <p><b>--new-volume-key-file</b> <i>file</i></p>
<p>Use (set) the new volume key stored in a file. The option must be paired with --new-key-size parameter when initializing the reencryption operation.</p><p><b>WARNING:</b> If you create your own volume key, you need to make sure to do it right. Otherwise, you can end up with a low-entropy or otherwise partially predictable volume key, which will compromise security.</p> <p><b>--new-volume-key-keyring</b> <i>&lt;key description&gt;</i></p>
<p>Use (set) the new volume key stored in a keyring.</p><p>The size of the key stored in a keyring must be compatible with the new cipher used in the reencryption operation. See /proc/crypto for more information. Note that the key size in /proc/crypto is stated in bytes.</p>
<p>The <i>&lt;key description&gt;</i> uses keyctl-compatible syntax. This can either be a numeric key ID or a string name in the format <i>%&lt;key type&gt;:&lt;key name&gt;</i>. See also the <b>KEY IDENTIFIERS</b> section of <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1). When no <i>%&lt;key type&gt;:</i> prefix is specified, we assume the key type is <i>user</i> (default type).</p>
<p><b>WARNING:</b> If you create your own volume key, you need to make sure to do it right. Otherwise, you can end up with a low-entropy or otherwise partially predictable volume key, which will compromise security.</p> <p><b>--offset</b>, <b>-o</b> <i>&lt;number of 512 byte sectors&gt;</i></p>
<p>Start offset in the backend device in 512-byte sectors. This option is only relevant for the encrypt mode.</p><p>The --offset option sets the data offset (payload) of the data device and must be aligned to 4096-byte sectors (must be a multiple of 8). This option cannot be combined with --align-payload option.</p> <p><b>--pbkdf</b> <i>&lt;PBKDF spec&gt;</i></p>
<p>Set Password-Based Key Derivation Function (PBKDF) algorithm for LUKS keyslot. The PBKDF can be: <i>pbkdf2</i> (for PBKDF2 according to RFC2898), <i>argon2i</i> for Argon2i or <i>argon2id</i> for Argon2id (see <i>Argon2</i> &lt;https://www.cryptolux.org/index.php/Argon2&gt; for more info).</p><p>For LUKS1, only PBKDF2 is accepted (no need to use this option). The default PBKDF for LUKS2 is set during compilation time and is available in the <i>cryptsetup --help</i> output.</p>
<p>A PBKDF is used for increasing the dictionary and brute-force attack cost for keyslot passwords. The parameters can be time, memory and parallel cost.</p>
<p>For PBKDF2, only the time cost (number of iterations) applies. For Argon2i/id, there is also memory cost (memory required during the process of key derivation) and parallel cost (number of threads that run in parallel during the key derivation.</p>
<p>Note that increasing memory cost also increases time, so the final parameter values are measured by a benchmark. The benchmark tries to find iteration time (--iter-time) with required memory cost --pbkdf-memory. If it is not possible, the memory cost is decreased as well. The parallel cost --pbkdf-parallel is constant and is checked against available CPU cores.</p>
<p>You can see all PBKDF parameters for a particular LUKS2 keyslot with the <b>cryptsetup-luksDump</b>(8) command.</p>
<p>If you do not want to use benchmark and want to specify all parameters directly, use --pbkdf-force-iterations with --pbkdf-memory and --pbkdf-parallel. This will override the values without benchmarking. Note it can cause extremely long unlocking time or cause out-of-memory conditions with unconditional process termination. Use only in specific cases, for example, if you know that the formatted device will be used on some small embedded system.</p>
<p><b>MINIMAL AND MAXIMAL PBKDF COSTS:</b> For <b>PBKDF2</b>, the minimum iteration count is 1000 and the maximum is 4294967295 (maximum for 32-bit unsigned integer). Memory and parallel costs are not supported for PBKDF2. For <b>Argon2i</b> and <b>Argon2id</b>, the minimum iteration count (CPU cost) is 4, and the maximum is 4294967295 (maximum for a 32-bit unsigned integer). Minimum memory cost is 32 KiB and maximum is 4 GiB. If the memory cost parameter is benchmarked (not specified by a parameter), it is always in the range from 64 MiB to 1 GiB. Memory cost above 1GiB (up to the 4GiB maximum) can be setup only by the --pbkdf-memory parameter. The parallel cost minimum is 1 and maximum 4 (if enough CPU cores are available, otherwise it is decreased by the available CPU cores).</p>
<p><b>WARNING:</b> Increasing PBKDF computational costs above the mentioned limits provides negligible additional security improvement. While elevated costs significantly increase brute-force overhead, they offer negligible protection against dictionary attacks. The marginal cost increase for processing an entire dictionary remains fundamentally insufficient.</p>
<p>The hardcoded PBKDF limits represent engineered trade-offs between cryptographic security and operational usability. LUKS maintains portability and must be used within a reasonable time on resource-constrained systems.</p>
<p>Cryptsetup deliberately restricts maximum memory cost (4 GiB) and parallel cost (4) parameters due to architectural limitations (like embedded and legacy systems).</p>
<p>PBKDF memory cost mandates actual physical RAM allocation with intensive write operations that must remain in physical RAM. Any swap usage results in unacceptable performance degradation. Memory management often overcommits allocations beyond available physical memory, expecting most allocated memory to remain unused. In such situations, as PBKDF always uses all allocated memory, it frequently causes out-of-memory failures that abort cryptsetup operations.</p> <p><b>--pbkdf-force-iterations</b> <i>number</i></p>
<p>Avoid the PBKDF benchmark and set the time cost (iterations) directly. It can be used only for a LUKS/LUKS2 device. See --pbkdf option for more info.</p>
<p><b>--pbkdf-memory</b> <i>number</i></p>
<p>Set the memory cost for PBKDF (for Argon2i/id, the number represents kilobytes). Note that it is the maximal value; PBKDF benchmark or available physical memory can decrease it. This option is not available for PBKDF2.</p>
<p><b>--pbkdf-parallel</b> <i>number</i></p>
<p>Set the parallel cost for PBKDF (number of threads, up to 4). Note that it is the maximal value; it is decreased automatically if the CPU online count is lower. This option is not available for PBKDF2.</p>
<p><b>--progress-frequency</b> <i>seconds</i></p>
<p>Print a separate line every <i>seconds</i> with reencryption progress.</p>
<p><b>--progress-json</b></p>
<p>Prints progress data in JSON format, which is suitable mostly for machine processing. It prints a separate line every half second (or based on --progress-frequency value). The JSON output looks as follows during progress (except it’s a compact single line):</p> <pre>{
  &quot;device&quot;:&quot;/dev/sda&quot;,      // backing device or file
  &quot;device_bytes&quot;:&quot;8192&quot;,    // bytes of I/O so far
  &quot;device_size&quot;:&quot;44040192&quot;, // total bytes of I/O to go
  &quot;speed&quot;:&quot;126877696&quot;,      // calculated speed in bytes per second (based on progress so far)
  &quot;eta_ms&quot;:&quot;2520012&quot;,       // estimated time to finish an operation in milliseconds
  &quot;time_ms&quot;:&quot;5561235&quot;       // total time spent in IO operation in milliseconds
}</pre> <p>Note on numbers in JSON output: Due to JSON parser limitations, all numbers are represented in a string format due to the need for full 64-bit unsigned integers.</p> <p><b>--reduce-device-size</b> <i>size</i></p>
<p>This means that the last <i>size</i> sectors on the original device will be lost, and data will be effectively shifted by the specified number of sectors.</p><p>It could be useful if you added some space to the underlying partition or logical volume (so the ast <i>size</i> sectors contains no data).</p>
<p>For units suffix, see --device-size parameter description.</p>
<p><b>WARNING:</b> This is a destructive operation and cannot be reverted. Use with extreme care - accidentally overwritten filesystems are usually unrecoverable.</p>
<p><b>LUKS2</b>: Initialize LUKS2 reencryption with data device size reduction (currently, only encryption mode is supported). The last <i>size</i> sectors on the original plaintext device is used for temporarily storing the original first data segment. The former first data segment is replaced with LUKS2 header (half the <i>size</i> value), and plaintext data is shifted backwards (again half the <i>size</i> value) while being encrypted.</p>
<p>The recommended minimum size is twice the default LUKS2 header size (--reduce-device-size 32M) for encryption mode.</p>
<p>The sum of --device-size and --reduce-device-size values must not exceed the real device size.</p>
<p><b>LUKS1</b>: Enlarge the data offset to the specified value by shrinking the device size.</p>
<p>You cannot shrink the device by more than 64 MiB (131072 sectors).</p> <p><b>--resilience</b> <i>mode</i> (LUKS2 only)</p>
<p>Reencryption resilience <i>mode</i> can be one of <i>checksum</i>, <i>journal</i> or <i>none</i>.</p><p><i>checksum</i>: default mode, where individual checksums of ciphertext hotzone sectors are stored, so the recovery process can detect which sectors were already reencrypted. It requires that the device sector write is atomic.</p>
<p><i>journal</i>: The hotzone is journaled in the binary area (so the data are written twice).</p>
<p><i>none</i>: Performance mode. There is no protection, and the only way it’s safe to interrupt the reencryption is similar to an old offline reencryption utility.</p>
<p>Resilience modes can be changed unless <i>datashift</i> mode is used for operation initialization (encryption with --reduce-device-size option).</p> <p><b>--resilience-hash</b> <i>hash</i> (LUKS2 only)</p>
<p>The <i>hash</i> algorithm is used with &quot;--resilience checksum&quot; only. The default hash is sha256. With other resilience modes, the hash parameter is ignored.</p>
<p><b>--resume-only</b> (LUKS2 only)</p>
<p>Resume reencryption (any mode) operation that is already described in LUKS2 metadata. If no reencrypt operation is initialized, the command with --resume-only parameter fails. Useful for resuming the reencrypt operation without accidentally triggering a new reencryption operation.</p>
<p><b>--sector-size</b> <i>bytes</i> (LUKS2 only)</p>
<p>Reencrypt the device with a new encryption sector size enforced.</p><p><b>WARNING:</b> Increasing the encryption sector size may break the hosted filesystem. Do not run reencryption with --force-offline-reencrypt if unsure what block size the filesystem was formatted with.</p>
<p>Note that using a sector size larger than the underlying storage device’s physical sector size may result in data corruption during unexpected power failures. A power failure during write operations may result in only partial completion of the encryption sector write, leaving encrypted data in an inconsistent state that cannot be properly decrypted.</p> <p><b>--timeout</b>, <b>-t</b> <i>seconds</i></p>
<p>The number of seconds to wait before a timeout on passphrase input via terminal. It is relevant every time a passphrase is asked. It has no effect if used in conjunction with --key-file.</p><p>This option is useful when the system should not stall if the user does not input a passphrase, e.g., during boot. The default is a value of 0 seconds, which means to wait forever.</p> <p><b>--token-id</b></p>
<p><b>LUKS2 reencryption initialization:</b> Specify what keyslots (associated with the selected token) to use for LUKS2 reencryption. If the reencryption operation changes the effective volume key, only keyslots associated with the token and unlocked successfully will be available after the reencryption operation is finished.</p><p><b>LUKS2 reencryption resume:</b> Specify what token to use and allow the token PIN prompt to take precedence over the interactive keyslot passphrase prompt. If omitted, all available tokens (not protected by PIN) will be checked before proceeding further with the passphrase prompt.</p> <p><b>--token-only</b></p>
<p><b>LUKS2 reencryption initialization:</b> Specify that all keyslots associated with any token will be used for LUKS2 reencryption. If the reencryption operation changes the effective volume key, only keyslots associated with any token will be available after the reencryption operation is finished.</p><p><b>LUKS2 reencryption resume:</b> Do not proceed further with the action if the token-based keyslot unlock failed. Without the option, the action asks for a passphrase to proceed further.</p>
<p>It allows LUKS2 tokens protected by PIN to take precedence over the interactive keyslot passphrase prompt.</p> <p><b>--token-type</b> <i>type</i></p>
<p><b>LUKS2 reencryption initialization:</b> Specify what keyslots (associated with the selected token type) to use for LUKS2 reencryption. If the reencryption operation changes the effective volume key, only keyslots associated with the token type and unlocked successfully will be available after the reencryption operation is finished.</p><p><b>LUKS2 reencryption resume:</b> Restrict tokens eligible for operation to a specific token <i>type</i>. Mostly useful when no --token-id is specified.</p>
<p>It allows LUKS2 <i>type</i> tokens protected by PIN to take precedence over the interactive keyslot passphrase prompt.</p> <p><b>--tries</b>, <b>-T</b></p>
<p>How often the input of the passphrase shall be retried. The default is 3 tries.</p>
<p><b>--type</b> <i>type</i></p>
<p>Specifies required (encryption mode) or expected (other modes) LUKS format. Accepts only <i>luks1</i> or <i>luks2</i>.</p>
<p><b>--usage</b></p>
<p>Show short option help.</p>
<p><b>--use-directio</b> (LUKS1 only)</p>
<p>Use direct-io (O_DIRECT) for all read/write data operations related to the block device undergoing reencryption.</p><p>Useful if direct-io operations perform better than normal buffered operations (e.g., in virtual environments).</p> <p><b>--use-fsync</b> (LUKS1 only)</p>
<p>Use the fsync call after every written block. This applies to reencryption log files as well.</p>
<p><b>--use-random</b>, <b>--use-urandom</b></p>
<p>Define which kernel random number generator will be used to create the volume key.</p>
<p><b>--uuid</b> <i>UUID</i></p>
<p>When used in encryption mode, use the provided <i>UUID</i> for the new LUKS header instead of generating a new one.</p><p><b>LUKS1 (only in decryption mode)</b>: To find out what <i>UUID</i> to pass, look for temporary files LUKS-<i>UUID</i>.[|log|org|new] of the interrupted decryption process.</p>
<p>The <i>UUID</i> must be provided in the standard UUID format, e.g., 12345678-1234-1234-1234-123456789abc.</p> <p><b>--verify-passphrase</b>, <b>-y</b></p>
<p>When interactively asking for a passphrase, ask for it twice and complain if both inputs do not match. Ignored on input from file or stdin.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show the program version.</p>
<p><b>--volume-key-file</b> <i>file</i>, --master-key-file file (OBSOLETE alias)</p>
<p><b>LUKS2</b>: Provides the current volume key stored in a file. It can be used to reencrypt the device with no active keyslot together with --new-volume-key-file or --new-volume-key-keyring options.</p><p><b>LUKS1</b>: See --new-volume-key-file.</p> <p><b>--write-log</b> (LUKS1 only)</p>
<p>Update the log file after every block is written. This can slow down reencryption, but it will minimize data loss in the case of a system crash.</p> <h2>EXAMPLES</h2>
<p>You may drop <b>--type luks2</b> option as long as LUKS2 format is default.</p> <h3>LUKS2 ENCRYPTION EXAMPLES</h3>
<p>Encrypt LUKS2 device (in-place). Make sure the last 32 MiB on <i>/dev/plaintext</i> is unused (e.g., does not contain filesystem data):</p>
<p><b>cryptsetup reencrypt --encrypt --type luks2 --reduce-device-size 32m /dev/plaintext_device</b></p>
<p>Encrypt LUKS2 device (in-place). Only the initial 1 GiB of original <i>/dev/plaintext</i> data is encrypted while being shifted backwards. Make sure the last 32 MiB (tail) on the data device is unused (e.g., does not contain any data):</p>
<p><b>cryptsetup reencrypt --encrypt --type luks2 --device-size 1g --reduce-device-size 32m /dev/plaintext_device</b></p>
<p>Encrypt LUKS2 device (in-place) with detached header, put in a file:</p>
<p><b>cryptsetup reencrypt --encrypt --type luks2 --header my_luks2_header /dev/plaintext_device</b></p>
<p>Initialize LUKS2 in-place encryption operation only and activate the device (not yet encrypted):</p>
<p><b>cryptsetup reencrypt --encrypt --type luks2 --init-only --reduce-device-size 32m /dev/plaintext_device my_future_luks_device</b></p>
<p>Resume online encryption on the device initialized in the example above:</p>
<p><b>cryptsetup reencrypt --resume-only /dev/plaintext_device</b> or <b>cryptsetup reencrypt --active-name my_future_luks_device</b></p> <h3>LUKS2 REENCRYPTION EXAMPLES</h3>
<p>Reencrypt LUKS2 device (refresh volume key only):</p>
<p><b>cryptsetup reencrypt /dev/encrypted_device</b></p>
<p>Reencrypt LUKS2 device using keyslot(s) associated with the token 3. All other keyslots will be removed after the reencryption finishes.</p>
<p><b>cryptsetup reencrypt --token-id 3 /dev/encrypted_device</b></p>
<p>Reencrypt LUKS2 device using keyslots associated with all 'systemd-tpm2' tokens. All other keyslots will be removed after the reencryption finishes.</p>
<p><b>cryptsetup reencrypt --token-type systemd-tpm2 /dev/encrypted_device</b></p> <h3>LUKS2 DECRYPTION EXAMPLES</h3>
<p>Decrypt LUKS2 device with header put in the head of the data device (header file does not exist):</p>
<p><b>cryptsetup reencrypt --decrypt --header /export/header/to/file /dev/encrypted_device</b></p>
<p>Decrypt LUKS2 device with detached header (header file exists):</p>
<p><b>cryptsetup reencrypt --decrypt --header detached-luks2-header /dev/encrypted_device</b></p>
<p>Resume interrupted LUKS2 decryption:</p>
<p><b>cryptsetup reencrypt --resume-only --header luks2-hdr-file /dev/encrypted_device</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
