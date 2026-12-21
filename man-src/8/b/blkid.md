---
title: "blkid(8)"
name: "blkid"
section: "8"
letter: "b"
url: "/docs/linux/man/8-blkid/"
description: "blkid – locate/print block device attributes"
---

<p>blkid – locate/print block device attributes</p> <h2>SYNOPSIS</h2>
<p>blkid --label label | --uuid uuid</p><p>blkid [--no-encoding --garbage-collect --list-one --cache-file file] [--output format] [--match-tag tag] [--match-token NAME=value] [device...]</p><p>blkid --probe [--offset offset] [--output format] [--size size] [--match-tag tag] [--match-types list] [--usages list] [--no-part-details] device...</p><p>blkid --info [--output format] [--match-tag tag] device...</p><h2>DESCRIPTION</h2>
<p>The <b>blkid</b> program is the command-line interface to working with the <b><a href="/docs/linux/man/3-libblkid/">libblkid</a></b>(3) library. It can determine the type of content (e.g., filesystem or swap) that a block device holds, and also the attributes (tokens, NAME=value pairs) from the content metadata (e.g., LABEL or UUID fields).</p>
<p><b>It is recommended to use</b> <b><a href="/docs/linux/man/8-lsblk/">lsblk</a></b>(8) <b>command to get information about block devices, or lsblk --fs to get an overview of filesystems, or</b> <b><a href="/docs/linux/man/8-findmnt/">findmnt</a></b>(8) <b>to search in already mounted filesystems.</b></p> <p><b><a href="/docs/linux/man/8-lsblk/">lsblk</a></b>(8) provides more information, better control on output formatting, easy to use in scripts and it does not require root permissions to get actual information. <b>blkid</b> reads information directly from devices and for non-root users it returns cached unverified information. <b>blkid</b> is mostly designed for system services and to test <b><a href="/docs/linux/man/3-libblkid/">libblkid</a></b>(3) functionality. <br/>
</p> <p>When <i>device</i> is specified, tokens from only this device are displayed. It is possible to specify multiple <i>device</i> arguments on the command line. If none is given, all partitions or unpartitioned devices which appear in <i>/proc/partitions</i> are shown, if they are recognized.</p>
<p><b>blkid</b> has two main forms of operation: either searching for a device with a specific NAME=value pair, or displaying NAME=value pairs for one or more specified devices.</p>
<p>For security reasons <b>blkid</b> silently ignores all devices where the probing result is ambivalent (multiple colliding filesystems are detected). The low-level probing mode (<b>-p</b>) provides more information and extra exit status in this case. It’s recommended to use <b><a href="/docs/linux/man/8-wipefs/">wipefs</a></b>(8) to get a detailed overview and to erase obsolete stuff (magic strings) from the device.</p> <h2>OPTIONS</h2>
<p>The <i>size</i> and <i>offset</i> arguments may be followed by the multiplicative suffixes like KiB (=1024), MiB (=1024*1024), and so on for GiB, TiB, PiB, EiB, ZiB and YiB (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;), or the suffixes KB (=1000), MB (=1000*1000), and so on for GB, TB, PB, EB, ZB and YB.</p>
<p><b>-c</b>, <b>--cache-file</b> <i>cachefile</i></p>
<p>Read from <i>cachefile</i> instead of reading from the default cache file (see the <b>CONFIGURATION FILE</b> section for more details). If you want to start with a clean cache (i.e., don’t report devices previously scanned but not necessarily available at this time), specify <i>/dev/null</i>.</p>
<p><b>-d</b>, <b>--no-encoding</b></p>
<p>Don’t encode non-printing characters. The non-printing characters are encoded by ^ and M- notation by default. Note that the <b>--output udev</b> output format uses a different encoding which cannot be disabled.</p>
<p><b>-D</b>, <b>--no-part-details</b></p>
<p>Don’t print information (PART_ENTRY_* tags) from partition table in low-level probing mode.</p>
<p><b>-g</b>, <b>--garbage-collect</b></p>
<p>Perform a garbage collection pass on the blkid cache to remove devices which no longer exist.</p>
<p><b>-H</b>, <b>--hint</b> <i>setting</i></p>
<p>Set probing hint. The hints are an optional way to force probing functions to check, for example, another location. The currently supported is &quot;session_offset=<i>number</i>&quot; to set session offset on multi-session UDF.</p>
<p><b>-i</b>, <b>--info</b></p>
<p>Display information about I/O Limits (aka I/O topology). The 'export' output format is automatically enabled. This option can be used together with the <b>--probe</b> option.</p>
<p><b>-k</b>, <b>--list-filesystems</b></p>
<p>List all known filesystems and RAIDs and exit.</p>
<p><b>-l</b>, <b>--list-one</b></p>
<p>Look up only one device that matches the search parameter specified with the <b>--match-token</b> option. If there are multiple devices that match the specified search parameter, then the device with the highest priority is returned, and/or the first device found at a given priority (but see below note about udev). Device types in order of decreasing priority are: Device Mapper, EVMS, LVM, MD, and finally regular block devices. If this option is not specified, <b>blkid</b> will print all of the devices that match the search parameter.</p><p>This option forces <b>blkid</b> to use udev when used for LABEL or UUID tokens in <b>--match-token</b>. The goal is to provide output consistent with other utils (like <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), etc.) on systems where the same tag is used for multiple devices.</p> <p><b>-L</b>, <b>--label</b> <i>label</i></p>
<p>Look up the device that uses this filesystem <i>label</i>; this is equal to <b>--list-one --output device --match-token LABEL=</b><i>label</i>. This lookup method is able to reliably use /dev/disk/by-label udev symlinks (dependent on a setting in <i>/etc/blkid.conf</i>). Avoid using the symlinks directly; it is not reliable to use the symlinks without verification. The <b>--label</b> option works on systems with and without udev.</p><p>Unfortunately, the original <b><a href="/docs/linux/man/8-blkid/">blkid</a></b>(8) from e2fsprogs uses the <b>-L</b> option as a synonym for <b>-o list</b>. For better portability, use <b>-l -o device -t LABEL=</b><i>label</i> and <b>-o list</b> in your scripts rather than the <b>-L</b> option.</p> <p><b>-n</b>, <b>--match-types</b> <i>list</i></p>
<p>Restrict the probing functions to the specified (comma-separated) <i>list</i> of superblock types (names). The list items may be prefixed with &quot;no&quot; to specify the types which should be ignored. For example:</p><p><b>blkid --probe --match-types vfat,ext3,ext4 /dev/sda1</b></p>
<p>probes for vfat, ext3 and ext4 filesystems, and</p>
<p><b>blkid --probe --match-types nominix /dev/sda1</b></p>
<p>probes for all supported formats except minix filesystems. This option is only useful together with <b>--probe</b>.</p> <p><b>-o</b>, <b>--output</b> <i>format</i></p>
<p>Use the specified output format. Note that the order of variables and devices is not fixed. See also option <b>-s</b>. The <i>format</i> parameter may be:</p><p><b>full</b></p>
<p>print all tags (the default)</p>
<p><b>value</b></p>
<p>print the value of the tags</p>
<p><b>list</b></p>
<p>print the devices in a user-friendly format; this output format is unsupported for low-level probing (<b>--probe</b> or <b>--info</b>).</p><p>This output format is <b>DEPRECATED</b> in favour of the <b><a href="/docs/linux/man/8-lsblk/">lsblk</a></b>(8) command.</p> <p><b>device</b></p>
<p>print the device name only; this output format is always enabled for the <b>--label</b> and <b>--uuid</b> options</p>
<p><b>udev</b></p>
<p>print key=&quot;value&quot; pairs for easy import into the udev environment; the keys are prefixed by ID_FS_ or ID_PART_ prefixes. The value may be modified to be safe for udev environment; allowed is plain ASCII, hex-escaping and valid UTF-8, everything else (including whitespaces) is replaced with '_'. The keys with <i>_ENC</i> postfix use hex-escaping for unsafe chars.</p><p>The udev output returns the ID_FS_AMBIVALENT tag if more superblocks are detected, and ID_PART_ENTRY_* tags are always returned for all partitions including empty partitions.</p>
<p>This output format is <b>DEPRECATED</b>.</p> <p><b>export</b></p>
<p>print key=value pairs for easy import into the environment; this output format is automatically enabled when I/O Limits (<b>--info</b> option) are requested.</p><p>The non-printing characters are encoded by ^ and M- notation and all potentially unsafe characters are escaped.</p> <p><b>json</b></p>
<p>Print the tags entries in JSON objects.</p> <p><b>-O</b>, <b>--offset</b> <i>offset</i></p>
<p>Probe at the given <i>offset</i> (only useful with <b>--probe</b>). This option can be used together with the <b>--info</b> option.</p>
<p><b>-p</b>, <b>--probe</b></p>
<p>Switch to low-level superblock probing mode (bypassing the cache).</p><p>Note that low-level probing also returns information about partition table type (PTTYPE tag) and partitions (PART_ENTRY_* tags). The tag names produced by low-level probing are based on names used internally by libblkid and it may be different than when executed without <b>--probe</b> (for example PART_ENTRY_UUID= vs PARTUUID=). See also <b>--no-part-details</b>.</p> <p><b>-s</b>, <b>--match-tag</b> <i>tag</i></p>
<p>For each (specified) device, show only the tags that match <i>tag</i>. It is possible to specify multiple <b>--match-tag</b> options. If no tag is specified, then all tokens are shown for all (specified) devices. In order to just refresh the cache without showing any tokens, use <b>--match-tag none</b> with no other options.</p>
<p><b>-S</b>, <b>--size</b> <i>size</i></p>
<p>Override the size of device/file (only useful with <b>--probe</b>).</p>
<p><b>-t</b>, <b>--match-token</b> <i>NAME=value</i></p>
<p>Search for block devices with tokens named <i>NAME</i> that have the value <i>value</i>, and display any devices which are found. Common values for <i>NAME</i> include <b>TYPE</b>, <b>LABEL</b>, and <b>UUID</b>. If there are no devices specified on the command line, all block devices will be searched; otherwise only the specified devices are searched.</p>
<p><b>-u</b>, <b>--usages</b> <i>list</i></p>
<p>Restrict the probing functions to the specified (comma-separated) <i>list</i> of &quot;usage&quot; types. Supported usage types are: filesystem, raid, crypto and other. The list items may be prefixed with &quot;no&quot; to specify the usage types which should be ignored. For example:</p><p><b>blkid --probe --usages filesystem,other /dev/sda1</b></p>
<p>probes for all filesystem and other (e.g., swap) formats, and</p>
<p><b>blkid --probe --usages noraid /dev/sda1</b></p>
<p>probes for all supported formats except RAIDs. This option is only useful together with <b>--probe</b>.</p> <p><b>-U</b>, <b>--uuid</b> <i>uuid</i></p>
<p>Look up the device that uses this filesystem <i>uuid</i>. For more details see the <b>--label</b> option.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p>If the specified device or device addressed by specified token (option <b>--match-token</b>) was found and it’s possible to gather any information about the device, an exit status 0 is returned. Note the option <b>--match-tag</b> filters output tags, but it does not affect exit status.</p>
<p>If the specified token was not found, or no (specified) devices could be identified, or it is impossible to gather any information about the device identifiers or device content an exit status of 2 is returned.</p>
<p>For usage or other errors, an exit status of 4 is returned.</p>
<p>If an ambivalent probing result was detected by low-level probing mode (<b>-p</b>), an exit status of 8 is returned.</p> <h2>CONFIGURATION FILE</h2>
<p>The standard location of the <i>/etc/blkid.conf</i> config file can be overridden by the environment variable <b>BLKID_CONF</b>. The following options control the libblkid library:</p>
<p><i>SEND_UEVENT=&lt;yes|not&gt;</i></p>
<p>Sends uevent when <i>/dev/disk/by-{label,uuid,partuuid,partlabel}/</i> symlink does not match with LABEL, UUID, PARTUUID or PARTLABEL on the device. Default is &quot;yes&quot;.</p>
<p><i>CACHE_FILE=&lt;path&gt;</i></p>
<p>Overrides the standard location of the cache file. This setting can be overridden by the environment variable <b>BLKID_FILE</b>. Default is <i>/run/blkid/blkid.tab</i>, or <i>/etc/blkid.tab</i> on systems without a <i>/run</i> directory.</p>
<p><i>EVALUATE=&lt;methods&gt;</i></p>
<p>Defines LABEL and UUID evaluation method(s). Currently, the libblkid library supports the &quot;udev&quot; and &quot;scan&quot; methods. More than one method may be specified in a comma-separated list. Default is &quot;udev,scan&quot;. The &quot;udev&quot; method uses udev <i>/dev/disk/by-*</i> symlinks and the &quot;scan&quot; method scans all block devices from the <i>/proc/partitions</i> file.</p> <h2>ENVIRONMENT</h2>
<p>Setting <i>LIBBLKID_DEBUG=all</i> enables debug output.</p> <h2>AUTHORS</h2>
<p><b>blkid</b> was written by Andreas Dilger for libblkid and improved by Theodore Ts’o and Karel Zak.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libblkid/">libblkid</a></b>(3), <b><a href="/docs/linux/man/8-findfs/">findfs</a></b>(8), <b><a href="/docs/linux/man/8-lsblk/">lsblk</a></b>(8), <b><a href="/docs/linux/man/8-wipefs/">wipefs</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>blkid</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
