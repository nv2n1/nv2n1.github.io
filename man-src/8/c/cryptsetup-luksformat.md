---
title: "cryptsetup-luksFormat(8)"
name: "cryptsetup-luksformat"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup-luksformat/"
description: "cryptsetup-luksformat – initialize a LUKS partition and set the initial passphrase"
---

<p>cryptsetup-luksFormat – initialize a LUKS partition and set the initial passphrase</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup luksFormat [&lt;options&gt;]
    &lt;device&gt; [&lt;key file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Initializes a LUKS partition and sets the passphrase via prompting or &lt;key file&gt;. Note that if the second argument is present, the passphrase is taken from the file given there, without using the --key-file option. Also note that for both forms of reading the passphrase from a file, you can give '-' as a file name, which results in the passphrase being read from stdin and the safety question being skipped.</p>
<p>You cannot call luksFormat on a device or filesystem that is mapped or in use, e.g., a mounted filesystem, used in LVM, active RAID member, etc. The device or filesystem has to be unmounted in order to call luksFormat.</p>
<p>To enforce a specific version of LUKS format, use <i>--type luks1</i> or <i>type luks2</i>. The default format is LUKS2.</p>
<p>To use hardware encryption on an OPAL self-encrypting drive, use --hw-opal or --hw-opal-only. Note that some OPAL drives can require a PSID reset (with deletion of data) before using the LUKS format with OPAL options. See --hw-opal-factory-reset option in cryptsetup <i>erase</i> command.</p>
<p>Doing a luksFormat on an existing LUKS container will regenerate the volume key. Unless you have a header backup, all old encrypted data in the container will be permanently irretrievable. Note that luksFormat does not wipe or overwrite the data area. It only creates a new LUKS header with fresh keyslots. See cryptsetup FAQ for more info on how to wipe the whole device, including encrypted data.</p>
<p><b>&lt;options&gt;</b> can be [--hash, --cipher, --verify-passphrase, --key-size, --key-slot, --key-file (takes precedence over optional second argument), --keyfile-offset, --keyfile-size, --use-random, --use-urandom, --uuid, --volume-key-file, --iter-time, --header, --pbkdf-force-iterations, --force-password, --disable-locks, --timeout, --type, --offset, --align-payload (DEPRECATED)].</p>
<p>For LUKS2, additional <b>&lt;options&gt;</b> can be [--integrity, --integrity-no-wipe, --sector-size, --label, --subsystem, --pbkdf, --pbkdf-memory, --pbkdf-parallel, --disable-locks, --disable-keyring, --luks2-metadata-size, --luks2-keyslots-size, --keyslot-cipher, --keyslot-key-size, --integrity-legacy-padding, --hw-opal, --hw-opal-only].</p> <h2>OPTIONS</h2>
<p><b>--align-payload</b> <i>&lt;number of 512 byte sectors&gt;</i> (DEPRECATED, use --offset)</p>
<p>Align payload at a boundary of <i>value</i> 512-byte sectors.</p><p>If not specified, cryptsetup tries to use the topology info provided by the kernel for the underlying device to get the optimal alignment. If not available (or the calculated value is a multiple of the default), data is by default aligned to a 1MiB boundary (i.e., 2048 512-byte sectors).</p>
<p>For a detached LUKS header, this option specifies the offset on the data device. See also the --header option.</p>
<p>This option is DEPRECATED and has an unexpected impact on the data offset and keyslot area size (for LUKS2) due to the complex rounding. For fixed data device offset, use --offset option instead.</p> <p><b>--batch-mode</b>, <b>-q</b></p>
<p>Suppresses all confirmation questions. Use with care!</p><p>If the --verify-passphrase option is not specified, this option also switches off the passphrase verification.</p> <p><b>--cipher</b>, <b>-c</b> <i>&lt;cipher-spec&gt;</i></p>
<p>Set the cipher specification string.</p><p><i>cryptsetup --help</i> shows the compiled-in defaults.</p>
<p>If a hash is part of the cipher specification, then it is used as part of the IV generation. For example, ESSIV needs a hash function, while &quot;plain64&quot; does not and hence none is specified.</p>
<p>For XTS mode, you can optionally set a key size of 512 bits with the -s option. Key size for XTS mode is twice that for other modes for the same security level.</p> <p><b>--debug</b> or <b>--debug-json</b></p>
<p>Run in debug mode with full diagnostic logs. Debug output lines are always prefixed by <b>#</b>.</p><p>If --debug-json is used, additional LUKS2 JSON data structures are printed.</p> <p><b>--disable-blkid</b></p>
<p>Disable use of the blkid library for checking and wiping on-disk signatures.</p>
<p><b>--disable-keyring</b></p>
<p>Do not load the volume key in the kernel keyring; store it directly in the dm-crypt target instead. This option is supported only for the LUKS2 type.</p>
<p><b>--disable-locks</b></p>
<p>Disable lock protection for metadata on disk. This option is valid only for LUKS2 and is ignored for other formats.</p><p><b>WARNING:</b> Do not use this option unless you run cryptsetup in a restricted environment where locking is impossible to perform (where /run directory cannot be used).</p> <p><b>--force-password</b></p>
<p>Do not use password quality checking for new LUKS passwords.</p><p>This option is ignored if cryptsetup is built without password quality checking support.</p>
<p>For more info about password quality check, see the manual page for <b><a href="/docs/linux/man/5-pwquality-conf/">pwquality.conf</a></b>(5) and <b><a href="/docs/linux/man/5-passwdqc-conf/">passwdqc.conf</a></b>(5).</p> <p><b>--hash</b>, <b>-h</b> <i>&lt;hash-spec&gt;</i></p>
<p>Specifies the hash used in the LUKS key setup scheme and volume key digest. The specified hash is used for PBKDF2 and the AF splitter.</p><p>The hash algorithm must provide at least 160 bits of output. Do not use a non-crypto hash like <b>xxhash</b> as this breaks security. Use <i>cryptsetup --help</i> to show the defaults.</p> <p><b>--header</b> <i>&lt;device or file storing the LUKS header&gt;</i></p>
<p>Use a detached (separated) metadata device or file where the LUKS header is stored. This option allows one to store the ciphertext and LUKS header on different devices.</p><p>With a file name as the argument to --header, the file will be automatically created if it does not exist. See the cryptsetup FAQ for header size calculation.</p>
<p>The --align-payload option is taken as absolute sector alignment on the ciphertext device and can be zero.</p> <p><b>--help</b>, <b>-?</b></p>
<p>Show help text and default parameters.</p>
<p><b>--hw-opal</b></p>
<p>Format LUKS2 device with dm-crypt encryption stacked on top of HW-based encryption configured on SED OPAL locking range. This option enables both SW and HW based data encryption.</p>
<p><b>--hw-opal-only</b></p>
<p>Format LUKS2 device with HW based encryption configured on SED OPAL locking range only. LUKS2 format only manages the locking range unlock key. This option enables HW-based data encryption managed by the SED OPAL drive only.</p><p>Please note that with OPAL-only (--hw-opal-only) encryption, the configured OPAL administrator PIN (passphrase) allows unlocking all configured locking ranges without LUKS keyslot decryption (without knowledge of LUKS passphrase). Because of many observed problems with compatibility, cryptsetup currently DOES NOT use OPAL single-user mode, which would allow such decoupling of OPAL admin PIN access.</p> <p><b>--integrity</b> <i>&lt;integrity algorithm&gt;</i></p>
<p>Specify the integrity algorithm to be used for authenticated disk encryption in LUKS2.</p><p><b>WARNING: This extension is EXPERIMENTAL</b> and requires dm-integrity kernel target. For native AEAD modes, also enable &quot;User-space interface for AEAD cipher algorithms&quot; in the &quot;Cryptographic API&quot; section (CONFIG_CRYPTO_USER_API_AEAD .config option).</p>
<p>For more info, see the <i>AUTHENTICATED DISK ENCRYPTION</i> section in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8).</p> <p><b>--integrity-inline</b></p>
<p>Store integrity tags in hardware sector integrity fields. The device must support sectors with additional protection information (PI, also known as DIF - data integrity field) of the requested size. Another storage subsystem must not use the additional field (the device must present a &quot;nop&quot; profile in the kernel). Note that some devices must be reformatted at a low level to support this option; for NVMe devices, see <a href="/docs/linux/man/1-nvme/">nvme</a>(1) id-ns LBA profiles.</p><p>No journal or bitmap is used in this mode. The device should operate with native speed (without any overhead). This option is available since the Linux kernel version 6.11.</p> <p><b>--integrity-key-size</b> <i>bits</i></p>
<p>The size of the data integrity key. The argument has to be a multiple of 8. Configurable only for HMAC integrity. The default integrity key size is set to the same as the hash output length.</p>
<p><b>--integrity-legacy-padding</b></p>
<p>Use inefficient legacy padding.</p><p>Do not use this option until you need compatibility with a specific old kernel.</p> <p><b>--integrity-no-wipe</b></p>
<p>Skip wiping of device authentication (integrity) tags. If you skip this step, sectors will report an invalid integrity tag until an application writes to the sector.</p><p>Skipping this step could also cause write failures due to IO operation alignments. For example, kernel page cache can request a read of a full page that fails due to an uninitialized integrity tag. It is usually a bug in the application that tries to read data that was not written before.</p> <p><b>--iter-time</b>, <b>-i</b> <i>&lt;number of milliseconds&gt;</i></p>
<p>The number of milliseconds to spend with PBKDF passphrase processing. Specifying 0 as a parameter selects the compiled-in default.</p>
<p><b>--key-description</b> <i>text</i></p>
<p>Set the key description in the keyring that will be used for passphrase retrieval.</p>
<p><b>--key-file</b>, <b>-d</b> <i>file</i></p>
<p>Read the passphrase from the file.</p><p>If the name given is &quot;-&quot;, then the passphrase will be read from stdin. In this case, reading will not stop at newline characters.</p>
<p>See section <i>NOTES ON PASSPHRASE PROCESSING</i> in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) for more information.</p> <p><b>--keyfile-offset</b> <i>value</i></p>
<p>Skip <i>value</i> bytes at the beginning of the key file.</p>
<p><b>--keyfile-size</b>, <b>-l</b> <i>value</i></p>
<p>Read a maximum of <i>value</i> bytes from the key file. The default is to read the whole file up to the compiled-in maximum that can be queried with --help. Supplying more data than the compiled-in maximum aborts the operation.</p><p>This option is useful to cut trailing newlines, for example. If --keyfile-offset is also given, the size count starts after the offset.</p> <p><b>--key-size</b>, <b>-s</b> <i>bits</i></p>
<p>Sets key size in <i>bits</i>. The argument has to be a multiple of 8. The possible key sizes are limited by the cipher and mode used.</p><p>See /proc/crypto for more information. Note that the key size in /proc/crypto is stated in bytes.</p>
<p>This option can be used for <i>open --type plain</i> or <i>luksFormat</i>. All other LUKS actions will use the key size specified in the LUKS header. Use <i>cryptsetup --help</i> to show the compiled-in defaults.</p> <p><b>--key-slot</b>, <b>-S</b> <i>&lt;0-N&gt;</i></p>
<p>For LUKS operations that add key material, this option allows you to specify which keyslot is selected for the new key.</p><p>The maximum number of keyslots depends on the LUKS version. LUKS1 can have up to 8 keyslots. LUKS2 can have up to 32 keyslots based on keyslot area size and key size, but a valid keyslot ID can always be between 0 and 31 for LUKS2.</p> <p><b>--keyslot-cipher</b> <i>&lt;cipher-spec&gt;</i></p>
<p>This option can be used to set specific cipher encryption for the LUKS2 keyslot area.</p>
<p><b>--keyslot-key-size</b> <i>&lt;bits&gt;</i></p>
<p>This option can be used to set a specific key size for the LUKS2 keyslot area.</p>
<p><b>--label</b> <i>&lt;label&gt;</i>, <b>--subsystem</b> <i>&lt;subsystem&gt;</i></p>
<p>Set label and subsystem description for LUKS2 device. These are similar to filesystem labels. The label and subsystem are optional fields and can be later used in udev scripts to trigger user actions once the device marked by these labels is detected.</p>
<p><b>--luks2-keyslots-size</b> <i>size</i></p>
<p>This option can be used to set a specific size of the LUKS2 binary keyslot area (key material is encrypted there). The value must be aligned to a multiple of 4096 bytes with a maximum size 128MB. The &lt;size&gt; can be specified with a unit suffix (for example, 128k).</p>
<p><b>--luks2-metadata-size</b> <i>size</i></p>
<p>This option can be used to enlarge the LUKS2 metadata (JSON) area. The size includes 4096 bytes for binary metadata (usable JSON area is smaller of the binary area). According to the LUKS2 specification, only these values are valid: 16, 32, 64, 128, 256, 512, 1024, 2048 and 4096 kB. The &lt;size&gt; can be specified with a unit suffix (for example, 128k).</p>
<p><b>--offset</b>, <b>-o</b> <i>&lt;number of 512 byte sectors&gt;</i></p>
<p>Start offset in the backend device in 512-byte sectors.</p><p>The --offset option sets the data offset (payload) of the data device and must be aligned to 4096-byte sectors (must be a multiple of 8). This option cannot be combined with --align-payload option.</p> <p><b>--pbkdf</b> <i>&lt;PBKDF spec&gt;</i></p>
<p>Set Password-Based Key Derivation Function (PBKDF) algorithm for LUKS keyslot. The PBKDF can be: <i>pbkdf2</i> (for PBKDF2 according to RFC2898), <i>argon2i</i> for Argon2i or <i>argon2id</i> for Argon2id (see <i>Argon2</i> &lt;https://www.cryptolux.org/index.php/Argon2&gt; for more info).</p><p>For LUKS1, only PBKDF2 is accepted (no need to use this option). The default PBKDF for LUKS2 is set during compilation time and is available in the <i>cryptsetup --help</i> output.</p>
<p>A PBKDF is used for increasing the dictionary and brute-force attack cost for keyslot passwords. The parameters can be time, memory and parallel cost.</p>
<p>For PBKDF2, only the time cost (number of iterations) applies. For Argon2i/id, there is also memory cost (memory required during the process of key derivation) and parallel cost (number of threads that run in parallel during the key derivation.</p>
<p>Note that increasing memory cost also increases time, so the final parameter values are measured by a benchmark. The benchmark tries to find iteration time (--iter-time) with required memory cost --pbkdf-memory. If it is not possible, the memory cost is decreased as well. The parallel cost --pbkdf-parallel is constant and is checked against available CPU cores.</p>
<p>You can see all PBKDF parameters for a particular LUKS2 keyslot with the <b><a href="/docs/linux/man/8-cryptsetup-luksdump/">cryptsetup-luksDump</a></b>(8) command.</p>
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
<p>Print a separate line every <i>seconds</i> with wipe progress.</p>
<p><b>--progress-json</b></p>
<p>Prints progress data in JSON format, which is suitable mostly for machine processing. It prints a separate line every half second (or based on --progress-frequency value). The JSON output looks as follows during progress (except it’s a compact single line):</p> <pre>{
  &quot;device&quot;:&quot;/dev/sda&quot;,      // backing device or file
  &quot;device_bytes&quot;:&quot;8192&quot;,    // bytes of I/O so far
  &quot;device_size&quot;:&quot;44040192&quot;, // total bytes of I/O to go
  &quot;speed&quot;:&quot;126877696&quot;,      // calculated speed in bytes per second (based on progress so far)
  &quot;eta_ms&quot;:&quot;2520012&quot;,       // estimated time to finish an operation in milliseconds
  &quot;time_ms&quot;:&quot;5561235&quot;       // total time spent in IO operation in milliseconds
}</pre> <p>Note on numbers in JSON output: Due to JSON parser limitations, all numbers are represented in a string format due to the need for full 64-bit unsigned integers.</p> <p><b>--sector-size</b> <i>bytes</i></p>
<p>Set encryption sector size for use with <i>LUKS2</i> device type. It must be a power of two and in the 512 - 4096 bytes range.</p><p>The encryption sector size is set based on the underlying data device if not specified explicitly. For native 4096-byte physical sector devices, it is set to 4096 bytes. For 4096/512e (4096-byte physical sector size with 512-byte sector emulation), it is set to 4096 bytes. For drives reporting only a 512-byte physical sector size, it is set to 512 bytes. If the data device is a regular file (container), it is set to 4096 bytes.</p>
<p>If used together with the --integrity option and dm-integrity journal, the atomicity of writes is guaranteed in all cases (but it costs write performance - data has to be written twice).</p>
<p>Increasing sector size from 512 to 4096 bytes can provide better performance on most modern storage devices and with some hardware encryption accelerators.</p>
<p>Note that using a sector size larger than the underlying storage device’s physical sector size may result in data corruption during unexpected power failures. A power failure during write operations may result in only partial completion of the encryption sector write, leaving encrypted data in an inconsistent state that cannot be properly decrypted.</p> <p><b>--timeout</b>, <b>-t</b> <i>seconds</i></p>
<p>The number of seconds to wait before a timeout on passphrase input via terminal. It is relevant every time a passphrase is asked. It has no effect if used in conjunction with --key-file.</p><p>This option is useful when the system should not stall if the user does not input a passphrase, e.g., during boot. The default is a value of 0 seconds, which means to wait forever.</p> <p><b>--type</b> <i>type</i></p>
<p>Specifies required device type, for more info, read the <i>BASIC ACTIONS</i> section in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8).</p>
<p><b>--usage</b></p>
<p>Show short option help.</p>
<p><b>--use-random</b>, <b>--use-urandom</b></p>
<p>For <i>luksFormat</i>, these options define which kernel random number generator will be used to create the volume key (which is a long-term key).</p><p>Do not use these options with recent kernels (later than version 5.6). For more details, see <b>NOTES ON RANDOM NUMBER GENERATORS</b> in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) and <b><a href="/docs/linux/man/4-urandom/">urandom</a></b>(4).</p> <p><b>--uuid</b> <i>UUID</i></p>
<p>Use the provided <i>UUID</i> for the <i>luksFormat</i> command instead of generating a new one. Changes the existing <i>UUID</i> when used with the <i>luksUUID</i> command.</p><p>The <i>UUID</i> must be provided in the standard UUID format, e.g., 12345678-1234-1234-1234-123456789abc.</p> <p><b>--verify-passphrase</b>, <b>-y</b></p>
<p>When interactively asking for a passphrase, ask for it twice and complain if both inputs do not match. Ignored on input from file or stdin.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show the program version.</p>
<p><b>--volume-key-file</b> <i>file</i>, --master-key-file file (OBSOLETE alias)</p>
<p>Use a volume key stored in a file.</p><p><b>WARNING:</b> If you create your own volume key, you need to make sure to do it right. Otherwise, you can end up with a low-entropy or otherwise partially predictable volume key, which will compromise security.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
