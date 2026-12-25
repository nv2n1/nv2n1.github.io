---
title: "integritysetup(8)"
name: "integritysetup"
section: "8"
letter: "i"
url: "/docs/linux/man/8-integritysetup/"
description: "integritysetup – utility for configuring and managing dm-integrity devices"
---

<p>integritysetup – utility for configuring and managing dm-integrity devices</p> <h2>SYNOPSIS</h2>
<pre><code>integritysetup &lt;action&gt; [&lt;options&gt;] &lt;action
    args&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>Integritysetup</b> is a utility for configuring and managing kernel dm-integrity devices.</p>
<p>Kernel device-mapper <b>dm-integrity</b> target emulates an additional data integrity tag per disk sector and provides transparent data integrity protection of block devices.</p>
<p>You can configure these additional integrity tags directly with <b>integritysetup</b>, or indirectly (for authenticated encryption) through <b>LUKS2</b> and <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8). Unlike <b>dm-verity</b>, <b>dm-integrity</b> devices support both read and write operations. The kernel performs data integrity checking transparently using a selected checksum or cryptographic hash algorithm.</p>
<p>Integrity devices can be activated during boot through <b>integritytab</b>(5), which is part of <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1).</p> <h2>BASIC ACTIONS</h2>
<p>Integritysetup supports these operations:</p> <h3>FORMAT</h3>
<p><b>format &lt;device&gt;</b></p>
<p>Formats &lt;device&gt; (calculates space and dm-integrity superblock and wipes the device).</p>
<p><b>&lt;options&gt;</b> can be [--data-device, --batch-mode, --no-wipe, --journal-size, --interleave-sectors, --tag-size, --integrity, --integrity-key-size, --integrity-key-file, --sector-size, --progress-frequency, --progress-json].</p> <h3>OPEN</h3>
<p><b>open &lt;device&gt; &lt;name&gt;</b> <br/> create &lt;name&gt; &lt;device&gt; (OBSOLETE syntax)</p>
<p>Open a mapping with &lt;name&gt; backed by device &lt;device&gt;.</p>
<p>If the integrity algorithm of the device is non-default, then the algorithm should be specified with the --integrity option. This will not be detected from the device.</p>
<p><b>&lt;options&gt;</b> can be [--data-device, --batch-mode, --journal-watermark, --journal-commit-time, --buffer-sectors, --integrity, --integrity-key-size, --integrity-key-file, --integrity-no-journal, --integrity-recalculate, --integrity-recalculate-reset,--integrity-recovery-mode, --allow-discards].</p> <h3>CLOSE</h3>
<p><b>close &lt;name&gt;</b> <br/> remove &lt;name&gt; (OBSOLETE syntax)</p>
<p>Removes existing mapping &lt;name&gt;.</p>
<p><b>&lt;options&gt;</b> can be [--deferred] or [--cancel-deferred].</p> <h3>STATUS</h3>
<p><b>status &lt;name&gt;</b></p>
<p>Reports status for the active integrity mapping &lt;name&gt;.</p> <h3>DUMP</h3>
<p><b>dump &lt;device&gt;</b></p>
<p>Report parameters from the on-disk stored superblock.</p> <h3>RESIZE</h3>
<p><b>resize &lt;name&gt;</b></p>
<p>Resizes an active mapping &lt;name&gt;.</p>
<p>If --size (in 512-byte sectors) or --device-size is not specified, the size is computed from the underlying device. After resize, the <b>recalculating</b> flag is set. If --wipe flag is set and the size of the device is increased, the newly added section will be wiped.</p>
<p>Increasing the size of integrity volumes has been possible since the Linux kernel version 5.7; shrinking should work on older kernels, too.</p>
<p><b>&lt;options&gt;</b> can be [--size, --device-size, --wipe].</p> <h2>OPTIONS</h2>
<p><b>--allow-discards</b></p>
<p>Allow the use of discard (TRIM) requests for the device. This option is available since the Linux kernel version 5.7.</p>
<p><b>--batch-mode</b>, <b>-q</b></p>
<p>Do not ask for confirmation.</p>
<p><b>--bitmap-flush-time</b> <i>ms</i></p>
<p>Bitmap flush time in milliseconds.</p><p><b>WARNING:</b> In case of a crash, it is possible that the data and integrity tag don’t match if the journal is disabled.</p> <p><b>--bitmap-sectors-per-bit</b> <i>sectors</i></p>
<p>The number of 512-byte sectors per bitmap bit must be a power of two.</p>
<p><b>--buffer-sectors</b> <i>sectors</i></p>
<p>The number of sectors in one buffer.</p><p>The tag area is accessed using buffers; the large buffer size means the I/O size will be larger, but there could be less I/Os issued.</p> <p><b>--cancel-deferred</b></p>
<p>Removes a previously configured deferred device removal in the <b>close</b> command.</p>
<p><b>--data-device</b> <i>&lt;data_device&gt;</i></p>
<p>Specify a separate data device that contains existing data. The &lt;device&gt; will then contain calculated integrity tags and a journal for data on &lt;data_device&gt;.</p><p>To not wipe the data device after initial format, also specify --no-wipe option and activate with --integrity-recalculate to recalculate integrity tags automatically.</p> <p><b>--debug</b></p>
<p>Run in debug mode with full diagnostic logs. Debug output lines are always prefixed by <b>#</b>.</p>
<p><b>--deferred</b></p>
<p>Defers device removal in the <b>close</b> command until the last user closes it.</p>
<p><b>--help</b>, <b>-?</b></p>
<p>Show help text and default parameters.</p>
<p><b>--integrity</b>, <b>-I</b> <i>algorithm</i></p>
<p>Use internal integrity calculation (standalone mode). The integrity algorithm can be CRC (crc32c/crc32), a non-cryptographic hash function (xxhash64) or a hash function (sha1, sha256).</p><p>For HMAC (hmac-sha256), you must specify an integrity key and its size.</p> <p><b>--integrity-bitmap-mode</b>, <b>-B</b></p>
<p>Use alternate bitmap mode (available since Linux kernel 5.2), where dm-integrity uses a bitmap instead of a journal. If a bit in the bitmap is 1, the corresponding region’s data and integrity tags are not synchronized - if the machine crashes, the unsynchronized regions will be recalculated. The bitmap mode is faster than the journal mode because we don’t have to write the data twice. However, it is also less reliable because if data corruption happens when the machine crashes, it may not be detected.</p>
<p><b>--integrity-inline</b></p>
<p>Store integrity tags in hardware sector integrity fields. The device must support sectors with additional protection information (PI, also known as DIF - data integrity field) of the requested size. Another storage subsystem must not use the additional field (the device must present a &quot;nop&quot; profile in the kernel). Note that some devices must be reformatted at a low level to support this option; for NVMe devices, see <a href="/docs/linux/man/1-nvme/">nvme</a>(1) id-ns LBA profiles.</p><p>No journal or bitmap is used in this mode. The device should operate with native speed (without any overhead).</p>
<p>This option is available since the Linux kernel version 6.11.</p> <p><b>--integrity-key-file</b> <i>file</i></p>
<p>The file with the integrity key.</p>
<p><b>--integrity-key-size</b> <i>bytes</i></p>
<p>The size of the data integrity key. Maximum is 4096 bytes.</p>
<p><b>--integrity-no-journal</b>, <b>-D</b></p>
<p>Disable the journal for the integrity device.</p>
<p><b>--integrity-recalculate</b></p>
<p>Automatically recalculate integrity tags in the kernel on activation. The device can be used during automatic integrity recalculation, but becomes fully integrity protected only after the background operation is finished.</p><p>The primary intended use case is to skip initialization (wiping) of the data device after the initial format (see --no-wipe option). This parameter can be used for activation, then the kernel will recalculate integrity tags in the background. The integrity superblock contains a device offset that indicates the boundary to which the integrity tags are already updated. You can check this offset with the dump command.</p> <p><b>--integrity-recalculate-reset</b></p>
<p>Restart recalculation from the beginning of the device. It can be used to change the integrity checksum function. Note, it does not change the tag length. This option is available since the Linux kernel version 5.13.</p>
<p><b>--integrity-recovery-mode</b>, <b>-R</b></p>
<p>Recovery mode (no journal, no tag checking).</p>
<p><b>--interleave-sectors</b> <i>sectors</i></p>
<p>The number of interleaved sectors.</p>
<p><b>--journal-commit-time</b> <i>ms</i></p>
<p>Commit time in milliseconds. The journal is written when this time passes (and no explicit flush operation was issued).</p>
<p><b>--journal-crypt</b> <i>algorithm</i></p>
<p>Encryption algorithm for the journal data area. You can use a block cipher here, such as cbc-aes or a stream cipher, for example, chacha20 or ctr-aes.</p><p>The journal encryption options are only intended for testing. Using journal encryption does not make sense without encryption of the data.</p> <p><b>--journal-crypt-key-file</b> <i>file</i></p>
<p>The file with the journal encryption key.</p>
<p><b>--journal-crypt-key-size</b> <i>bytes</i></p>
<p>The size of the journal encryption key. Maximum is 4096 bytes.</p>
<p><b>--journal-integrity</b> <i>algorithm</i></p>
<p>Integrity algorithm for the journal area. See --integrity option for detailed specification.</p>
<p><b>--journal-integrity-key-file</b> <i>file</i></p>
<p>The file with the integrity key.</p>
<p><b>--journal-integrity-key-size</b> <i>bytes</i></p>
<p>The size of the journal integrity key. Maximum is 4096 bytes.</p>
<p><b>--journal-size</b>, <b>-j</b> <i>bytes</i></p>
<p>Size of the journal.</p>
<p><b>--journal-watermark</b> <i>percent</i></p>
<p>Journal watermark in percent. When the journal size exceeds this watermark, the journal flush will be started.</p>
<p><b>--no-wipe</b></p>
<p>Do not wipe the device after formatting. A device that is not initially wiped will contain invalid checksums.</p>
<p><b>--progress-frequency</b> <i>seconds</i></p>
<p>Print a separate line every &lt;seconds&gt; with wipe progress.</p>
<p><b>--progress-json</b></p>
<p>Prints wipe progress data in JSON format, which is suitable mostly for machine processing. It prints a separate line every half second (or based on --progress-frequency value). The JSON output looks as follows during wipe progress (except it’s a compact single line):</p> <pre>{
  &quot;device&quot;:&quot;/dev/sda&quot;,      // backing device or file
  &quot;device_bytes&quot;:&quot;8192&quot;,    // bytes wiped so far
  &quot;device_size&quot;:&quot;44040192&quot;, // total bytes to wipe
  &quot;speed&quot;:&quot;126877696&quot;,      // calculated speed in bytes per second (based on progress so far)
  &quot;eta_ms&quot;:&quot;2520012&quot;,       // estimated time to finish wipe in milliseconds
  &quot;time_ms&quot;:&quot;5561235&quot;       // total time spent wiping device in milliseconds
}</pre> <p>Note on numbers in JSON output: Due to JSON parsers' limitations, all numbers are represented in a string format due to the need for full 64-bit unsigned integers.</p> <p><b>--sector-size</b>, <b>-s</b> <i>bytes</i></p>
<p>Sector size (power of two: 512, 1024, 2048, 4096).</p>
<p><b>--tag-size</b>, <b>-t</b> <i>bytes</i></p>
<p>Size of the integrity tag per-sector (here, the integrity function will store the authentication tag).</p><p>The size can be smaller than the output size of the hash function; in that case, only part of the hash will be stored.</p> <p><b>--usage</b></p>
<p>Show short option help.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Print more information on command execution.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show the program version.</p>
<p><b>--wipe</b></p>
<p>Wipe the newly allocated area after resizing to a bigger size. If this flag is not set, checksums will be calculated for previously stored data in the newly allocated area.</p> <h2>LEGACY COMPATIBILITY OPTIONS</h2>
<p>Do not use these options until you need compatibility with a specific old kernel.</p>
<p><b>--integrity-legacy-padding</b></p>
<p>Use inefficient legacy padding.</p>
<p><b>--integrity-legacy-hmac</b></p>
<p>Use old flawed HMAC calculation (also does not protect superblock).</p>
<p><b>--integrity-legacy-recalculate</b></p>
<p>Allow insecure recalculating of volumes with HMAC keys (recalculation offset in superblock is not protected).</p> <h2>RETURN CODES</h2>
<p>Integritysetup returns <b>0</b> on success and a non-zero value on error.</p>
<p>Error codes are: <b>1</b> wrong parameters, <b>2</b> no permission, <b>3</b> out of memory, <b>4</b> wrong device specified, <b>5</b> device already exists or device is busy.</p> <h2>NOTES</h2>
<p>Format and activation of an integrity device always require superuser privilege because the superblock is calculated and handled in the dm-integrity kernel target.</p> <h2>EXAMPLES</h2>
<p>Format the device with default standalone mode (CRC32C):</p>
<p><b>integritysetup format &lt;device&gt;</b></p>
<p>Open the device with default parameters:</p>
<p><b>integritysetup open &lt;device&gt; test</b></p>
<p>Format the device in standalone mode for use with HMAC(SHA256):</p>
<p><b>integritysetup format &lt;device&gt; --tag-size 32 --integrity hmac-sha256 --integrity-key-file &lt;keyfile&gt; --integrity-key-size &lt;key_bytes&gt;</b></p>
<p>Open (activate) the device with HMAC(SHA256) and HMAC key in file:</p>
<p><b>integritysetup open &lt;device&gt; test --integrity hmac-sha256 --integrity-key-file &lt;keyfile&gt; --integrity-key-size &lt;key_bytes&gt;</b></p>
<p>Dump dm-integrity superblock information:</p>
<p><b>integritysetup dump &lt;device&gt;</b></p> <h2>DM-INTEGRITY ON-DISK FORMAT</h2>
<p>The on-disk format specification is available on the <i>DMIntegrity</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/DMIntegrity&gt; page.</p> <h2>AUTHORS</h2>
<p>The integritysetup tool is written by <i>Milan Broz</i> &lt;gmazyland@gmail.com&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
