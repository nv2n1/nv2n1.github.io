---
title: "sysupdate.d(5)"
name: "sysupdate-d"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sysupdate-d/"
description: "sysupdate.d – Transfer Definition Files for Automatic Updates"
---

<p>sysupdate.d – Transfer Definition Files for Automatic Updates</p> <h2>SYNOPSIS</h2>
<p>/etc/sysupdate.d/*.transfer</p><p>/run/sysupdate.d/*.transfer</p><p>/usr/local/lib/sysupdate.d/*.transfer</p><p>/usr/lib/sysupdate.d/*.transfer</p><h2>DESCRIPTION</h2>
<p>These files describe how specific resources on the local system shall be updated from a remote source. Each such file defines one such transfer: typically a remote HTTP/HTTPS resource as source; and a local file, directory or partition as target. This may be used as a simple, automatic, atomic update mechanism for the OS itself, for containers, portable services or system extension images — but in fact may be used to update any kind of file from a remote source.</p>
<p>The <b>systemd-sysupdate</b>(8) command reads these files and uses them to determine which local resources should be updated, and then executes the update.</p>
<p>Both the remote HTTP/HTTPS source and the local target typically exist in multiple, concurrent versions, in order to implement flexible update schemes, e.g. A/B updating (or a superset thereof, e.g. A/B/C, A/B/C/D, ...).</p>
<p>Each *.transfer file defines one transfer, i.e. describes one resource to update. Typically, multiple of these files (i.e. multiple of such transfers) are defined together, and are bound together by a common version identifier in order to update multiple resources at once on each update operation, for example to update a kernel, a root file system and a Verity partition in a single, combined, synchronized operation, so that only a combined update of all three together constitutes a complete update. We'll call such a collection of transfers a target. <b>systemd-sysupdate</b>(8) always operates on a single target.</p>
<p>Transfers may be grouped together into sets that can be individually enabled or disabled by the system administrator, called &quot;Optional Features&quot;: <b>sysupdate.features</b>(5).</p>
<p>Each *.transfer file contains three sections: [Transfer], [Source] and [Target].</p> <h2>BASIC MODE OF OPERATION</h2>
<p>Disk-image based OS updates typically consist of multiple different resources that need to be updated together, for example a secure OS update might consist of a root file system image to drop into a partition, a matching Verity integrity data partition image, and a kernel image prepared to boot into the combination of the two partitions. The first two resources are files that are downloaded and placed in a disk partition, the latter is a file that is downloaded and placed in a regular file in the boot file system (e.g. EFI system partition). Hence, during an update of a hypothetical operating system &quot;foobarOS&quot; to a hypothetical version 47 the following operations should take place:</p>

<p>1.A file &quot;https://download.example.com/foobarOS_47.root.xz&quot; should be downloaded, decompressed and written to a previously unused partition with GPT partition type UUID 4f68bce3-e8cd-4db1-96e7-fbcaf984b709 for x86-64, as per <b>UAPI.2 Discoverable Partitions Specification</b>[1].</p>

<p>2.Similarly, a file &quot;https://download.example.com/foobarOS_47.verity.xz&quot; should be downloaded, decompressed and written to a previously empty partition with GPT partition type UUID of 2c7357ed-ebd2-46d9-aec1-23d437ec2bf5 (i.e. the partition type for Verity integrity information for x86-64 root file systems).</p>

<p>3.Finally, a file &quot;https://download.example.com/foobarOS_47.efi&quot; (a unified kernel, as per <b>UAPI.1 Boot Loader Specification</b>[2] Type #2) should be downloaded, decompressed and written to the $BOOT file system, i.e. to EFI/Linux/foobarOS_47.efi in the ESP or XBOOTLDR partition.</p>
<p>The version-independent generalization of this would be (using the special marker &quot;@v&quot; as wildcard for the version identifier):</p>

<p>1.A transfer of a file &quot;https://download.example.com/foobarOS_@v.root.xz&quot; → a local, previously empty GPT partition of type 4f68bce3-e8cd-4db1-96e7-fbcaf984b709, with the label to be set to &quot;foobarOS_@v&quot;.</p>

<p>2.A transfer of a file &quot;https://download.example.com/foobarOS_@v.verity.xz&quot; → a local, previously empty GPT partition of type 2c7357ed-ebd2-46d9-aec1-23d437ec2bf5, with the label to be set to &quot;foobarOS_@v_verity&quot;.</p>

<p>3.A transfer of a file &quot;https://download.example.com/foobarOS_@v.efi&quot; → a local file $BOOT/EFI/Linux/foobarOS_@v.efi.</p>
<p>An update can only complete if the relevant URLs provide their resources for the same version, i.e. for the same value of &quot;@v&quot;.</p>
<p>The above may be translated into three *.transfer files in sysupdate.d/, one for each resource to transfer. The *.transfer files configure the type of download, and what place to write the download to (i.e. whether to a partition or a file in the file system). Most importantly these files contain the URL, partition name and filename patterns shown above that describe how these resources are called on the source and how they shall be called on the target.</p>
<p>In order to enumerate available versions and figuring out candidates to update to, a mechanism is necessary to list suitable files:</p>

<p>•For partitions: the surrounding GPT partition table contains a list of defined partitions, including a partition type UUID and a partition label (in this scheme the partition label plays a role for the partition similar to the filename for a regular file).</p>

<p>•For regular files: the directory listing of the directory the files are contained in provides a list of existing files in a straightforward way.</p>

<p>•For HTTP/HTTPS sources a simple scheme is used: a manifest file SHA256SUMS, following the format defined by <b><a href="/docs/linux/man/1-sha256sum/">sha256sum</a></b>(1), lists file names and their SHA256 hashes.</p>
<p>Transfers are done in the alphabetical order of the .transfer file names they are defined in. First, the resource data is downloaded directly into a target file/directory/partition. Once this is completed for all defined transfers, in a second step the files/directories/partitions are renamed to their final names as defined by the target <i>MatchPattern=</i>, again in the order the .transfer transfer file names dictate. This step is not atomic, however it is guaranteed to be executed strictly in order with suitable disk synchronization in place. Typically, when updating an OS one of the transfers defines the entry point when booting. Thus it is generally a good idea to order the resources via the transfer configuration file names so that the entry point is written last, ensuring that any abnormal termination does not leave an entry point around whose backing is not established yet. In the example above it would hence make sense to establish the EFI kernel image last and thus give its transfer configuration file the alphabetically last name.</p>
<p>See below for an extended, more specific example based on the above.</p> <h2>RESOURCE TYPES</h2>
<p>Each transfer file defines one source resource to transfer to one target resource. The following resource types are supported:</p>

<p>1.Resources of type &quot;url-file&quot; encapsulate a file on a web server, referenced via a HTTP or HTTPS URL. When an update takes place, the file is downloaded and decompressed and then written to the target file or partition. This resource type is only available for sources, not for targets. The list of available versions of resources of this type is encoded in SHA256SUMS manifest files, accompanied by SHA256SUMS.gpg detached signatures.</p>

<p>2.The &quot;url-tar&quot; resource type is similar, but the file must be a .tar archive. When an update takes place, the file is decompressed and unpacked into a directory or btrfs subvolume. This resource type is only available for sources, not for targets. Just like &quot;url-file&quot;, &quot;url-tar&quot; version enumeration makes use of SHA256SUMS files, authenticated via SHA256SUMS.gpg.</p>

<p>3.The &quot;regular-file&quot; resource type encapsulates a local regular file on disk. During updates the file is uncompressed and written to the target file or partition. This resource type is available both as source and as target. When updating no integrity or authentication verification is done for resources of this type.</p>

<p>4.The &quot;partition&quot; resource type is similar to &quot;regular-file&quot;, and encapsulates a GPT partition on disk. When updating, the partition must exist already, and have the correct GPT partition type. A partition whose GPT partition label is set to &quot;_empty&quot; is considered empty, and a candidate to place a newly downloaded resource in. The GPT partition label is used to store version information, once a partition is updated. This resource type is only available for target resources.</p>

<p>5.The &quot;tar&quot; resource type encapsulates local .tar archive files. When an update takes place, the files are uncompressed and unpacked into a target directory or btrfs subvolume. Behaviour of &quot;tar&quot; and &quot;url-tar&quot; is generally similar, but the latter downloads from remote sources, and does integrity and authentication checks while the former does not. The &quot;tar&quot; resource type is only available for source resources.</p>

<p>6.The &quot;directory&quot; resource type encapsulates local directory trees. This type is available both for source and target resources. If an update takes place on a source resource of this type, a recursive copy of the directory is done.</p>

<p>7.The &quot;subvolume&quot; resource type is identical to &quot;directory&quot;, except when used as the target, in which case the file tree is placed in a btrfs subvolume instead of a plain directory, if the backing file system supports it (i.e. is btrfs).</p>
<p>As already indicated, only a subset of source and target resource type combinations are supported:</p>
<p><b>Table 1. Resource Types</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Identifier</b></td> <td><b>Description</b></td> <td><b>Usable as Source</b></td> <td><b>When Used as Source: Compatible Targets</b></td> <td><b>When Used as Source: Integrity + Authentication</b></td> <td><b>When Used as Source: Decompression</b></td> <td><b>Usable as Target</b></td> <td><b>When Used as Target: Compatible Sources</b></td> </tr> <tr> <td><b>url-file</b></td> <td>HTTP/HTTPS files</td> <td>yes</td> <td><b>regular-file</b>, <b>partition</b></td> <td>yes</td> <td>yes</td> <td>no</td> <td>-</td> </tr> <tr> <td><b>url-tar</b></td> <td>HTTP/HTTPS .tar archives</td> <td>yes</td> <td><b>directory</b>, <b>subvolume</b></td> <td>yes</td> <td>yes</td> <td>no</td> <td>-</td> </tr> <tr> <td><b>regular-file</b></td> <td>Local files</td> <td>yes</td> <td><b>regular-file</b>, <b>partition</b></td> <td>no</td> <td>yes</td> <td>yes</td> <td><b>url-file</b>, <b>regular-file</b></td> </tr> <tr> <td><b>partition</b></td> <td>Local GPT partitions</td> <td>no</td> <td>-</td> <td>-</td> <td>-</td> <td>yes</td> <td><b>url-file</b>, <b>regular-file</b></td> </tr> <tr> <td><b>tar</b></td> <td>Local .tar archives</td> <td>yes</td> <td><b>directory</b>, <b>subvolume</b></td> <td>no</td> <td>yes</td> <td>no</td> <td>-</td> </tr> <tr> <td><b>directory</b></td> <td>Local directories</td> <td>yes</td> <td><b>directory</b>, <b>subvolume</b></td> <td>no</td> <td>no</td> <td>yes</td> <td><b>url-tar</b>, <b>tar</b>, <b>directory</b>, <b>subvolume</b></td> </tr> <tr> <td><b>subvolume</b></td> <td>Local btrfs subvolumes</td> <td>yes</td> <td><b>directory</b>, <b>subvolume</b></td> <td>no</td> <td>no</td> <td>yes</td> <td><b>url-tar</b>, <b>tar</b>, <b>directory</b>, <b>subvolume</b></td> </tr>
</table>

<p>The <br/> SHA256SUMS manifest files used by &quot;url-file&quot; and &quot;url-tar&quot; resource types follow the usual file format generated by GNU's <b><a href="/docs/linux/man/1-sha256sum/">sha256sum</a></b>(1) tool. It is recommended to use <b>--binary</b> mode, even if that has no real effect on Linux systems. The listing should only contain ASCII characters, and only regular file names (i.e. no absolute or relative paths). If the SHA256SUMS listing contains a special file &quot;BEST-BEFORE-YYYY-MM-DD&quot; (with the year, month, day filled in), then the file listing will not be considered valid past the specified date, and the transfer will fail in such a case. This may be used to detect &quot;freshness&quot; of the manifest file.</p> <h2>MATCH PATTERNS</h2>
<p>Both the source and target resources typically exist in multiple versions concurrently. An update operation is done whenever the newest of the source versions is newer than the newest of the target versions. To determine the newest version of the resources a directory listing, partition listing or manifest listing is used, a subset of qualifying entries selected from that, and the version identifier extracted from the file names or partition labels of these selected entries. Subset selection and extraction of the version identifier (plus potentially other metadata) is done via match patterns, configured in <i>MatchPattern=</i> in the [Source] and [Target] sections. These patterns are strings that describe how files or partitions are named, with named wildcards for specific fields such as the version identifier. The following wildcards are defined:</p>
<p><b>Table 2. Match Pattern Wildcards</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Wildcard</b></td> <td><b>Description</b></td> <td><b>Format</b></td> <td><b>Notes</b></td> </tr> <tr> <td>&quot;@v&quot;</td> <td>Version identifier</td> <td>Valid version string</td> <td>Mandatory</td> </tr> <tr> <td>&quot;@u&quot;</td> <td>GPT partition UUID</td> <td>Valid 128-Bit UUID string</td> <td>Only relevant if target resource type chosen as <b>partition</b></td> </tr> <tr> <td>&quot;@f&quot;</td> <td>GPT partition flags</td> <td>Formatted hexadecimal integer</td> <td>Only relevant if target resource type chosen as <b>partition</b></td> </tr> <tr> <td>&quot;@a&quot;</td> <td>GPT partition flag NoAuto</td> <td>Either &quot;0&quot; or &quot;1&quot;</td> <td>Controls NoAuto bit of the GPT partition flags, as per <b>UAPI.2 Discoverable Partitions Specification</b>[1]; only relevant if target resource type chosen as <b>partition</b></td> </tr> <tr> <td>&quot;@g&quot;</td> <td>GPT partition flag GrowFileSystem</td> <td>Either &quot;0&quot; or &quot;1&quot;</td> <td>Controls GrowFileSystem bit of the GPT partition flags, as per <b>UAPI.2 Discoverable Partitions Specification</b>[1]; only relevant if target resource type chosen as <b>partition</b></td> </tr> <tr> <td>&quot;@r&quot;</td> <td>Read-only flag</td> <td>Either &quot;0&quot; or &quot;1&quot;</td> <td>Controls ReadOnly bit of the GPT partition flags, as per <b>UAPI.2 Discoverable Partitions Specification</b>[1] and other output read-only flags, see <i>ReadOnly=</i> below</td> </tr> <tr> <td>&quot;@t&quot;</td> <td>File modification time</td> <td>Formatted decimal integer, μs since UNIX epoch Jan 1st 1970</td> <td>Only relevant if target resource type chosen as <b>regular-file</b></td> </tr> <tr> <td>&quot;@m&quot;</td> <td>File access mode</td> <td>Formatted octal integer, in UNIX fashion</td> <td>Only relevant if target resource type chosen as <b>regular-file</b></td> </tr> <tr> <td>&quot;@s&quot;</td> <td>File size after decompression</td> <td>Formatted decimal integer</td> <td>Useful for measuring progress and to improve partition allocation logic</td> </tr> <tr> <td>&quot;@d&quot;</td> <td>Tries done</td> <td>Formatted decimal integer</td> <td>Useful when operating with kernel image files, as per <b>Automatic Boot Assessment</b>[3]</td> </tr> <tr> <td>&quot;@l&quot;</td> <td>Tries left</td> <td>Formatted decimal integer</td> <td>Useful when operating with kernel image files, as per <b>Automatic Boot Assessment</b>[3]</td> </tr> <tr> <td>&quot;@h&quot;</td> <td>SHA256 hash of compressed file</td> <td>64 hexadecimal characters</td> <td>The SHA256 hash of the compressed file; not useful for <b>url-file</b> or <b>url-tar</b> where the SHA256 hash is already included in the manifest file anyway</td> </tr>
</table>

<p>Of these wildcards only <br/> &quot;@v&quot; must be present in a valid pattern, all other wildcards are optional. Each wildcard may be used at most once in each pattern. A typical wildcard matching a file system source image could be &quot;MatchPattern=foobar_@v.raw.xz&quot;, i.e. any file whose name begins with &quot;foobar_&quot;, followed by a version ID and suffixed by &quot;.raw.xz&quot;.</p>
<p>Do not confuse the &quot;@&quot; pattern matching wildcard prefix with the &quot;%&quot; specifier expansion prefix. The former encapsulate a variable part of a match pattern string, the latter are simple shortcuts that are expanded while the drop-in files are parsed. For details about specifiers, see below.</p> <h2>[TRANSFER] SECTION OPTIONS</h2>
<p>This section defines general properties of this transfer.</p>
<p><i>MinVersion=</i></p>
<p>Specifies the minimum version to require for this transfer to take place. If the source or target patterns in this transfer definition match files older than this version they will be considered obsolete, and never be considered for the update operation.</p><p>Added in version 251.</p> <p><i>ProtectVersion=</i></p>
<p>Takes one or more version strings to mark as &quot;protected&quot;. Protected versions are never removed while making room for new, updated versions. This is useful to ensure that the currently booted OS version (or auxiliary resources associated with it) is not replaced/overwritten during updates, in order to avoid runtime file system corruptions.</p><p>Like many of the settings in these configuration files this setting supports specifier expansion. It's particularly useful to set this setting to one of the &quot;%A&quot;, &quot;%B&quot; or &quot;%w&quot; specifiers to automatically refer to the current OS version of the running system. See below for details on supported specifiers.</p>
<p>Added in version 251.</p> <p><i>Verify=</i></p>
<p>Takes a boolean, defaults to yes. Controls whether to cryptographically verify downloaded resources (specifically: validate the GPG signatures for downloaded SHA256SUMS manifest files, via their detached signature files SHA256SUMS.gpg in combination with the system keyring /usr/lib/systemd/import-pubring.pgp or /etc/systemd/import-pubring.pgp).</p><p>This option is essential to provide integrity guarantees for downloaded resources and thus should be left enabled, outside of test environments.</p>
<p>Note that the downloaded payload files are unconditionally checked against the SHA256 hashes listed in the manifest. This option only controls whether the signatures of these manifests are verified.</p>
<p>This option only has an effect if the source resource type is selected as <b>url-file</b> or <b>url-tar</b>, as integrity and authentication checking is only available for transfers from remote sources.</p>
<p>Added in version 251.</p> <p><i>ChangeLog=</i></p>
<p>Optionally takes a human-presentable URL to a website containing a change-log of the resource being updated.</p><p>This may be set multiple times in a single transfer definition. If set multiple times, the values are gathered into a list of URLs. Adding a value of the empty string will clear the existing list of all values.</p>
<p>This setting supports specifier expansion. See below for details on supported specifiers. This setting will also expand the &quot;@v&quot; wildcard pattern. See above for details.</p>
<p>Added in version 257.</p> <p><i>AppStream=</i></p>
<p>Optionally takes a URL to an <b>AppStream catalog</b>[4] XML file. This may be used by software centers (such as GNOME Software or KDE Discover) to present rich metadata about the resources being updated. This includes display names, changelogs, icons, and more. The specified catalog must include <b>special metadata</b>[5] to be correctly associated with <b>systemd-sysupdate</b>(8) by the software centers.</p><p>This setting supports specifier expansion. See below for details on supported specifiers.</p>
<p>Added in version 257.</p> <p><i>Features=</i></p>
<p>A space-separated list of <b>sysupdate.features</b>(5) that this transfer belongs to, by name. This option may be specified more than once, in which case the specified list of features is merged. If the empty string is assigned to this option, the list is reset and all prior assignments will have no effect. For example: &quot;Features=foo bar&quot; specifies that the transfer belongs to &quot;foo.feature&quot; and &quot;bar.feature&quot;.</p><p>If the list of features is empty, then this transfer is always used. If this transfer belongs to more than one feature, then it will be used if <i>any</i> one of the listed features is enabled. A name that does not correspond to a defined feature will resolve to an implicit feature that is always disabled.</p>
<p>Added in version 257.</p> <p><i>RequisiteFeatures=</i></p>
<p>This is like <i>Features=</i>, except that <i>all</i> features listed here must be enabled for this transfer to be enabled. If both options are specified, then they both apply: the transfer will be enabled only if all features specified here are enabled, and at least one feature listed in <i>Features=</i> is enabled.</p><p>Added in version 257.</p> <h2>[SOURCE] SECTION OPTIONS</h2>
<p>This section defines properties of the transfer source.</p>
<p><i>Type=</i></p>
<p>Specifies the resource type of the source for the transfer. Takes one of <b>url-file</b>, <b>url-tar</b>, <b>tar</b>, <b>regular-file</b>, <b>directory</b> or <b>subvolume</b>. For details about the resource types, see above. This option is mandatory.</p><p>Note that only certain combinations of source and target resource types are supported, see above.</p>
<p>Added in version 251.</p> <p><i>Path=</i></p>
<p>Specifies where to find source versions of this resource.</p><p>If the source type is selected as <b>url-file</b> or <b>url-tar</b> this must be a HTTP/HTTPS URL. The URL is suffixed with /SHA256SUMS to acquire the manifest file, with /SHA256SUMS.gpg to acquire the detached signature file for it, and with the file names listed in the manifest file in case an update is executed and a resource shall be downloaded.</p>
<p>For all other source resource types this must be a local path in the file system, referring to a local directory to find the versions of this resource in.</p>
<p>Added in version 251.</p> <p><i>MatchPattern=</i></p>
<p>Specifies one or more file name match patterns that select the subset of files that are update candidates as source for this transfer. See above for details on match patterns.</p><p>This option is mandatory. Any pattern listed must contain at least the &quot;@v&quot; wildcard, so that a version identifier may be extracted from the filename. All other wildcards are optional.</p>
<p>If the source type is <b>regular-file</b> or <b>directory</b>, the pattern may contain slash characters. In this case, it will match the file or directory in corresponding subdirectory. For example &quot;MatchPattern=foo_@v/bar.efi&quot; will match &quot;bar.efi&quot; in directory &quot;foo_1&quot;.</p>
<p>Added in version 251.</p> <h2>[TARGET] SECTION OPTIONS</h2>
<p>This section defines properties of the transfer target.</p>
<p><i>Type=</i></p>
<p>Specifies the resource type of the target for the transfer. Takes one of <b>partition</b>, <b>regular-file</b>, <b>directory</b> or <b>subvolume</b>. For details about the resource types, see above. This option is mandatory.</p><p>Note that only certain combinations of source and target resource types are supported, see above.</p>
<p>Added in version 251.</p> <p><i>Path=</i></p>
<p>Specifies a file system path where to look for already installed versions or place newly downloaded versions of this configured resource. If <i>Type=</i> is set to <b>partition</b>, expects a path to a (whole) block device node, or the special string &quot;auto&quot; in which case the block device which contains the root file system of the currently booted system is automatically determined and used. If <i>Type=</i> is set to <b>regular-file</b>, <b>directory</b> or <b>subvolume</b>, must refer to a path in the local file system referencing the directory to find or place the version files or directories under.</p><p>Note that this mechanism cannot be used to create or remove partitions, in case <i>Type=</i> is set to <b>partition</b>. Partitions must exist already, and a special partition label &quot;_empty&quot; is used to indicate empty partitions. To automatically generate suitable partitions on first boot, use a tool such as <b>systemd-repart</b>(8).</p>
<p>Added in version 251.</p> <p><i>PathRelativeTo=</i></p>
<p>Specifies what anchor point <i>Path=</i> should be relative to. Takes one of <b>root</b>, <b>esp</b>, <b>xbootldr</b>, <b>boot</b> or <b>explicit</b>. If unspecified, defaults to <b>root</b>.</p><p>If set to <b>root</b>, <b>esp</b>, <b>xbootldr</b>, the specified <i>Path=</i> will be resolved relative to the mount point of the corresponding partition, as defined by the <b>UAPI.1 Boot Loader Specification</b>[2].</p>
<p>If set to <b>boot</b>, the specified <i>Path=</i> will be resolved relative to the mount point of the $BOOT partition (i.e. the ESP or XBOOTLDR), as defined by the <b>UAPI.1 Boot Loader Specification</b>[2].</p>
<p>If set to <b>explicit</b>, the specified <i>Path=</i> will be resolved relative to the directory specified with <b>--transfer-source=</b> when invoking <b>systemd-sysupdate</b>(8).</p>
<p>The values <b>esp</b>, <b>xbootldr</b>, and <b>boot</b> are only supported when <i>Type=</i> is set to <b>regular-file</b> or <b>directory</b>.</p>
<p>Added in version 254.</p> <p><i>MatchPattern=</i></p>
<p>Specifies one or more file name or partition label match patterns that select the subset of files or partitions that are update candidates as targets for this transfer. See above for details on match patterns.</p><p>This option is mandatory. Any pattern listed must contain at least the &quot;@v&quot; wildcard, so that a version identifier may be extracted from the filename. All other wildcards are optional.</p>
<p>This pattern is both used for matching existing installed versions and for determining the name of new versions to install. If multiple patterns are specified, the first specified is used for naming newly installed versions.</p>
<p>If the target type is <b>regular-file</b> or <b>directory</b>, the pattern may contain slash characters. In this case, it will match the file or directory in corresponding subdirectory. For example &quot;MatchPattern=foo_@v/bar.efi&quot; will match &quot;bar.efi&quot; in directory &quot;foo_1&quot;. Directories in the path will be created when file is installed. Empty directories will be removed when file is removed.</p>
<p>Added in version 251.</p> <p><i>MatchPartitionType=</i></p>
<p>When the target <i>Type=</i> is chosen as <b>partition</b>, specifies the GPT partition type to look for. Only partitions of this type are considered, all other partitions are ignored. If not specified, the GPT partition type <b>linux-generic</b> is used. Accepts either a literal type UUID or a symbolic type identifier. For a list of supported type identifiers, see the <i>Type=</i> setting in <b>repart.d</b>(5).</p><p>Added in version 251.</p> <p><i>PartitionUUID=</i>, <i>PartitionFlags=</i>, <i>PartitionNoAuto=</i>, <i>PartitionGrowFileSystem=</i></p>
<p>When the target <i>Type=</i> is picked as <b>partition</b>, selects the GPT partition UUID and partition flags to use for the updated partition. Expects a valid UUID string, a hexadecimal integer, or booleans, respectively. If not set, but the source match pattern includes wildcards for these fields (i.e. &quot;@u&quot;, &quot;@f&quot;, &quot;@a&quot;, or &quot;@g&quot;), the values from the patterns are used. If neither configured with wildcards or these explicit settings, the values are left untouched. If both the overall <i>PartitionFlags=</i> flags setting and the individual flag settings <i>PartitionNoAuto=</i> and <i>PartitionGrowFileSystem=</i> are used (or the wildcards for them), then the latter override the former, i.e. the individual flag bit overrides the overall flags value. See <b>UAPI.2 Discoverable Partitions Specification</b>[1] for details about these flags.</p><p>Note that these settings are not used for matching, they only have effect on newly written partitions in case a transfer takes place.</p>
<p>Added in version 251.</p> <p><i>ReadOnly=</i></p>
<p>Controls whether to mark the resulting file, subvolume or partition read-only. If the target type is <b>partition</b> this controls the ReadOnly partition flag, as per <b>UAPI.2 Discoverable Partitions Specification</b>[1], similar to the <i>PartitionNoAuto=</i> and <i>PartitionGrowFileSystem=</i> flags described above. If the target type is <b>regular-file</b>, the writable bit is removed from the access mode. If the target type is <b>subvolume</b>, the subvolume will be marked read-only as a whole. Finally, if the target <i>Type=</i> is selected as <b>directory</b>, the &quot;immutable&quot; file attribute is set, see <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1) for details.</p><p>Added in version 251.</p> <p><i>Mode=</i></p>
<p>The UNIX file access mode to use for newly created files in case the target resource type is picked as <b>regular-file</b>. Expects an octal integer, in typical UNIX fashion. If not set, but the source match pattern includes a wildcard for this field (i.e. &quot;@t&quot;), the value from the pattern is used.</p><p>Note that this setting is not used for matching, it only has an effect on newly written files when a transfer takes place.</p>
<p>Added in version 251.</p> <p><i>TriesDone=</i>, <i>TriesLeft=</i></p>
<p>These options take positive, decimal integers, and control the number of attempts done and left for this file. These settings are useful for managing kernel images, following the scheme defined in <b>Automatic Boot Assessment</b>[3], and only have an effect if the target pattern includes the &quot;@d&quot; or &quot;@l&quot; wildcards.</p><p>Added in version 251.</p> <p><i>InstancesMax=</i></p>
<p>Takes a decimal integer equal to or greater than 2. This configures how many concurrent versions of the resource to keep. Whenever a new update is initiated it is made sure that no more than the number of versions specified here minus one exist in the target. Any excess versions are deleted (in case the target <i>Type=</i> of <b>regular-file</b>, <b>directory</b>, <b>subvolume</b> is used) or emptied (in case the target <i>Type=</i> of <b>partition</b> is used; emptying in this case simply means to set the partition label to the special string &quot;_empty&quot;; note that no partitions are actually removed). After an update is completed the number of concurrent versions of the target resources is equal to or below the number specified here.</p><p>Note that this setting may be set differently for each transfer. However, it generally is advisable to keep this setting the same for all transfers, since otherwise incomplete combinations of files or partitions will be left installed.</p>
<p>If the target <i>Type=</i> is selected as <b>partition</b>, the number of concurrent versions to keep is additionally restricted by the number of partition slots of the right type in the partition table. I.e. if there are only 2 partition slots for the selected partition type, setting this value larger than 2 is without effect, since no more than 2 concurrent versions could be stored in the image anyway.</p>
<p>Added in version 251.</p> <p><i>RemoveTemporary=</i></p>
<p>Takes a boolean argument. If this option is enabled (which is the default) before initiating an update, all left-over, incomplete updates from a previous attempt are removed from the target directory. This only has an effect if the target resource <i>Type=</i> is selected as <b>regular-file</b>, <b>directory</b> or <b>subvolume</b>.</p><p>Added in version 251.</p> <p><i>CurrentSymlink=</i></p>
<p>Takes a symlink name as argument. If this option is used, as the last step of the update a symlink under the specified name is created/updated pointing to the completed update. This is useful in to provide a stable name always pointing to the newest version of the resource. This is only supported if the target resource <i>Type=</i> is selected as <b>regular-file</b>, <b>directory</b> or <b>subvolume</b>.</p><p>Added in version 251.</p> <h2>SPECIFIERS</h2>
<p>Specifiers may be used in the <i>MinVersion=</i>, <i>ProtectVersion=</i>, <i>Path=</i>, <i>MatchPattern=</i> and <i>CurrentSymlink=</i> settings. The following expansions are understood:</p>
<p><b>Table 3. Specifiers available</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Specifier</b></td> <td><b>Meaning</b></td> <td><b>Details</b></td> </tr> <tr> <td>&quot;%a&quot;</td> <td>Architecture</td> <td>A short string identifying the architecture of the local system. A string such as <b>x86</b>, <b>x86-64</b> or <b>arm64</b>. See the architectures defined for <i>ConditionArchitecture=</i> in <b><a href="/docs/linux/man/5-systemd-unit/">systemd.unit</a></b>(5) for a full list.</td> </tr> <tr> <td>&quot;%A&quot;</td> <td>Operating system image version</td> <td>The operating system image version identifier of the running system, as read from the <i>IMAGE_VERSION=</i> field of /etc/os-release. If not set, resolves to an empty string. See <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5) for more information.</td> </tr> <tr> <td>&quot;%b&quot;</td> <td>Boot ID</td> <td>The boot ID of the running system, formatted as string. See <b><a href="/docs/linux/man/4-random/">random</a></b>(4) for more information.</td> </tr> <tr> <td>&quot;%B&quot;</td> <td>Operating system build ID</td> <td>The operating system build identifier of the running system, as read from the <i>BUILD_ID=</i> field of /etc/os-release. If not set, resolves to an empty string. See <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5) for more information.</td> </tr> <tr> <td>&quot;%H&quot;</td> <td>Host name</td> <td>The hostname of the running system.</td> </tr> <tr> <td>&quot;%l&quot;</td> <td>Short host name</td> <td>The hostname of the running system, truncated at the first dot to remove any domain component.</td> </tr> <tr> <td>&quot;%m&quot;</td> <td>Machine ID</td> <td>The machine ID of the running system, formatted as string. See <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5) for more information.</td> </tr> <tr> <td>&quot;%M&quot;</td> <td>Operating system image identifier</td> <td>The operating system image identifier of the running system, as read from the <i>IMAGE_ID=</i> field of /etc/os-release. If not set, resolves to an empty string. See <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5) for more information.</td> </tr> <tr> <td>&quot;%o&quot;</td> <td>Operating system ID</td> <td>The operating system identifier of the running system, as read from the <i>ID=</i> field of /etc/os-release. See <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5) for more information.</td> </tr> <tr> <td>&quot;%v&quot;</td> <td>Kernel release</td> <td>Identical to <b>uname -r</b> output.</td> </tr> <tr> <td>&quot;%w&quot;</td> <td>Operating system version ID</td> <td>The operating system version identifier of the running system, as read from the <i>VERSION_ID=</i> field of /etc/os-release. If not set, resolves to an empty string. See <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5) for more information.</td> </tr> <tr> <td>&quot;%W&quot;</td> <td>Operating system variant ID</td> <td>The operating system variant identifier of the running system, as read from the <i>VARIANT_ID=</i> field of /etc/os-release. If not set, resolves to an empty string. See <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5) for more information.</td> </tr> <tr> <td>&quot;%T&quot;</td> <td>Directory for temporary files</td> <td>This is either /tmp or the path &quot;$TMPDIR&quot;, &quot;$TEMP&quot; or &quot;$TMP&quot; are set to. (Note that the directory may be specified without a trailing slash.)</td> </tr> <tr> <td>&quot;%V&quot;</td> <td>Directory for larger and persistent temporary files</td> <td>This is either /var/tmp or the path &quot;$TMPDIR&quot;, &quot;$TEMP&quot; or &quot;$TMP&quot; are set to. (Note that the directory may be specified without a trailing slash.)</td> </tr> <tr> <td>&quot;%%&quot;</td> <td>Single percent sign</td> <td>Use &quot;%%&quot; in place of &quot;%&quot; to specify a single percent sign.</td> </tr>
</table>

<p>Do not confuse the <br/> &quot;%&quot; specifier expansion prefix with the &quot;@&quot; pattern matching wildcard prefix. The former are simple shortcuts that are expanded while the drop-in files are parsed, the latter encapsulate a variable part of a match pattern string. For details about pattern matching wildcards, see above.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Updates for a Verity Enabled Secure OS</b></p>
<p>With the following three files we define a root file system partition, a matching Verity partition, and a unified kernel image to update as one. This example is an extension of the example discussed earlier in this man page.</p>
 <pre># /usr/lib/sysupdate.d/50-verity.transfer
[Transfer]
ProtectVersion=%A
[Source]
Type=url-file
Path=https://download.example.com/
MatchPattern=foobarOS_@v_@u.verity.xz
[Target]
Type=partition
Path=auto
MatchPattern=foobarOS_@v_verity
MatchPartitionType=root-verity
PartitionFlags=0
ReadOnly=1</pre> <p>The above defines the update mechanism for the Verity partition of the root file system. Verity partition images are downloaded from &quot;https://download.example.com/foobarOS_@v_@u.verity.xz&quot; and written to a suitable local partition, which is marked read-only. Under the assumption this update is run from the image itself the current image version (i.e. the &quot;%A&quot; specifier) is marked as protected, to ensure it is not corrupted while booted. Note that the partition UUID for the target partition is encoded in the source file name. Fixating the partition UUID can be useful to ensure that &quot;roothash=&quot; on the kernel command line is sufficient to pinpoint both the Verity and root file system partition, and also encode the Verity root level hash (under the assumption the UUID in the file names match their top-level hash, the way <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8) suggests).</p>
 <pre># /usr/lib/sysupdate.d/60-root.transfer
[Transfer]
ProtectVersion=%A
[Source]
Type=url-file
Path=https://download.example.com/
MatchPattern=foobarOS_@v_@u.root.xz
[Target]
Type=partition
Path=auto
MatchPattern=foobarOS_@v
MatchPartitionType=root
PartitionFlags=0
ReadOnly=1</pre> <p>The above defines a matching transfer definition for the root file system.</p>
 <pre># /usr/lib/sysupdate.d/70-kernel.transfer
[Transfer]
ProtectVersion=%A
[Source]
Type=url-file
Path=https://download.example.com/
MatchPattern=foobarOS_@v.efi
[Target]
Type=regular-file
Path=/EFI/Linux
PathRelativeTo=boot
MatchPattern=foobarOS_@v+@l-@d.efi \
             foobarOS_@v+@l.efi \
             foobarOS_@v.efi
Mode=0644
TriesLeft=3
TriesDone=0
InstancesMax=2</pre> <p>The above installs a unified kernel image into the $BOOT partition, as per <b>UAPI.1 Boot Loader Specification</b>[2] Type #2. This defines three possible patterns for the names of the kernel images, as per <b>Automatic Boot Assessment</b>[3], and ensures when installing new kernels, they are set up with 3 tries left. No more than two parallel kernels are kept.</p>
<p>With this setup the web server would serve the following files, for a hypothetical version 7 of the OS:</p>

<p>•SHA256SUMS – The manifest file, containing available files and their SHA256 hashes</p>

<p>•SHA256SUMS.gpg – The detached cryptographic signature for the manifest file</p>

<p>•foobarOS_7_8b8186b1-2b4e-4eb6-ad39-8d4d18d2a8fb.verity.xz – The Verity image for version 7</p>

<p>•foobarOS_7_f4d1234f-3ebf-47c4-b31d-4052982f9a2f.root.xz – The root file system image for version 7</p>

<p>•foobarOS_7.efi – The unified kernel image for version 7</p>
<p>For each new OS release a new set of the latter three files would be added, each time with an updated version. The SHA256SUMS manifest should then be updated accordingly, listing all files for all versions that shall be offered for download.</p>
<p><b>Example 2. Updates for Plain Directory Container Image</b></p>
 <pre>[Source]
Type=url-tar
Path=https://download.example.com/
MatchPattern=myContainer_@v.tar.gz
[Target]
Type=subvolume
Path=/var/lib/machines
MatchPattern=myContainer_@v
CurrentSymlink=myContainer</pre> <p>On updates this downloads &quot;https://download.example.com/myContainer_@v.tar.gz&quot; and decompresses/unpacks it to /var/lib/machines/myContainer_@v. After each update a symlink /var/lib/machines/myContainer is created/updated always pointing to the most recent update.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-sysupdate</b>(8), <b>systemd-repart</b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>UAPI.2 Discoverable Partitions Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/discoverable_partitions_specification</p>
<dl> 
<dt> 2.</dt> 
<dd>UAPI.1 Boot Loader Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/boot_loader_specification</p>
<dl> 
<dt> 3.</dt> 
<dd>Automatic Boot Assessment</dd>
</dl>
<p>https://systemd.io/AUTOMATIC_BOOT_ASSESSMENT</p>
<dl> 
<dt> 4.</dt> 
<dd>AppStream catalog</dd>
</dl>
<p>https://www.freedesktop.org/software/appstream/docs/chap-CatalogData.html</p>
<dl> 
<dt> 5.</dt> 
<dd>special metadata</dd>
</dl>
<p>https://systemd.io/APPSTREAM_BUNDLE</p>
