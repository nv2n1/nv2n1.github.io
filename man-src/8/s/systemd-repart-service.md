---
title: "systemd-repart.service(8)"
name: "systemd-repart-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-repart-service/"
description: "systemd-repart, systemd-repart.service – Automatically grow and add partitions, and generate disk images (DDIs)"
---

<p>systemd-repart, systemd-repart.service – Automatically grow and add partitions, and generate disk images (DDIs)</p> <h2>SYNOPSIS</h2>
<p>systemd-repart [OPTIONS...] [BLOCKDEVICE]</p><p>systemd-repart.service</p><h2>DESCRIPTION</h2>
<p><b>systemd-repart</b> creates partition tables, and adds or grows partitions, based on the configuration files described in <b>repart.d</b>(5). It operates on the block device or file image specified on the command line.</p>
<p><b>systemd-repart</b> is used when <i>building</i> OS images, and also when <i>deploying</i> images to automatically adjust them, during boot, to the system they are running on. This way the image can be minimal in size and may be augmented automatically at boot, taking possession of the disk space available.</p>
<p>If invoked with no arguments, <b>systemd-repart</b> operates on the block device backing the root file system partition of the running OS, thus adding and growing partitions of the booted OS itself. When called in the initrd, it operates on the block device backing /sysroot/ instead, i.e. on the block device the system will soon transition into. If <i>--image=</i> is used, it will operate on the specified device or image file. The systemd-repart.service service is generally run at boot in the initrd, in order to augment the partition table of the OS before its partitions are mounted.</p>
<p>If the block device is specified as &quot;-&quot; (or as an empty string), <b>systemd-repart</b> will not operate on any block device or image file, and instead determine and output the minimum disk/image size for the specified partition configuration, taking all configured size constraints into account.</p>
<p><b>systemd-repart</b> operations are mostly incremental: it grows existing partitions or adds new ones, but does not shrink, delete, or move existing partitions. The service is intended to be run on every boot, but when it detects that the partition table already matches the installed repart.d/*.conf configuration files, it executes no operation.</p>
<p>The following use cases are among those covered:</p>

<p>•The root partition may be grown to cover the whole available disk space.</p>

<p>•A /home/, swap, or /srv/ partition can be added.</p>

<p>•A second (or third, ...) root partition may be added, to cover A/B style setups where a second version of the root file system is alternatingly used for implementing update schemes. The deployed image would carry only a single partition (&quot;A&quot;) but on first boot a second partition (&quot;B&quot;) for this purpose is automatically created.</p>
<p>The algorithm executed by <b>systemd-repart</b> is roughly as follows:</p>

<p>1.The repart.d/*.conf configuration files are loaded and parsed, and ordered by filename (without the directory prefix). For each configuration file, drop-in files are loaded from directories with same name as the configuration file with the suffix &quot;.d&quot; added.</p>

<p>2.The partition table on the block device is loaded and parsed, if present.</p>

<p>3.The existing partitions in the partition table are matched with the repart.d/*.conf files by GPT partition type UUID. The first existing partition of a specific type is assigned the first configuration file declaring the same type. The second existing partition of a specific type is then assigned the second configuration file declaring the same type, and so on. After this iterative assigning is complete, any existing partitions that have no matching configuration file are considered &quot;foreign&quot; and left as they are. And any configuration files for which no partition was matched are treated as requests to create a partition.</p>

<p>4.Partitions that shall be created are now allocated on the disk, taking the size constraints and weights declared in the configuration files into account. Free space is used within the limits set by size and padding requests. In addition, existing partitions that should be grown are grown. New partitions are always appended to the end of the partition table, taking the first partition table slot whose index is greater than the indexes of all existing partitions. Partitions are never reordered and thus partition numbers remain stable. When partitions are created, they are placed in the smallest area of free space that is large enough to satisfy the size and padding limits. This means that partitions might have different order on disk than in the partition table. Note that this allocation happens in memory only, the partition table on disk is not updated yet.</p>

<p>5.All existing partitions for which configuration files exist and which currently have no GPT partition label set will be assigned a label, either explicitly configured in the configuration or — if that's missing — derived automatically from the partition type. The same is done for all partitions that are newly created. These assignments are done in memory only, too, the disk is not updated yet.</p>

<p>6.Similarly, all existing partitions for which configuration files exist and which currently have an all-zero identifying UUID will be assigned a new UUID. This UUID is cryptographically hashed from a common seed value together with the partition type UUID (and a counter in case multiple partitions of the same type are defined), see below. The same is done for all partitions that are created anew. These assignments are done in memory only, too, the disk is not updated yet.</p>

<p>7.Similarly, if the disk's volume UUID is all zeroes it is also initialized, also cryptographically hashed from the same common seed value. This is done in memory only too.</p>

<p>8.The disk space assigned to new partitions (i.e. what was previously free space) is now erased. Specifically, all file system signatures are removed, and if the device supports it, the <b>BLKDISCARD</b> I/O control command is issued to inform the hardware that the space is now empty. In addition any &quot;padding&quot; between partitions and at the end of the device is similarly erased.</p>

<p>9.The new partition table is finally written to disk. The kernel is asked to reread the partition table.</p>
<p>As an exception to the normal incremental operation, when called in a special &quot;factory reset&quot; mode, <b>systemd-repart</b> may be used to erase existing partitions to reset an installation back to vendor defaults. This mode of operation is used when either the <b>--factory-reset=yes</b> switch is passed on the tool's command line, or the <b>systemd.factory_reset=yes</b> option is specified on the kernel command line, or the <i>FactoryResetRequest</i> EFI variable (vendor UUID <b>8cf2644b-4b0b-428f-9387-6d876050dc67</b>) is set to &quot;yes&quot;. It alters the algorithm above slightly: between the 3rd and the 4th step above any partition marked explicitly via the <i>FactoryReset=</i> boolean is deleted, and the algorithm restarted, thus immediately re-creating these partitions anew empty.</p>
<p>Note that <b>systemd-repart</b> by default only changes partition tables, it does not create or resize any file systems within these partitions, unless the <i>Format=</i> configuration option is specified. Also note that there are also separate mechanisms available for this purpose, for example <b><a href="/docs/linux/man/8-systemd-growfs/">systemd-growfs</a></b>(8) and <b>systemd-makefs</b>.</p>
<p>The UUIDs identifying the new partitions created (or assigned to existing partitions that have no UUID yet), as well as the disk as a whole are hashed cryptographically from a common seed value. This seed value is usually the <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5) of the system, so that the machine ID reproducibly determines the UUIDs assigned to all partitions. If the machine ID cannot be read (or the user passes <b>--seed=random</b>, see below) the seed is generated randomly instead, so that the partition UUIDs are also effectively random. The seed value may also be set explicitly, formatted as UUID via the <b>--seed=</b> option. By hashing these UUIDs from a common seed images prepared with this tool become reproducible and the result of the algorithm above deterministic.</p>
<p>The positional argument should specify the block device or a regular file to operate on. If <b>--empty=create</b> is specified, the specified path is created as regular file, which is useful for generating disk images from scratch.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--dry-run=</b></p>
<p>Takes a boolean. If this switch is not specified, <b>--dry-run=yes</b> is the implied default. Controls whether systemd-repart executes the requested re-partition operations or whether it should only show what it would do. Unless <b>--dry-run=no</b> is specified systemd-repart will not actually touch the device's partition table.</p><p>Added in version 245.</p> <p><b>--empty=</b></p>
<p>Takes one of &quot;refuse&quot;, &quot;allow&quot;, &quot;require&quot;, &quot;force&quot; or &quot;create&quot;. Controls how to operate on block devices that are entirely empty, i.e. carry no partition table/disk label yet. If this switch is not specified, the implied default is &quot;refuse&quot;.</p><p>If &quot;refuse&quot; <b>systemd-repart</b> requires that the block device it shall operate on already carries a partition table and refuses operation if none is found. If &quot;allow&quot; the command will extend an existing partition table or create a new one if none exists. If &quot;require&quot; the command will create a new partition table if none exists so far, and refuse operation if one already exists. If &quot;force&quot; it will create a fresh partition table unconditionally, erasing the disk fully in effect. If &quot;force&quot; no existing partitions will be taken into account or survive the operation. Hence: use with care, this is a great way to lose all your data. If &quot;create&quot; a new loopback file is create under the path passed via the device node parameter, of the size indicated with <b>--size=</b>, see below.</p>
<p>Added in version 245.</p> <p><b>--discard=</b></p>
<p>Takes a boolean. If this switch is not specified ,<b>--discard=yes</b> is the implied default. Controls whether to issue the <b>BLKDISCARD</b> I/O control command on the space taken up by any added partitions or on the space in between them. Usually, it is a good idea to issue this request since it tells the underlying hardware that the covered blocks shall be considered empty, improving performance. If operating on a regular file instead of a block device node, a sparse file is generated.</p><p>Added in version 245.</p> <p><b>--size=</b></p>
<p>Takes a size in bytes, using the usual K, M, G, T suffixes, or the special value &quot;auto&quot;. If used the specified device node path must refer to a regular file, which is then grown to the specified size if smaller, before any change is made to the partition table. If specified as &quot;auto&quot; the minimal size for the disk image is automatically determined (i.e. the minimal sizes of all partitions are summed up, taking space for additional metadata into account). This switch is not supported if the specified node is a block device. This switch has no effect if the file is already as large as the specified size or larger. The specified size is implicitly rounded up to multiples of 4096. When used with <b>--empty=create</b> this specifies the initial size of the loopback file to create.</p><p>The <b>--size=auto</b> option takes the sizes of pre-existing partitions into account. However, it does not accommodate for partition tables that are not tightly packed: the configured partitions might still not fit into the backing device if empty space exists between pre-existing partitions (or before the first partition) that cannot be fully filled by partitions to grow or create.</p>
<p>Also note that the automatic size determination does not take files or directories specified with <b>CopyFiles=</b> into account: operation might fail if the specified files or directories require more disk space then the configured per-partition minimal size limit.</p>
<p>Added in version 246.</p> <p><b>--factory-reset=</b></p>
<p>Takes boolean. If this switch is not specified, <b>--factory-reset=no</b> is the implied default. Controls whether to operate in &quot;factory reset&quot; mode, see above. If set to true this will remove all existing partitions marked with <i>FactoryReset=</i> set to yes early while executing the re-partitioning algorithm. Use with care, this is a great way to lose all your data. Note that partition files need to explicitly turn <i>FactoryReset=</i> on, as the option defaults to off. If no partitions are marked for factory reset this switch has no effect. Note that there are two other methods to request factory reset operation: via the kernel command line and via an EFI variable, see above.</p><p>Added in version 245.</p> <p><b>--can-factory-reset</b></p>
<p>If this switch is specified the disk is not re-partitioned. Instead it is determined if any existing partitions are marked with <i>FactoryReset=</i>. If there are the tool will exit with exit status zero, otherwise non-zero. This switch may be used to quickly determine whether the running system supports a factory reset mechanism built on <b>systemd-repart</b>.</p><p>Added in version 245.</p> <p><b>--root=</b></p>
<p>Takes a path to a directory to use as root file system when searching for repart.d/*.conf files, for the machine ID file to use as seed and for the <i>CopyFiles=</i> and <i>CopyBlocks=</i> source files and directories. By default when invoked on the regular system this defaults to the host's root file system /. If invoked from the initrd this defaults to /sysroot/, so that the tool operates on the configuration and machine ID stored in the root file system later transitioned into itself.</p><p>See <b>--copy-source=</b> for a more restricted option that only affects <i>CopyFiles=</i>.</p>
<p>Added in version 245.</p> <p><b>--image=</b></p>
<p>Takes a path to a disk image file or device to mount and use in a similar fashion to <b>--root=</b>, see above.</p><p>Added in version 249.</p> <p><b>--image-policy=</b><b></b><i>policy</i></p>
<p>Takes an image policy string as argument, as per <b><a href="/docs/linux/man/7-systemd-image-policy/">systemd.image-policy</a></b>(7). The policy is enforced when operating on the disk image specified via <b>--image=</b>, see above. If not specified, defaults to the &quot;*&quot; policy, i.e. all recognized file systems in the image are used.</p>
<p><b>--seed=</b></p>
<p>Takes a UUID as argument or the special value <b>random</b>. If a UUID is specified the UUIDs to assign to partitions and the partition table itself are derived via cryptographic hashing from it. If not specified, it is attempted to read the machine ID from the host (or more precisely, the root directory configured via <b>--root=</b>) and use it as seed instead, falling back to a randomized seed otherwise. Use <b>--seed=random</b> to force a randomized seed. Explicitly specifying the seed may be used to generated strictly reproducible partition tables.</p><p>Added in version 245.</p> <p><b>--pretty=</b></p>
<p>Takes a boolean argument. If this switch is not specified, it defaults to on when called from an interactive terminal and off otherwise. Controls whether to show a user friendly table and graphic illustrating the changes applied.</p><p>Added in version 245.</p> <p><b>--definitions=</b></p>
<p>Takes a file system path. If specified the *.conf files are read from the specified directory instead of searching in /usr/lib/repart.d/*.conf, /etc/repart.d/*.conf, /run/repart.d/*.conf.</p><p>This parameter can be specified multiple times.</p>
<p>Added in version 245.</p> <p><b>--key-file=</b></p>
<p>Takes a file system path. Configures the encryption key to use when setting up LUKS2 volumes configured with the <i>Encrypt=key-file</i> setting in partition files. Should refer to a regular file containing the key, or an <b>AF_UNIX</b> stream socket in the file system. In the latter case, a connection is made to it and the key read from it. If this switch is not specified, and no <i>KeyFile=</i> is specified in the partition file, the empty key (i.e. zero length key) is used. This behaviour is useful for setting up encrypted partitions during early first boot that receive their user-supplied password only in a later setup step.</p><p>Added in version 247.</p> <p><b>--private-key=</b></p>
<p>Takes a file system path or an engine or provider specific designation. Configures the signing key to use when creating verity signature partitions with the <i>Verity=signature</i> setting in partition files.</p><p>Added in version 252.</p> <p><b>--private-key-source=</b></p>
<p>Takes one of &quot;file&quot;, &quot;engine&quot; or &quot;provider&quot;. In the latter two cases, it is followed by the name of a provider or engine, separated by colon, that will be passed to OpenSSL's &quot;engine&quot; or &quot;provider&quot; logic. Configures how to load the private key to use when creating verity signature partitions with the <i>Verity=signature</i> setting in partition files.</p><p>Added in version 256.</p> <p><b>--certificate=</b></p>
<p>Takes a file system path or a provider specific designation. Configures the PEM encoded X.509 certificate to use when creating verity signature partitions with the <i>Verity=signature</i> setting in partition files.</p><p>Added in version 252.</p> <p><b>--certificate-source=</b></p>
<p>Takes one of &quot;file&quot;, or &quot;provider&quot;. In the latter case, it is followed by the name of a provider, separated by colon, that will be passed to OpenSSL's &quot;provider&quot; logic. Configures how to load the X.509 certificate to use when creating verity signature partitions with the <i>Verity=signature</i> setting in partition files.</p><p>Added in version 257.</p> <p><b>--join-signature=</b></p>
<p>Specifies a colon-separated tuple with a hex-encoded top-level Verity hash of a <i>Verity=hash</i> partition as first element, and a PKCS7 signature of the roothash as a path to a DER-encoded signature file, or as an ASCII base64 string encoding of a DER-encoded signature prefixed by &quot;base64:&quot;. To be used on a pre-existing image that was created with a parameter such as <b>--defer-partitions=root-verity-sig</b>, in order to allow implementing offline signing of the verity signature partition.</p><p>This is an alternative to online signing using parameters such as <b>--private-key=</b>, for build systems where the private key for production signing is not available in the same context where content is created.</p>
<p>Added in version 258.</p> <p><b>--tpm2-device=</b>, <b>--tpm2-pcrs=</b></p>
<p>Configures the TPM2 device and list of PCRs to use for LUKS2 volumes configured with the <i>Encrypt=tpm2</i> option. These options take the same parameters as the identically named options to <b><a href="/docs/linux/man/1-systemd-cryptenroll/">systemd-cryptenroll</a></b>(1) and have the same effect on partitions where TPM2 enrollment is requested.</p><p>Added in version 248.</p> <p><b>--tpm2-device-key=</b><b></b><i>PATH</i>, <b>--tpm2-seal-key-handle=</b><b></b><i>HANDLE</i></p>
<p>Configures a TPM2 SRK key to bind encryption to. See <b><a href="/docs/linux/man/1-systemd-cryptenroll/">systemd-cryptenroll</a></b>(1) for details on this option.</p><p>Added in version 255.</p> <p><b>--tpm2-public-key=</b><b></b><i>PATH</i>, <b>--tpm2-public-key-pcrs=</b><b></b><i>PCR</i><i>[+PCR...]</i></p>
<p>Configures a TPM2 signed PCR policy to bind encryption to. See <b><a href="/docs/linux/man/1-systemd-cryptenroll/">systemd-cryptenroll</a></b>(1) for details on these two options.</p><p>Added in version 252.</p> <p><b>--tpm2-pcrlock=</b><b></b><i>PATH</i></p>
<p>Configures a TPM2 pcrlock policy to bind encryption to. See <b><a href="/docs/linux/man/1-systemd-cryptenroll/">systemd-cryptenroll</a></b>(1) for details on this option.</p><p>Added in version 255.</p> <p><b>--split=</b><b></b><i>BOOL</i></p>
<p>Enables generation of split artifacts from partitions configured with <i>SplitName=</i>. If enabled, for each partition with <i>SplitName=</i> set, a separate output file containing just the contents of that partition is generated. The output filename consists of the loopback filename suffixed with the name configured with <i>SplitName=</i>. If the loopback filename ends with &quot;.raw&quot;, the suffix is inserted before the &quot;.raw&quot; extension instead.</p><p>Note that <b>--split</b> is independent from <b>--dry-run</b>. Even if <b>--dry-run</b> is enabled, split artifacts will still be generated from an existing image if <b>--split</b> is enabled.</p>
<p>Added in version 252.</p> <p><b>--include-partitions=</b><b></b><i>PARTITIONS</i>, <b>--exclude-partitions=</b><b></b><i>PARTITIONS</i></p>
<p>These options specify which partition types <b>systemd-repart</b> should operate on. If <b>--include-partitions=</b> is used, all partitions that are not specified are excluded. If <b>--exclude-partitions=</b> is used, all partitions that are specified are excluded. Both options take a comma separated list of GPT partition type UUIDs or identifiers (see <i>Type=</i> in <b>repart.d</b>(5)).</p><p>Added in version 253.</p> <p><b>--defer-partitions=</b><b></b><i>PARTITIONS</i></p>
<p>This option specifies for which partition types <b>systemd-repart</b> should defer. All partitions that are deferred using this option are still taken into account when calculating the sizes and offsets of other partitions, but are not actually written to the disk image. The net effect of this option is that if you run <b>systemd-repart</b> again without this option, the missing partitions will be added as if they had not been deferred the first time <b>systemd-repart</b> was executed.</p><p>Added in version 253.</p> <p><b>--defer-partitions-empty=yes</b></p>
<p>This is very similar to <b>--defer-partitions=</b> but automatically selects all partitions for deferral that have <b>Format=empty</b> set and do not configure a custom label, or which set <b>Label=_empty</b>. It may be used in conjunction with <b>--defer-partitions=</b> or <b>--defer-partitions-factory-reset=yes</b>, in which case all matching partitions are deferred.</p><p>Added in version 259.</p> <p><b>--defer-partitions-factory-reset=yes</b></p>
<p>This is very similar to <b>--defer-partitions=</b> but automatically selects all partitions for deferral that have <b>FactoryReset=yes</b> set. It may be used in conjunction with <b>--defer-partitions=</b> or <b>--defer-partitions-empty=yes</b>, in which case all matching partitions are deferred.</p><p>Added in version 259.</p> <p><b>--sector-size=</b><b></b><i>BYTES</i></p>
<p>This option allows configuring the sector size of the image produced by <b>systemd-repart</b>. It takes a value that is a power of &quot;2&quot; between &quot;512&quot; and &quot;4096&quot;. This option is useful when building images for disks that use a different sector size as the disk on which the image is produced.</p><p>Added in version 253.</p> <p><b>--grain-size=</b><b></b><i>BYTES</i></p>
<p>This option controls the partition alignment granularity used when placing partitions. It takes a power-of-2 value that is at least the sector size. All partition start offsets will be rounded up to a multiple of this value. Defaults to <b>MAX(4096, sector_size)</b>, matching the conventional 4 KiB alignment. Setting this to &quot;1M&quot; ensures proper alignment for modern storage devices even after small fixed-size partitions such as a verity signature partition.</p><p>Added in version 261.</p> <p><b>--architecture=</b><b></b><i>ARCH</i></p>
<p>This option allows overriding the architecture used for architecture specific partition types. For example, if set to &quot;arm64&quot; a partition type of &quot;root-x86-64&quot; referenced in repart.d/ drop-ins will be patched dynamically to refer to &quot;root-arm64&quot; instead. Takes one of &quot;alpha&quot;, &quot;arc&quot;, &quot;arm&quot;, &quot;arm64&quot;, &quot;ia64&quot;, &quot;loongarch64&quot;, &quot;mips-le&quot;, &quot;mips64-le&quot;, &quot;parisc&quot;, &quot;ppc&quot;, &quot;ppc64&quot;, &quot;ppc64-le&quot;, &quot;riscv32&quot;, &quot;riscv64&quot;, &quot;s390&quot;, &quot;s390x&quot;, &quot;tilegx&quot;, &quot;x86&quot; or &quot;x86-64&quot;.</p><p>Added in version 254.</p> <p><b>--offline=</b><b></b><i>BOOL</i></p>
<p>Instructs <b>systemd-repart</b> to build the image offline. Takes a boolean or &quot;auto&quot;. Defaults to &quot;auto&quot;. If enabled, the image is built without using loop devices. This is useful to build images unprivileged or when loop devices are not available. If disabled, the image is always built using loop devices. If &quot;auto&quot;, <b>systemd-repart</b> will build the image online if possible and fall back to building the image offline if loop devices are not available or cannot be accessed due to missing permissions.</p><p>Added in version 254.</p> <p><b>--copy-from=</b><b></b><i>PATH</i></p>
<p>Instructs <b>systemd-repart</b> to synthesize partition definitions from the partition table in the given image or device. This option can be specified multiple times to synthesize definitions from each of the given images or devices. The generated definitions will copy the partitions into the destination partition table. The copied partitions will have the same or a slightly larger size (partitions may be enlarged to align to the new grain or sector size), metadata and contents but might have a different partition number and might be located at a different offset in the destination partition table. These definitions can be combined with partition definitions read from regular partition definition files. The synthesized definitions take precedence over the definitions read from partition definition files.</p><p>Added in version 255.</p> <p><b>--copy-source=</b><b></b><i>PATH</i>, <b>-s</b> <i>PATH</i></p>
<p>Specifies a source directory all <i>CopyFiles=</i> source paths shall be considered relative to. This is similar to <b>--root=</b>, but exclusively applies to the <i>CopyFiles=</i> setting. If <b>--root=</b> and <b>--copy-source=</b> are used in combination the former applies as usual, except for <i>CopyFiles=</i> where the latter takes precedence.</p><p>Added in version 255.</p> <p><b>--make-ddi=</b><b></b><i>TYPE</i></p>
<p>Takes one of &quot;sysext&quot;, &quot;confext&quot; or &quot;portable&quot;. Generates a Discoverable Disk Image (DDI) for a system extension (sysext, see <b><a href="/docs/linux/man/8-systemd-sysext/">systemd-sysext</a></b>(8) for details), configuration extension (confext) or <b>Portable Services</b>[1]. The generated image will consist of a signed Verity &quot;erofs&quot; file system as root partition. In this mode of operation the partition definitions in /usr/lib/repart.d/*.conf and related directories are not read, and <b>--definitions=</b> is not supported, as appropriate definitions for the selected DDI class will be chosen automatically.</p><p>Must be used in conjunction with <b>--copy-source=</b> to specify the file hierarchy to populate the DDI with. The specified directory should contain an etc/ subdirectory if &quot;confext&quot; is selected. If &quot;sysext&quot; is selected it should contain either a usr/ or opt/ directory, or both. If &quot;portable&quot; is used a full OS file hierarchy can be provided.</p>
<p>This option implies <b>--empty=create</b>, <b>--size=auto</b> and <b>--seed=random</b> (the latter two can be overridden).</p>
<p>The private key and certificate for signing the DDI must be specified via the <b>--private-key=</b> and <b>--certificate=</b> switches.</p>
<p>Added in version 255.</p> <p><b>-S</b>, <b>-C</b>, <b>-P</b></p>
<p>Shortcuts for <b>--make-ddi=sysext</b>, <b>--make-ddi=confext</b>, <b>--make-ddi=portable</b>, respectively.</p><p>Added in version 255.</p> <p><b>--append-fstab=</b></p>
<p>Takes one of &quot;no&quot;, &quot;auto&quot; or &quot;replace&quot;. Controls how the generated <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5) file by <b>--generate-fstab=</b> will behave in case that there is a previously existing file.</p><p>If &quot;no&quot; <b>systemd-repart</b> will complain and abort in case that there is a file. This is the default behaviour. If &quot;replace&quot; the file will be silently replaced with the new generated one.</p>
<p>If &quot;auto&quot; <b>systemd-repart</b> will search in the pre-existing file the section that belong to the automatically generated content and will replace it with the newer generated content, and keep the user provided section if there is one. The generated section is identified looking for the automatic content surrounded by &quot;# Start section ↓ of automatically generated fstab by systemd-repart&quot; and &quot;# End section ↑ of automatically generated fstab by systemd-repart&quot;. The content that is before and after those comments are considered user provided, and kept in the new file.</p>
<p>Added in version 258.</p> <p><b>--generate-fstab=</b><b></b><i>PATH</i></p>
<p>Specifies a path where to write <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5) entries for the mountpoints configured with <b>MountPoint=</b> in the root directory specified with <b>--copy-source=</b> or <b>--root=</b> or in the host's root directory if neither is specified. Disabled by default.</p><p>Added in version 256.</p> <p><b>--generate-crypttab=</b><b></b><i>PATH</i></p>
<p>Specifies a path where to write crypttab entries for the encrypted volumes configured with <b>EncryptedVolume=</b> in the root directory specified with <b>--copy-source=</b> or <b>--root=</b> or in the host's root directory if neither is specified. Disabled by default.</p><p>Added in version 256.</p> <p><b>--list-devices</b></p>
<p>Show a list of candidate block devices this command may operate on. Specifically, this enumerates block devices currently present that support partition tables, and shows their device node paths along with any of their symlinks.</p><p>Added in version 257.</p> <p><b>--el-torito=</b><b></b><i>BOOL</i></p>
<p>Write a minimal ISO9660 header with El Torito boot catalog. That will boot the ESP on EFI firmware.</p><p>The ISO9660 filesystem created by it will be empty. The initramfs is expected to create a partitionable loop device on top of the device to change the block size and enable GPT partitions.</p>
<p>The disk requires at least one partition with <i>Type=esp</i>. The first one will be the one referenced in the boot catalog.</p>
<p>Added in version 261.</p> <p><b>--el-torito-system=</b><b></b><i>STRING</i></p>
<p>When creating an ISO9660 header, this value will be used as the system identifier. This is useful for the media to be matched against osinfo db.</p><p>The value is limited to 32 characters.</p>
<p>Added in version 261.</p> <p><b>--el-torito-volume=</b><b></b><i>STRING</i></p>
<p>When creating an ISO9660 header, this value will be used as volume identifier. This is useful for the media to be matched against osinfo db.</p><p>The value is limited to 32 characters.</p>
<p>Added in version 261.</p> <p><b>--el-torito-publisher=</b><b></b><i>STRING</i></p>
<p>When creating an ISO9660 header, this value will be used as publisher identifier. This is useful for the media to be matched against osinfo db.</p><p>The value is limited to 128 characters.</p>
<p>Added in version 261.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>--no-legend</b></p>
<p>Do not print the legend, i.e. column headers and the footer with hints.</p>
<p><b>--json=</b><b></b><i>MODE</i></p>
<p>Shows output formatted as JSON. Expects one of &quot;short&quot; (for the shortest possible output without any redundant whitespace or line breaks), &quot;pretty&quot; (for a pretty version of the same, with indentation and line breaks) or &quot;off&quot; (to turn off JSON output, the default).</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, and a non-zero failure code otherwise.</p> <h2>EXAMPLE</h2>
<p><b>Example 1. Generate a configuration extension image</b></p>
<p>The following creates a configuration extension DDI (confext) for an /etc/motd update:</p>
 <pre>mkdir -p tree/etc/extension-release.d
echo &quot;Hello World&quot; &gt;tree/etc/motd
cat &gt;tree/etc/extension-release.d/extension-release.my-motd &lt;&lt;EOF
ID=fedora
VERSION_ID=38
IMAGE_ID=my-motd
IMAGE_VERSION=7
EOF
systemd-repart -C \
  --private-key=verity-private-key.pem \
  --certificate=verity-certificate.pem \
  -s tree/ \
  /var/lib/confexts/my-motd.confext.raw
systemd-confext refresh</pre> <p>The DDI generated that way may be applied to the system with <b><a href="/docs/linux/man/8-systemd-confext/">systemd-confext</a></b>(8).</p>
<p><b>Example 2. Generate a system extension image and sign it via PKCS11</b></p>
<p>The following creates a system extension DDI (sysext) for an /usr/foo update and signs it with a hardware token via PKCS11:</p>
 <pre>mkdir -p tree/usr/lib/extension-release.d
echo &quot;Hello World&quot; &gt;tree/usr/foo
cat &gt;tree/usr/lib/extension-release.d/extension-release.my-foo &lt;&lt;EOF
ID=fedora
VERSION_ID=38
IMAGE_ID=my-foo
IMAGE_VERSION=7
EOF
systemd-repart --make-ddi=sysext \
  --private-key-source=engine:pkcs11 \
  --private-key=&quot;pkcs11:model=PKCS%2315%20emulated;manufacturer=piv_II;serial=0123456789abcdef;token=Some%20Cert&quot; \
  --certificate=verity-certificate.pem \
  -s tree/ \
  /var/lib/extensions/my-foo.sysext.raw
systemd-sysext refresh</pre> <p>The DDI generated that way may be applied to the system with <b><a href="/docs/linux/man/8-systemd-sysext/">systemd-sysext</a></b>(8).</p>
<p><b>Example 3. Generate a dm-verity signature offline and append it to a pre-built image</b></p>
<p>The following creates an image with dm-verity metadata, signs it separately to simulate an offline signing system, and then appends the signature to the image:</p>
 <pre>mkdir -p repart.d/ /tmp/tree/usr/lib/
cat &gt;/tmp/tree/usr/lib/os-release &lt;&lt;EOF
ID=debian
VERSION_ID=13
EOF
cat &gt;repart.d/10-root.conf &lt;&lt;EOF
[Partition]
Type=root
Format=erofs
SizeMinBytes=100M
SizeMaxBytes=100M
Verity=data
VerityMatchKey=root
EOF
cat &gt;repart.d/11-root-verity.conf &lt;&lt;EOF
[Partition]
Type=root-verity
Label=%o_%w_verity
Verity=hash
VerityMatchKey=root
SizeMinBytes=400M
SizeMaxBytes=400M
EOF
cat &gt;repart.d/12-root-verity-sig.conf &lt;&lt;EOF
[Partition]
Type=root-verity-sig
Label=%o_%w_verity_sig
Verity=signature
VerityMatchKey=root
EOF
systemd-repart --definitions repart.d \
  --defer-partitions=root-verity-sig \
  --copy-source=/tmp/tree/ \
  --empty=create --size=600M \
  --json=short \
  /tmp/img.raw | jq --raw-output0 &quot;.[-1].roothash&quot; &gt; /tmp/img.roothash
openssl smime -sign -in /tmp/img.roothash \
  -inkey verity-private-key.pem \
  -signer verity-certificate.pem \
  -noattr -binary -outform der \
  -out /tmp/img.roothash.p7s
systemd-repart --definitions repart.d \
  --dry-run=no --root=/tmp/tree/ \
  --join-signature=&quot;$(cat /tmp/img.roothash):/tmp/img.roothash.p7s&quot; \
  --certificate=verity-certificate.pem \
  /tmp/img.raw</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>repart.d</b>(5), <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5), <b><a href="/docs/linux/man/1-systemd-cryptenroll/">systemd-cryptenroll</a></b>(1), <b><a href="/docs/linux/man/1-portablectl/">portablectl</a></b>(1), <b><a href="/docs/linux/man/8-systemd-sysext/">systemd-sysext</a></b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Portable Services</dd>
</dl>
<p>https://systemd.io/PORTABLE_SERVICES</p>
