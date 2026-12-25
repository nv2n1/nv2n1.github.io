---
title: "veritysetup(8)"
name: "veritysetup"
section: "8"
letter: "v"
url: "/docs/linux/man/8-veritysetup/"
description: "veritysetup – utility for configuring and managing dm-verity devices"
---

<p>veritysetup – utility for configuring and managing dm-verity devices</p> <h2>SYNOPSIS</h2>
<pre><code>veritysetup &lt;action&gt; [&lt;options&gt;] &lt;action
    args&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>Veritysetup</b> is a utility for configuring and managing kernel <b>dm-verity</b> devices.</p>
<p>Kernel device-mapper <b>dm-verity</b> target provides read-only transparent data integrity protection of block devices.</p>
<p>When you configure the <b>dm-verity</b> device, veritysetup creates a new mapping that applications can access like any regular storage device. The kernel performs the verification transparently by comparing each block against pre-computed cryptographic hashes. The verification uses a Merkle tree and happens transparently at the kernel level without affecting applications.</p>
<p>Verity devices can be activated during boot through <b><a href="/docs/linux/man/5-veritytab/">veritytab</a></b>(5), which is part of <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1).</p> <h2>BASIC ACTIONS</h2>
<p>Veritysetup supports these operations:</p> <h3>FORMAT</h3>
<p><b>format &lt;data_device&gt; &lt;hash_device&gt;</b></p>
<p>Calculates and permanently stores hash verification data for the data_device. Hash area can be located on the same device after data, if specified by --hash-offset option.</p>
<p>You need to provide the root hash string for device verification or activation. Root hash must be trusted.</p>
<p>The data or hash device argument can be a block device or a file image. If the hash device path doesn’t exist, it will be created as a file.</p>
<p><b>&lt;options&gt;</b> can be [--hash, --no-superblock, --format, --data-block-size, --hash-block-size, --data-blocks, --hash-offset, --salt, --uuid, --root-hash-file].</p>
<p>If option --root-hash-file is used, the root hash is stored in hex-encoded text format in &lt;path&gt;.</p> <h3>OPEN</h3>
<p><b>open &lt;data_device&gt; &lt;name&gt; &lt;hash_device&gt; &lt;root_hash&gt;</b> <br/> <b>open &lt;data_device&gt; &lt;name&gt; &lt;hash_device&gt; --root-hash-file &lt;path&gt;</b> <br/> create &lt;name&gt; &lt;data_device&gt; &lt;hash_device&gt; &lt;root_hash&gt; (OBSOLETE syntax)</p>
<p>Creates a mapping with &lt;name&gt; backed by device &lt;data_device&gt; and using &lt;hash_device&gt; for in-kernel verification.</p>
<p>The &lt;root_hash&gt; is a hexadecimal string.</p>
<p><b>&lt;options&gt;</b> can be [--hash-offset, --no-superblock, --ignore-corruption or --restart-on-corruption, --panic-on-corruption, --ignore-zero-blocks, --check-at-most-once, --root-hash-signature, --root-hash-file, --use-tasklets, --shared].</p>
<p>If option --root-hash-file is used, the root hash is read from &lt;path&gt; instead of the command line parameter. Expects hex-encoded text, without a terminating newline.</p>
<p>If --no-superblock is used, you must use the same options as in the initial format operation.</p> <h3>VERIFY</h3>
<p><b>verify &lt;data_device&gt; &lt;hash_device&gt; &lt;root_hash&gt;</b> <br/> <b>verify &lt;data_device&gt; &lt;hash_device&gt; --root-hash-file &lt;path&gt;</b></p>
<p>Verifies data on data_device using hash blocks stored on hash_device.</p>
<p>This command performs userspace verification; no kernel device is created.</p>
<p>The &lt;root_hash&gt; is a hexadecimal string.</p>
<p>If option --root-hash-file is used, the root hash is read from &lt;path&gt; instead of the command line parameter. Expects hex-encoded text, without a terminating newline.</p>
<p><b>&lt;options&gt;</b> can be [--hash-offset, --no-superblock, --root-hash-file].</p>
<p>If --no-superblock is used, you must use the same options as in the initial format operation.</p> <h3>CLOSE</h3>
<p><b>close &lt;name&gt;</b> <br/> remove &lt;name&gt; (OBSOLETE syntax)</p>
<p>Removes existing mapping &lt;name&gt;.</p>
<p><b>&lt;options&gt;</b> can be [--deferred] or [--cancel-deferred].</p> <h3>STATUS</h3>
<p><b>status &lt;name&gt;</b></p>
<p>Reports status for the active verity mapping &lt;name&gt;.</p> <h3>DUMP</h3>
<p><b>dump &lt;hash_device&gt;</b></p>
<p>Report parameters of the verity device from the on-disk stored superblock.</p>
<p><b>&lt;options&gt;</b> can be [--hash-offset].</p> <h2>OPTIONS</h2>
<p><b>--batch-mode</b>, <b>-q</b></p>
<p>Do not ask for confirmation.</p>
<p><b>--cancel-deferred</b></p>
<p>Cancels a previously configured deferred device removal in the <b>close</b> command.</p>
<p><b>--check-at-most-once</b></p>
<p>Instruct the kernel to verify blocks only once they are read from the data device, rather than every time.</p><p><b>WARNING:</b> It provides a reduced level of security because only offline tampering of the data device’s content will be detected, not online tampering.</p> <p><b>--data-blocks</b> <i>blocks</i></p>
<p>Size of the data device used in verification. If not specified, the whole device is used.</p>
<p><b>--data-block-size</b> <i>bytes</i></p>
<p>Used block size for the data device. Maximum is the page size used by the kernel.</p>
<p><b>--debug</b></p>
<p>Run in debug mode with full diagnostic logs. Debug output lines are always prefixed by <b>#</b>.</p>
<p><b>--deferred</b></p>
<p>Defers device removal in the <b>close</b> command until the last user closes it.</p>
<p><b>--error-as-corruption</b></p>
<p>Handle device I/O errors the same as data corruption. This option must be combined with --restart-on-corruption or --panic-on-corruption.</p>
<p><b>--fec-device</b> <i>device</i></p>
<p>Use forward error correction (FEC) to recover from corruption if hash verification fails. Use encoding data from the specified device.</p><p>The FEC device argument can be a block device or a file image. For format, if the FEC device path doesn’t exist, it will be created as a file.</p>
<p>Block sizes for data and hash devices must match. Also, if the verity data_device is encrypted, the fec_device should be too.</p>
<p>FEC calculation covers data, hash area, and optional foreign metadata stored on the same device as the hash tree (additional space after the hash area). The size of this optional additional area protected by FEC is calculated from image sizes, so you must use the same images for activation.</p>
<p>If the hash device is in a separate image, metadata covers the entire image after the hash area.</p>
<p>The metadata ends on the FEC area offset if the hash and FEC device are in the image.</p> <p><b>--fec-offset</b> <i>bytes</i></p>
<p>This is the offset, in bytes, from the start of the FEC device to the beginning of the encoding data.</p>
<p><b>--fec-roots</b> <i>number</i></p>
<p>Number of generator roots. This equals the number of parity bytes in the encoding data. In RS(M, N) encoding, the number of roots is M-N. M is 255, and M-N is between 2 and 24 (including).</p>
<p><b>--format</b> <i>number</i></p>
<p>Specifies the hash version type. Format type 0 is the original Chrome OS version. Format type 1 is the current version.</p>
<p><b>--hash</b> <i>hash</i></p>
<p>Hash algorithm for dm-verity. For default, see --help option.</p>
<p><b>--hash-block-size</b> <i>bytes</i></p>
<p>Used block size for the hash device. Maximum is the page size used by the kernel.</p>
<p><b>--hash-offset</b> <i>bytes</i></p>
<p>Offset of hash area/superblock on hash_device. Value must be aligned with the disk sector offset.</p>
<p><b>--help</b>, <b>-?</b></p>
<p>Show help text and default parameters.</p>
<p><b>--ignore-corruption</b>, <b>--restart-on-corruption</b>, <b>--panic-on-corruption</b></p>
<p>Defines what to do if a data integrity problem (data corruption) is detected.</p><p>Without these options, the kernel fails the I/O operation with an I/O error. With --ignore-corruption option, the corruption is only logged. With --restart-on-corruption or --panic-on-corruption, the kernel is restarted (panicked) immediately. (You have to provide a way to avoid restart loops.)</p>
<p>Use these options only for very specific cases.</p> <p><b>--ignore-zero-blocks</b></p>
<p>Instruct the kernel not to verify blocks expected to contain zeroes and always directly return zeroes instead.</p><p>Use this option only in very specific cases.</p> <p><b>--no-superblock</b></p>
<p>Create or use dm-verity without a permanent on-disk superblock.</p>
<p><b>--root-hash-file</b> <i>file</i>*</p>
<p>Path to file with stored root hash in hex-encoded text.</p>
<p><b>--root-hash-signature</b> <i>file</i>*</p>
<p>A path to the root hash signature file used to verify the root hash (in kernel). This feature requires a Linux kernel version 5.4 or more recent.</p>
<p><b>--salt=hex string</b></p>
<p>Salt used for formatting or verification. Format is a hexadecimal string.</p>
<p><b>--shared</b></p>
<p>Allows the data device to be used in shared mode. The data device is not checked for exclusive access before the device activation and may be mapped in multiple verity mappings.</p>
<p><b>--usage</b></p>
<p>Show short option help.</p>
<p><b>--use-tasklets</b></p>
<p>Try to use kernel tasklets in the dm-verity driver for performance reasons. This option is available since Linux kernel version 6.0.</p>
<p><b>--uuid</b> <i>UUID</i></p>
<p>Use the provided UUID for the format command instead of generating a new one.</p><p>The UUID must be provided in standard UUID format, e.g., 12345678-1234-1234-1234-123456789abc.</p> <p><b>--verbose</b>, <b>-v</b></p>
<p>Print more information on command execution.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show the program version.</p> <h2>RETURN CODES</h2>
<p>Veritysetup returns <b>0</b> on success and a non-zero value on error.</p>
<p>Error codes are: <b>1</b> wrong parameters, <b>2</b> no permission, <b>3</b> out of memory, <b>4</b> wrong device specified, <b>5</b> device already exists or device is busy.</p> <h2>EXAMPLES</h2>
<p><b>veritysetup --data-blocks=256 format &lt;data_device&gt; &lt;hash_device&gt;</b></p>
<p>Calculates and stores verification data on hash_device for the first 256 blocks (of block size). If hash_device does not exist, it is created (as a file image).</p>
<p><b>veritysetup format --root-hash-file &lt;path&gt; &lt;data_device&gt; &lt;hash_device&gt;</b></p>
<p>Calculates and stores verification data on hash_device for the whole data_device, and stores the root hash as hex-encoded text in &lt;path&gt;.</p>
<p><b>veritysetup --data-blocks=256 --hash-offset=1052672 format &lt;device&gt; &lt;device&gt;</b></p>
<p>Verification data (hashes) is stored on the same device as data (starting at hash-offset). Hash offset must be greater than the number of blocks in the data area.</p>
<p><b>veritysetup --data-blocks=256 --hash-offset=1052672 create test-device &lt;device&gt; &lt;device&gt; &lt;root_hash&gt;</b></p>
<p>Activates the verity device named test-device. Options --data-blocks and --hash-offset are the same as in the format command. The &lt;root_hash&gt; was calculated in the format command.</p>
<p><b>veritysetup --data-blocks=256 --hash-offset=1052672 verify &lt;data_device&gt; &lt;hash_device&gt; &lt;root_hash&gt;</b></p>
<p>Verifies device without activation (in userspace).</p>
<p><b>veritysetup --data-blocks=256 --hash-offset=1052672 --root-hash-file &lt;path&gt; verify &lt;data_device&gt; &lt;hash_device&gt;</b></p>
<p>Verifies device without activation (in userspace). Root hash is passed via file rather than inline.</p>
<p><b>veritysetup --fec-device=&lt;fec_device&gt; --fec-roots=10 format &lt;data_device&gt; &lt;hash_device&gt;</b></p>
<p>Calculates and stores verification and encoding data for the data_device.</p> <h2>DM-VERITY ON-DISK SPECIFICATION</h2>
<p>The on-disk format specification is available on the <i>DMVerity</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/DMVerity&gt; page.</p> <h2>AUTHORS</h2>
<p>The first implementation of veritysetup was written by Chrome OS authors.</p>
<p>This version is based on verification code written by <i>Mikulas Patocka</i> &lt;mpatocka@redhat.com&gt; and rewritten for libcryptsetup by <i>Milan Broz</i> &lt;gmazyland@gmail.com&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
