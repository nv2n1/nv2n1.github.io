---
title: "sfdisk(8)"
name: "sfdisk"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sfdisk/"
description: "sfdisk – display or manipulate a disk partition table"
---

<p>sfdisk – display or manipulate a disk partition table</p> <h2>SYNOPSIS</h2>
<p>sfdisk [options] device [-N partition-number]</p><p>sfdisk [options] command</p><h2>DESCRIPTION</h2>
<p><b>sfdisk</b> is a script-oriented tool for partitioning any block device. It runs in interactive mode if executed on a terminal (stdin refers to a terminal).</p>
<p>Since version 2.26 <b>sfdisk</b> supports MBR (DOS), GPT, SUN and SGI disk labels, but no longer provides any functionality for CHS (Cylinder-Head-Sector) addressing. CHS has never been important for Linux, and this addressing concept does not make any sense for new devices.</p>
<p><b>sfdisk</b> protects the first disk sector when create a new disk label. The option <b>--wipe always</b> disables this protection. Note that <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8) and <b><a href="/docs/linux/man/8-cfdisk/">cfdisk</a></b>(8) completely erase this area by default.</p>
<p><b>sfdisk</b> (since version 2.26) <b>aligns the start and end of partitions</b> to block-device I/O limits when relative sizes are specified, when the default values are used or when multiplicative suffixes (e.g., MiB) are used for sizes. It is possible that partition size will be optimized (reduced or enlarged) due to alignment if the start offset is specified exactly in sectors and partition size relative or by multiplicative suffixes.</p>
<p>The recommended way is not to specify start offsets at all and specify partition size in MiB, GiB (or so). In this case <b>sfdisk</b> aligns all partitions to block-device I/O limits (or when I/O limits are too small then to megabyte boundary to keep disk layout portable). If this default behaviour is unwanted (usually for very small partitions) then specify offsets and sizes in sectors. In this case <b>sfdisk</b> entirely follows specified numbers without any optimization.</p>
<p><b>sfdisk</b> does not create the standard system partitions for SGI and SUN disk labels like <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8) does. It is necessary to explicitly create all partitions including whole-disk system partitions.</p>
<p><b>sfdisk</b> uses <b>BLKRRPART</b> (reread partition table) ioctl to make sure that the device is not used by system or other tools (see also <b>--no-reread</b>). It’s possible that this feature or another <b>sfdisk</b> activity races with <b><a href="/docs/linux/man/8-systemd-udevd/">systemd-udevd</a></b>(8). The recommended way how to avoid possible collisions is to use <b>--lock</b> option. The exclusive lock will cause <b>systemd-udevd</b> to skip the event handling on the device.</p>
<p>The <b>sfdisk</b> prompt is only a hint for users and a displayed partition number does not mean that the same partition table entry will be created (if <b>-N</b> not specified), especially for tables with gaps.</p> <h2>COMMANDS</h2>
<p>The commands are mutually exclusive.</p>
<p>[<b>-N</b>, <b>--partno</b> <i>partition-number</i>] <i>device</i></p>
<p>The default <b>sfdisk</b> command is to read the specification for the desired partitioning of <i>device</i> from standard input, and then create a partition table according to the specification. See below for the description of the input format. If standard input is a terminal, then <b>sfdisk</b> starts an interactive session.</p><p>If the option <b>-N</b> or <b>--partno</b> is specified, then the changes are applied to the partition addressed by <i>partition-number</i>. The unspecified fields of the partition are not modified.</p>
<p>Note that it’s possible to address an unused partition with <b>-N</b>. For example, an MBR always contains 4 partitions, but the number of used partitions may be smaller. In this case <b>sfdisk</b> follows the default values from the partition table and does not use built-in defaults for the unused partition given with <b>-N</b>. See also <b>--append</b>.</p> <p><b>-A</b>, <b>--activate</b> <i>device</i> [<i>partition-number</i>...]</p>
<p>Switch on the bootable flag for the specified partitions and switch off the bootable flag on all unspecified partitions. The special placeholder '-' may be used instead of the partition numbers to switch off the bootable flag on all partitions.</p><p>The activation command is supported for MBR and PMBR only. If a GPT label is detected, then <b>sfdisk</b> prints warning and automatically enters PMBR.</p>
<p>If no <i>partition-number</i> is specified, then list the partitions with an enabled flag.</p> <p><b>--backup-pt-sectors</b> <i>device</i></p>
<p>Back up the current partition table sectors in binary format and exit. See the <b>BACKING UP THE PARTITION TABLE</b> section.</p>
<p><b>--delete</b> <i>device</i> [<i>partition-number</i>...]</p>
<p>Delete all or the specified partitions.</p>
<p><b>-d</b>, <b>--dump</b> <i>device</i></p>
<p>Dump the partitions of a device in a format that is usable as input to <b>sfdisk</b>. See the <b>BACKING UP THE PARTITION TABLE</b> section.</p>
<p><b>-g</b>, <b>--show-geometry</b> [<i>device</i>...]</p>
<p>List the geometry of all or the specified devices. For backward compatibility the deprecated option <b>--show-pt-geometry</b> have the same meaning as this one.</p>
<p><b>-J</b>, <b>--json</b> <i>device</i></p>
<p>Dump the partitions of a device in JSON format. Note that <b>sfdisk</b> is not able to use JSON as input format.</p>
<p><b>-l</b>, <b>--list</b> [<i>device</i>...]</p>
<p>List the partitions of all or the specified devices. This command can be used together with <b>--verify</b>.</p>
<p><b>-F</b>, <b>--list-free</b> [<i>device</i>...]</p>
<p>List the free unpartitioned areas on all or the specified devices.</p>
<p><b>--part-attrs</b> <i>device partition-number</i> [<i>attributes</i>]</p>
<p>Change the GPT partition attribute bits. If <i>attributes</i> is not specified, then print the current partition settings. The <i>attributes</i> argument is a comma- or space-delimited list of bits numbers or bit names. For example, the string &quot;RequiredPartition,50,51&quot; sets three bits. The currently supported attribute bits are:</p><p><b>Bit 0 (RequiredPartition)</b></p>
<p>If this bit is set, the partition is required for the platform to function. The creator of the partition indicates that deletion or modification of the contents can result in loss of platform features or failure for the platform to boot or operate. The system cannot function normally if this partition is removed, and it should be considered part of the hardware of the system.</p>
<p><b>Bit 1 (NoBlockIOProtocol)</b></p>
<p>EFI firmware should ignore the content of the partition and not try to read from it.</p>
<p><b>Bit 2 (LegacyBIOSBootable)</b></p>
<p>The partition may be bootable by legacy BIOS firmware.</p>
<p><b>Bits 3-47</b></p>
<p>Undefined and must be zero. Reserved for expansion by future versions of the UEFI specification.</p>
<p><b>Bits 48-63</b></p>
<p>Reserved for GUID specific use. The use of these bits will vary depending on the partition type. For example Microsoft uses bit 60 to indicate read-only, 61 for shadow copy of another partition, 62 for hidden partitions and 63 to disable automount.</p> <p><b>--part-label</b> <i>device partition-number</i> [<i>label</i>]</p>
<p>Change the GPT partition name (label). If <i>label</i> is not specified, then print the current partition label.</p>
<p><b>--part-type</b> <i>device partition-number</i> [<i>type</i>]</p>
<p>Change the partition type. If <i>type</i> is not specified, then print the current partition type.</p><p>The <i>type</i> argument is hexadecimal for MBR, GUID for GPT, type alias (e.g. &quot;linux&quot;) or type shortcut (e.g. 'L'). For backward compatibility the options <b>-c</b> and <b>--id</b> have the same meaning as this one.</p> <p><b>--part-uuid</b> <i>device partition-number</i> [<i>uuid</i>]</p>
<p>Change the GPT partition UUID. If <i>uuid</i> is not specified, then print the current partition UUID.</p>
<p><b>--disk-id</b> <i>device</i> [<i>id</i>]</p>
<p>Change the disk identifier. If <i>id</i> is not specified, then print the current identifier. The identifier is UUID for GPT or unsigned integer for MBR.</p>
<p><b>--discard-free</b> <i>device</i></p>
<p>Discard any unused (unpartitioned) sectors on the device. Use the <b>--list-free</b> option to get a list of the free regions. See also <b><a href="/docs/linux/man/8-blkdiscard/">blkdiscard</a></b>(8).</p>
<p><br/>
<b>Warning</b></p><p>All data in the discarded regions on the device will be lost! Do not use this option if you are unsure.</p>
 <p>Note that the 'T' command in <b>fdisk</b> provides a dialog to specify which unused area should be discarded. However, <b>sfdisk</b> always discards all unpartitioned regions (except for the areas where it is not possible to create partitions, such as the beginning of the device).</p> <p><b>-r</b>, <b>--reorder</b> <i>device</i></p>
