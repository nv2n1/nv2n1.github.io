---
title: "mkfs.f2fs(8)"
name: "mkfs-f2fs"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkfs-f2fs/"
description: "mkfs.f2fs – create an F2FS file system"
---

<p>mkfs.f2fs – create an F2FS file system</p> <h2>SYNOPSIS</h2>
<pre><code>mkfs.f2fs [ -a heap-based-allocation ] [ -c device-list ] [ -d debug-level ] [ -e extension-list ] [ -E extension-list ] [ -f ] [ -g default-options ] [ -i ] [ -l volume-label ] [ -m ] [ -o overprovision-ratio-percentage ] [ -O feature-list ] [ -C encoding:flags ] [ -q ] [ -r ] [ -R root_owner ] [ -s #-of-segments-per-section ] [ -S ] [ -t nodiscard/discard ] [ -T timestamp ] [ -w wanted-sector-size ] [ -z #-of-sections-per-zone ] [ -V ] device [sectors]</code></pre><h2>DESCRIPTION</h2>
<p><b>mkfs.f2fs</b> is used to create a f2fs file system (usually in a disk partition). <i>device</i> is the special file corresponding to the device (e.g. <i>/dev/sdXX</i>). <i>sectors</i> is optionally given for specifying the filesystem size.</p>
<p>The exit code returned by <b>mkfs.f2fs</b> is 0 on success and 1 on failure.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b><i> heap-based-allocation</i></dt> 
<dd>Specify 1 or 0 to enable/disable heap based block allocation policy. If the value is equal to 1, each of active log areas are initially assigned separately according to the whole volume size. The default value is 1.</dd> 
<dt><b>-c</b><i> device-list</i></dt> 
<dd>Build f2fs with these additional comma separated devices, so that the user can see all the devices as one big volume. Supports up to 7 devices except meta device.</dd> 
<dt><b>-d</b><i> debug-level</i></dt> 
<dd>Specify the level of debugging options. The default number is 0, which shows basic debugging messages.</dd> 
<dt><b>-e</b><i> extension-list</i></dt> 
<dd>Specify a list of file extensions that f2fs will treat as cold files. The data of files with those extensions will be stored in the cold log. The default list includes most of the multimedia file extensions such as jpg, gif, mpeg, mkv, and so on.</dd> 
<dt><b>-E</b><i> extension-list</i></dt> 
<dd>Specify a list of file extensions that f2fs will treat as hot files. The data of files with those extensions will be stored in the hot log. The default list includes database file extensions, such as db.</dd> 
<dt><b>-f</b></dt> 
<dd>Force overwrite when an existing filesystem is detected on the device. By default, mkfs.f2fs will not write to the device if it suspects that there is a filesystem or partition table on the device already.</dd> 
<dt><b>-g</b><i> default-options</i></dt> 
<dd>Use a default set of options. The following values are supported:</dd>
</dl> <dl> 
<dt><b>android</b></dt> 
<dd>Use default options for Android having &quot;-d1 -f -w 4096 -R 0:0 -O encrypt -O project_quota,extra_attr,{quota} -O verity&quot;.</dd>
</dl> <dl> 
<dt><b>-i</b></dt> 
<dd>Enable extended node bitmap.</dd> 
<dt><b>-l</b><i> volume-label</i></dt> 
<dd>Specify the volume label to the partition mounted as F2FS.</dd> 
<dt><b>-m</b></dt> 
<dd>Specify f2fs filesystem to supports the block zoned feature. Without it, the filesystem doesn't support the feature.</dd> 
<dt><b>-o</b><i> overprovision-ratio-percentage</i></dt> 
<dd>Specify the percentage of the volume that will be used as overprovision area. This area is hidden to users, and utilized by F2FS cleaner. If not specified, the best number will be assigned automatically according to the partition size.</dd> 
<dt><b>-O</b><i> feature-list</i></dt> 
<dd>Set additional features for the filesystem. Features are comma separated, and the flag can be repeated. The following features are supported:</dd>
</dl> <dl> 
<dt><b>encrypt</b></dt> 
<dd>Enable support for filesystem level encryption.</dd> 
<dt><b>extra_attr</b></dt> 
<dd>Enable extra attr feature, required for some of the other features.</dd> 
<dt><b>project_quota</b></dt> 
<dd>Enable project ID tracking. This is used for projet quota accounting. Requires extra attr.</dd> 
<dt><b>inode_checksum</b></dt> 
<dd>Enable inode checksum. Requires extra attr.</dd> 
<dt><b>flexible_inline_xattr</b></dt> 
<dd>Enable flexible inline xattr. Requires extra attr.</dd> 
<dt><b>quota</b></dt> 
<dd>Enable quotas.</dd> 
<dt><b>inode_crtime</b></dt> 
<dd>Enable inode creation time feature. Requires extra attr.</dd> 
<dt><b>lost_found</b></dt> 
<dd>Enable lost+found feature.</dd> 
<dt><b>verity</b></dt> 
<dd>Enable support for verity protected files (a.k.a. fs-verity).</dd> 
<dt><b>sb_checksum</b></dt> 
<dd>Enable superblock checksum.</dd> 
<dt><b>casefold</b></dt> 
<dd>Enable casefolding support in the filesystem. Optional flags can be passed with <b>-C</b></dd> 
<dt><b>compression</b></dt> 
<dd>Enable support for filesystem level compression. Requires extra attr.</dd>
</dl> <dl> 
<dt><b>-C</b><i> encoding:flags</i></dt> 
<dd>Support casefolding with a specific encoding, with optional comma separated flags.</dd>
</dl> <dl> 
<dt><i>encoding:</i></dt> 

</dl> <dl> 
<dt><b>utf8</b></dt> 
<dd>Use UTF-8 for casefolding.</dd>
</dl>
<p><i>flags:</i></p>
<dl> 
<dt><b>strict</b></dt> 
<dd>This flag specifies that invalid strings should be rejected by the filesystem. Default is disabled.</dd>
</dl> <dl> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. With it, mkfs.f2fs does not show any messages, including the basic messages.</dd> 
<dt><b>-r</b></dt> 
<dd>Sets the checkpointing srand seed to 0.</dd> 
<dt><b>-R</b></dt> 
<dd>Give root_owner option for initial uid/gid assignment. Default is set by getuid()/getgid(), and assigned by &quot;-R $uid:$gid&quot;.</dd> 
<dt><b>-s</b><i> #-of-segments-per-section</i></dt> 
<dd>Specify the number of segments per section. A section consists of multiple consecutive segments, and is the unit of garbage collection. The default number is 1, which means one segment is assigned to a section.</dd> 
<dt><b>-S</b></dt> 
<dd>Enable sparse mode.</dd> 
<dt><b>-t</b><i> 1/0</i></dt> 
<dd>Specify 1 or 0 to enable or disable discard policy, respectively. The default value is 1.</dd> 
<dt><b>-T</b><i> timestamp</i></dt> 
<dd>Set inodes times to a given timestamp. By default, the current time will be used. This behaviour corresponds to the value -1.</dd> 
<dt><b>-w</b><i> wanted-sector-size</i></dt> 
<dd>Specify the sector size in bytes. Without it, the sectors will be calculated by device sector size.</dd> 
<dt><b>-z</b><i> #-of-sections-per-zone</i></dt> 
<dd>Specify the number of sections per zone. A zone consists of multiple sections. F2FS allocates segments for active logs with separated zones as much as possible. The default number is 1, which means a zone consists of one section.</dd> 
<dt><b>sectors</b></dt> 
<dd>Number of sectors. Default is determined by device size.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>This version of <b>mkfs.f2fs</b> has been written by Jaegeuk Kim &lt;jaegeuk.kim@samsung.com&gt;.</p> <h2>AVAILABILITY</h2>
<p><b>mkfs.f2fs</b> is available from git://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs-tools.git.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8), <b><a href="/docs/linux/man/8-fsck-f2fs/">fsck.f2fs</a>(8),</b> <b><a href="/docs/linux/man/8-dump-f2fs/">dump.f2fs</a>(8),</b> <b><a href="/docs/linux/man/8-defrag-f2fs/">defrag.f2fs</a>(8),</b> <b>resize.f2fs(8),</b> <b>sload.f2fs(8).</b></p>