<p>Renumber the partitions, ordering them by their start offset.</p>
<p><b>-s</b>, <b>--show-size</b> [<i>device</i>...]</p>
<p>List the sizes of all or the specified devices in units of 1024 byte size. This command is DEPRECATED in favour of <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8).</p>
<p><b>-T</b>, <b>--list-types</b></p>
<p>Print all supported types for the current disk label or the label specified by <b>--label</b>.</p>
<p><b>-V</b>, <b>--verify</b> [<i>device</i>...]</p>
<p>Test whether the partition table and partitions seem correct.</p>
<p><b>--relocate</b> <i>oper</i> <i>device</i></p>
<p>Relocate partition table header. This command is currently supported for GPT header only. The argument <i>oper</i> can be:</p><p><b>gpt-bak-std</b></p>
<p>Move GPT backup header to the standard location at the end of the device.</p>
<p><b>gpt-bak-mini</b></p>
<p>Move GPT backup header behind the last partition. Note that UEFI standard requires the backup header at the end of the device and partitioning tools can automatically relocate the header to follow the standard.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--append</b></p>
<p>Don’t create a new partition table, but only append the specified partitions.</p><p>Note that in this case an unused partition may be re-used even though it is not the last partition in the partition table. See also <b>-N</b> for addressing a specific entry in the partition table.</p> <p><b>-b</b>, <b>--backup</b></p>
<p>Back up the current partition table sectors before starting the partitioning. The default backup file name is <i>~/sfdisk-&lt;device&gt;-&lt;offset&gt;.bak</i>; to use another name see option <b>-O</b>, <b>--backup-file</b>. See section <b>BACKING UP THE PARTITION TABLE</b> for more details.</p>
<p><b>--bytes</b></p>
<p>Print SIZE in bytes rather than in human readable format.</p>
<p><b>--color</b>[<b>=</b><i>when</i>]</p>
<p>Colorize the output. The optional argument <i>when</i> can be <b>auto</b>, <b>never</b> or <b>always</b>. If the <i>when</i> argument is omitted, it defaults to <b>auto</b>. The colors can be disabled; for the current built-in default see the <b>--help</b> output. See also the <b>COLORS</b> section.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Disable all consistency checking.</p>
<p><b>--Linux</b></p>
<p>Deprecated and ignored option. Partitioning that is compatible with Linux (and other modern operating systems) is the default.</p>
<p><b>--lock</b>[<b>=</b><i>mode</i>]</p>
<p>Use an exclusive BSD lock for the device or file that is operated upon. The optional argument <i>mode</i> can be <b>yes</b> (<b>1</b>), <b>no</b> (<b>0</b>), or <b>nonblock</b>. If the <i>mode</i> argument is omitted, it defaults to <b>yes</b>. This option overrides the environment variable <b>$LOCK_BLOCK_DEVICE</b>. The default is to not use any lock at all, but using a lock is recommended to avoid collisions with <b><a href="/docs/linux/man/8-systemd-udevd/">systemd-udevd</a></b>(8) or other tools.</p>
<p><b>-n</b>, <b>--no-act</b></p>
<p>Do everything except writing to the device.</p>
<p><b>--no-reread</b></p>
<p>Do not check through the re-read-partition-table ioctl whether the device is in use.</p>
<p><b>--no-tell-kernel</b></p>
<p>Don’t tell the kernel about partition changes. This option is recommended together with <b>--no-reread</b> to modify a partition on used disk. The modified partition should not be used (e.g., mounted).</p>
<p><b>-O</b>, <b>--backup-file</b> <i>path</i></p>
<p>Override the default backup file name. Note that the device name and offset are always appended to the file name.</p>
<p><b>--move-data</b>[<b>=</b><i>path</i>]</p>
<p>Move data after partition relocation, for example when moving the beginning of a partition to another place on the disk. The size of the partition has to remain the same, the new and old location may overlap. This option requires option <b>-N</b> in order to be processed on one specific partition only.</p><p>The optional <i>path</i> specifies log file name. The log file contains information about all read/write operations on the partition data. The word &quot;@default&quot; as a <i>path</i> forces <b>sfdisk</b> to use <i>~/sfdisk-&lt;devname&gt;.move</i> for the log. The log is optional since v2.35.</p>
<p>Note that this operation is risky and not atomic. <b>Don’t forget to backup your data!</b></p>
<p>See also <b>--move-use-fsync</b>.</p>
<p>In the example below, the first command creates a 100MiB free area before the first partition and moves the data it contains (e.g., a filesystem), the next command creates a new partition from the free space (at offset 2048), and the last command reorders partitions to match disk order (the original sdc1 will become sdc2).</p> <p><b>echo '+100M,' | sfdisk --move-data /dev/sdc -N 1</b></p>
<p><b>echo '2048,' | sfdisk /dev/sdc --append</b></p>
<p><b>sfdisk /dev/sdc --reorder</b> <br/>
</p> <p><b>--move-use-fsync</b></p>
<p>Use the <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2) system call after each write when moving data to a new location by <b>--move-data</b>.</p>
<p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Specify which output columns to print. Use <b>--help</b> to get a list of all supported columns.</p><p>The default list of columns may be extended if <i>list</i> is specified in the format <i>+list</i> (e.g., <b>-o +UUID</b>).</p> <p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress extra info messages.</p>
<p><b>--sector-size</b> <i>sectorsize</i></p>
<p>Specify the sector size of the disk. Valid values are 512, 1024, 2048, and 4096. The kernel is aware of the sector size for regular block devices. Use this option only on very old kernels, when working with disk images, or to override the kernel’s default sector size. Since util-linux-2.17, <b>fdisk</b> distinguishes between logical and physical sector size. This option changes both sector sizes to the specified <i>sectorsize</i>.</p>
<p><b>-u</b>, <b>--unit S</b></p>
<p>Deprecated option. Only the sector unit is supported. This option is not supported when using the <b>--show-size</b> command.</p>
<p><b>-X</b>, <b>--label</b> <i>type</i></p>
<p>Specify the disk-label type (e.g., <b>dos</b>, <b>gpt</b>, ...). If this option is not given, then <b>sfdisk</b> defaults to the type of the existing label, but if there is no label on the device yet, then the type defaults to <b>dos</b>. This default may be overridden by the &quot;label: &lt;name&gt;&quot; script-header line. The option <b>--label</b> does not force <b>sfdisk</b> to create an empty disk label (see the <b>EMPTY DISK LABEL</b> section below).</p>
<p><b>-Y</b>, <b>--label-nested</b> <i>type</i></p>
<p>Force editing of a nested disk label. The primary disk label has to exist already. This option allows editing for example a hybrid/protective MBR on devices with GPT.</p>
<p><b>-w</b>, <b>--wipe</b> <i>when</i></p>
<p>Wipe filesystem, RAID and partition-table signatures from the device, in order to avoid possible collisions. The argument <i>when</i> can be <b>auto</b>, <b>never</b> or <b>always</b>. When this option is not given, the default is <b>auto</b>, in which case signatures are wiped only when in interactive mode; except the old partition-table signatures which are always wiped before create a new partition-table if the argument <i>when</i> is not <b>never</b>. The <b>auto</b> mode also does not wipe the first sector (boot sector), it is necessary to use the <b>always</b> mode to wipe this area. In all cases detected signatures are reported by warning messages before a new partition table is created. See also the <b><a href="/docs/linux/man/8-wipefs/">wipefs</a></b>(8) command.</p>
<p><b>-W</b>, <b>--wipe-partitions</b> <i>when</i></p>
<p>Wipe filesystem, RAID and partition-table signatures from a newly created partition, in order to avoid possible collisions. The argument <i>when</i> can be <b>auto</b>, <b>never</b> or <b>always</b>. When this option is not given, the default is <b>auto</b>, in which case signatures are wiped only when in interactive mode and after confirmation by user. In all cases detected signatures are reported by warning messages after a new partition is created. See also <b><a href="/docs/linux/man/8-wipefs/">wipefs</a></b>(8) command.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>INPUT FORMATS</h2>
<p><b>sfdisk</b> supports two input formats and generic header lines.</p> <h3>Header lines</h3>
<p>The optional header lines specify generic information that apply to the partition table. The header-line format is:</p>
<p><b>&lt;name&gt;: &lt;value&gt;</b></p>
<p>The currently recognized headers are:</p>
<p><b>unit</b></p>
<p>Specify the partitioning unit. The only supported unit is <b>sectors</b>.</p>
<p><b>label</b></p>
<p>Specify the partition table type. For example <b>dos</b> or <b>gpt</b>.</p>
<p><b>label-id</b></p>
<p>Specify the partition table identifier. It should be a hexadecimal number (with a 0x prefix) for MBR and a UUID for GPT.</p>
<p><b>first-lba</b></p>
<p>Specify the first usable sector for GPT partitions. This header is ignored if the script and device sector size differ. In this case <b>sfdisk</b> uses label specific default.</p>
<p><b>last-lba</b></p>
<p>Specify the last usable sector for GPT partitions. This header is ignored if the script and device sector size differ. In this case <b>sfdisk</b> uses label specific default. The last-lba header is ignored if <b>--force</b> is specified, making the script usable on disks with different sizes.</p>
<p><b>table-length</b></p>
<p>Specify the maximal number of GPT partitions.</p>
<p><b>grain</b></p>
<p>Specify minimal size in bytes used to calculate partitions alignment. The default is 1MiB and it’s strongly recommended to use the default. Do not modify this variable if you’re not sure.</p>
<p><b>sector-size</b></p>
<p>Specifies the sector size used in the input. <b>sfdisk</b> always internally uses the device sector size provided by the kernel for the block device, or as specified by the user on the command line (see <b>--sector-size</b>). Starting with version 2.39, <b>sfdisk</b> recalculates sizes from the input if the <b>sector-size</b> header and device sector size are different.</p>
<p>Note that it is only possible to use header lines before the first partition is specified in the input.</p> <h3>Unnamed-fields format</h3> <p><i>start size type bootable</i> <br/>
</p> <p>where each line fills one partition descriptor.</p>
<p>Fields are separated by whitespace, comma (recommended) or semicolon possibly followed by whitespace; initial and trailing whitespace is ignored. Numbers can be octal, decimal or hexadecimal; decimal is the default. When a field is absent, empty or specified as '-' a default value is used. But when the <b>-N</b> option (change a single partition) is given, the default for each field is its previous value.</p>
<p>The default value of <i>start</i> is the first non-assigned sector aligned according to device I/O limits. The default start offset for the first partition is 1 MiB. If the offset is followed by the multiplicative suffixes (KiB, MiB, GiB, TiB, PiB, EiB, ZiB and YiB), then the number is interpreted as offset in bytes. Since v2.38 when the <b>-N</b> option (change a single partition) is given, a '+' can be used to enlarge partition by move start of the partition if there is a free space before the partition.</p>
<p>The default value of <i>size</i> indicates &quot;as much as possible&quot;; i.e., until the next partition or end-of-device. A numerical argument is by default interpreted as a number of sectors, however if the size is followed by one of the multiplicative suffixes (KiB, MiB, GiB, TiB, PiB, EiB, ZiB and YiB) then the number is interpreted as the size of the partition in bytes and it is then aligned according to the device I/O limits. A '+' can be used instead of a number to enlarge the partition as much as possible. Note '+' is equivalent to the default behaviour for a new partition; existing partitions will be resized as required.</p>
<p>The partition <i>type</i> is given in hex for MBR (DOS) where 0x prefix is optional; a GUID string for GPT; a shortcut or an alias. It’s recommended to use two letters for MBR hex codes to avoid collision between deprecated shortcut 'E' and '0E' MBR hex code. For backward compatibility <b>sfdisk</b> tries to interpret <i>type</i> as a shortcut as a first possibility in partitioning scripts although on other places (e.g. <b>--part-type</b> command) it tries shortcuts as the last possibility.</p>
<p>Since v2.36 libfdisk supports partition type aliases as extension to shortcuts. The alias is a simple human readable word (e.g. &quot;linux&quot;).</p>
<p>Since v2.37 libfdisk supports partition type names on input, ignoring the case of the characters and all non-alphanumeric and non-digit characters in the name (e.g. &quot;Linux /usr x86&quot; is the same as &quot;linux usr-x86&quot;).</p>
<p>Supported shortcuts and aliases:</p>
<p><b>L - alias 'linux'</b></p>
<p>Linux; means 83 for MBR and 0FC63DAF-8483-4772-8E79-3D69D8477DE4 for GPT.</p>
<p><b>S - alias 'swap'</b></p>
<p>swap area; means 82 for MBR and 0657FD6D-A4AB-43C4-84E5-0933C84B4F4F for GPT</p>
<p><b>Ex - alias 'extended'</b></p>
<p>MBR extended partition; means 05 for MBR. The original shortcut 'E' is deprecated due to collision with 0x0E MBR partition type.</p>
<p><b>H - alias 'home'</b></p>
<p>home partition; means 933AC7E1-2EB4-4F13-B844-0E14E2AEF915 for GPT</p>
<p><b>U - alias 'uefi'</b></p>
<p>EFI System partition, means EF for MBR and C12A7328-F81F-11D2-BA4B-00A0C93EC93B for GPT</p>
<p><b>R - alias 'raid'</b></p>
<p>Linux RAID; means FD for MBR and A19D880F-05FC-4D3B-A006-743F0F84911E for GPT</p>
<p><b>V - alias 'lvm'</b></p>
<p>LVM; means 8E for MBR and E6D6D379-F507-44C2-A23C-238F2A3DF928 for GPT</p>
<p>The default <i>type</i> value is <i>linux</i>.</p>
<p>The shortcut 'X' for Linux extended partition (85) is deprecated in favour of 'Ex'.</p>
<p><i>bootable</i> is specified as [<b>*</b>|<b>-</b>], with as default not-bootable. The value of this field is irrelevant for Linux - when Linux runs it has been booted already - but it might play a role for certain boot loaders and for other operating systems.</p> <h3>Named-fields format</h3>
<p>This format is more readable, robust, extensible and allows specifying additional information (e.g., a UUID). It is recommended to use this format to keep your scripts more readable.</p> <p>[<i>device</i> <b>:</b>] <i>name</i>[<b>=</b><i>value</i>], ... <br/>
</p> <p>The <i>device</i> field is optional. <b>sfdisk</b> extracts the partition number from the device name. It allows specifying the partitions in random order. This functionality is mostly used by <b>--dump</b>. Don’t use it if you are not sure.</p>
<p>The <i>value</i> can be between quotation marks (e.g., name=&quot;This is partition name&quot;). The fields <b>start=</b> and <b>size=</b> support '+' and '-' in the same way as <b>Unnamed-fields format</b>.</p>
<p>The currently supported fields are:</p>
<p><b>start=</b><i>number</i></p>
<p>The first non-assigned sector aligned according to device I/O limits. The default start offset for the first partition is 1 MiB. If the offset is followed by the multiplicative suffixes (KiB, MiB, GiB, TiB, PiB, EiB, ZiB and YiB), then the number is interpreted as offset in bytes.</p>
<p><b>size=</b><i>number</i></p>
<p>Specify the partition size in sectors. The number may be followed by the multiplicative suffixes (KiB, MiB, GiB, TiB, PiB, EiB, ZiB and YiB), then it’s interpreted as size in bytes and the size is aligned according to device I/O limits.</p>
<p><b>bootable</b></p>
<p>Mark the partition as bootable.</p>
<p><b>attrs=</b><i>string</i></p>
<p>Partition attributes, usually GPT partition attribute bits. See <b>--part-attrs</b> for more details about the GPT-bits string format.</p>
<p><b>uuid=</b><i>string</i></p>
<p>GPT partition UUID.</p>
<p><b>name=</b><i>string</i></p>
<p>GPT partition name.</p>
<p><b>type=</b><i>code</i></p>
<p>A hexadecimal number (without 0x) for an MBR partition, a GUID for a GPT partition, a shortcut as for unnamed-fields format or a type name (e.g. type=&quot;Linux /usr (x86)&quot;). See above the section about the unnamed-fields format for more details. For backward compatibility the <b>Id=</b> field has the same meaning.</p> <h2>EMPTY DISK LABEL</h2>
<p><b>sfdisk</b> does not create partition table without partitions by default. The lines with partitions are expected in the script by default. The empty partition table has to be explicitly requested by &quot;label: &lt;name&gt;&quot; script header line without any partitions lines. For example:</p> <p><b>echo 'label: gpt' | sfdisk /dev/sdb</b> <br/>
</p> <p>creates empty GPT partition table. Note that the <b>--append</b> disables this feature.</p> <h2>BACKING UP THE PARTITION TABLE</h2>
<p>It is recommended to save the layout of your devices. <b>sfdisk</b> supports two ways.</p> <h3>Dump in sfdisk compatible format</h3>
<p>Use the <b>--dump</b> command to save a description of the device layout to a text file. The dump format is suitable for later <b>sfdisk</b> input. For example:</p> <p><b>sfdisk --dump /dev/sda &gt; sda.dump</b> <br/>
</p> <p>This can later be restored by:</p> <p><b>sfdisk /dev/sda &lt; sda.dump</b> <br/>
</p> <p>Note that <b>sfdisk</b> completely restores partition types and partition UUIDs. This could potentially become problematic if you duplicate the same layout to different disks, as it may result in duplicate UUIDs within your system.</p> <h3>Full binary backup</h3>
<p>If you want to do a full binary backup of all sectors where the partition table is stored, then use the <b>--backup-pt-sectors</b> command. It writes the sectors to <i>~/sfdisk-&lt;device&gt;-&lt;offset&gt;.bak</i> files. The default name of the backup file can be changed with the <b>--backup-file</b> option. The backup files contain only raw data from the <i>device</i>. For example:</p> <p><b>sfdisk --backup-pt-sectors /dev/sda</b> <br/>
</p> <p>The GPT header can later be restored by:</p> <p><b>dd if=~/sfdisk-sda-0x00000200.bak of=/dev/sda seek=$((0x00000200)) bs=1 conv=notrunc</b> <br/>
</p> <p>It’s also possible to use the <b>--backup</b> option to create the same backup immediately after startup for other <b>sfdisk</b> commands. For example, backup partition table before deleting all partitions from partition table:</p> <p><b>sfdisk --backup --delete /dev/sda</b> <br/>
</p> <p>The same concept of backup files is used by <b><a href="/docs/linux/man/8-wipefs/">wipefs</a></b>(8).</p>
<p>Note that <b>sfdisk</b> since version 2.26 no longer provides the <b>-I</b> option to restore sectors. <b><a href="/docs/linux/man/1-dd/">dd</a></b>(1) provides all necessary functionality.</p> <h2>COLORS</h2>
<p>The output colorization is implemented by <b>terminal-colors.d</b>(5) functionality. Implicit coloring can be disabled by an empty file</p> <p><i>/etc/terminal-colors.d/sfdisk.disable</i> <br/>
</p> <p>for the <b>sfdisk</b> command or for all tools by</p> <p><i>/etc/terminal-colors.d/disable</i> <br/>
</p> <p>Since version 2.41, the $NO_COLOR environment variable is also supported to disable output colorization unless explicitly enabled by a command-line option.</p>
<p>The user-specific <i>$XDG_CONFIG_HOME/terminal-colors.d</i> or <i>$HOME/.config/terminal-colors.d</i> overrides the global setting.</p>
<p>Note that the output colorization may be enabled by default, and in this case <i>terminal-colors.d</i> directories do not have to exist yet.</p>
<p>The logical color names supported by <b>sfdisk</b> are:</p>
<p><b>header</b></p>
<p>The header of the output tables.</p>
<p><b>warn</b></p>
<p>The warning messages.</p>
<p><b>welcome</b></p>
<p>The welcome message.</p> <h2>ENVIRONMENT</h2>
<p><b>SFDISK_DEBUG</b>=all</p>
<p>enables <b>sfdisk</b> debug output.</p>
<p><b>LIBFDISK_DEBUG</b>=all</p>
<p>enables libfdisk debug output.</p>
<p><b>LIBBLKID_DEBUG</b>=all</p>
<p>enables libblkid debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LIBSMARTCOLS_JSON</b>=compact|lines</p>
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p>
<p><b>LOCK_BLOCK_DEVICE</b>=&lt;mode&gt;</p>
<p>use exclusive BSD lock. The mode is &quot;1&quot; or &quot;0&quot;. See <b>--lock</b> for more details.</p> <h2>NOTES</h2>
<p>Since version 2.26 <b>sfdisk</b> no longer provides the <b>-R</b> or <b>--re-read</b> option to force the kernel to reread the partition table. Use <b>blockdev --rereadpt</b> instead.</p>
<p>Since version 2.26 <b>sfdisk</b> does not provide the <b>--DOS</b>, <b>--IBM</b>, <b>--DOS-extended</b>, <b>--unhide</b>, <b>--show-extended</b>, <b>--cylinders</b>, <b>--heads</b>, <b>--sectors</b>, <b>--inside-outer</b>, <b>--not-inside-outer</b> options.</p> <h2>EXAMPLES</h2>
<p><b>sfdisk --list --label-nested=mbr /dev/sda</b></p>
<p>Print protective MBR on device with GPT disk label.</p>
<p><b>echo -e ',10M,L\n,10M,L\n,+,\n' | sfdisk /dev/sdc</b></p>
<p>Create three Linux partitions, with the default start, the size of the first two partitions is 10MiB, and the last partition fills all available space on the device.</p>
<p><b>echo -e 'size=10M, type=L\n size=10M, type=L\n size=+\n' | sfdisk /dev/sdc</b></p>
<p>The same as the previous example, but in named-fields format.</p>
<p><b>echo -e 'type=swap' | sfdisk -N 3 /dev/sdc</b></p>
<p>Set type of the 3rd partition to 'swap'.</p>
<p><b>sfdisk --part-type /dev/sdc 3 swap</b></p>
<p>The same as the previous example, but without script use.</p>
<p><b>sfdisk --delete /dev/sdc 2</b></p>
<p>Delete 2nd partition.</p>
<p><b>echo &quot;+,+&quot; | sfdisk -N 3 --move-data /dev/sdc</b></p>
<p>Enlarge 3rd partition in both directions, move start to use free space before the partition and enlarge the size to use all free space after to the partition, and move partition data too.</p> <h2>AUTHORS</h2>
<p><i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p>
<p>The current <b>sfdisk</b> implementation is based on the original <b>sfdisk</b> from Andries E. Brouwer.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/8-cfdisk/">cfdisk</a></b>(8), <b><a href="/docs/linux/man/8-parted/">parted</a></b>(8), <b><a href="/docs/linux/man/8-partprobe/">partprobe</a></b>(8), <b><a href="/docs/linux/man/8-partx/">partx</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>sfdisk</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
