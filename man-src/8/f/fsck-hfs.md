---
title: "fsck.hfs(8)"
name: "fsck-hfs"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fsck-hfs/"
description: "fsck_hfs – HFS file system consistency check"
---

<p><code>fsck_hfs</code> – HFS file system consistency check</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fsck_hfs</code></td> <td><code>-q</code> [<code>-df</code>] <var>special ...</var></td> </tr>
</table><table> <tr> <td><code>fsck_hfs</code></td> <td><code>-p</code> [<code>-df</code>] <var>special ...</var></td> </tr>
</table><table> <tr> <td><code>fsck_hfs</code></td> <td>[<code>-n</code> | <code>-y</code> | <code>-r</code>] [<code>-dfgxlE</code>] [<code>-D</code> <var>flags</var>] [<code>-b</code> <var>size</var>] [<code>-B</code> <var>path</var>] [<code>-m</code> <var>mode</var>] [<code>-c</code> <var>size</var>] [<code>-R</code> <var>flags</var>] <var>special ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>fsck_hfs</code> utility verifies and repairs standard HFS and HFS+ file systems.</p>
<p>The first form of <code>fsck_hfs</code> quickly checks the specified file systems to determine whether they were cleanly unmounted.</p>
<p>The second form of <code>fsck_hfs</code> preens the specified file systems. It is normally started by <a href="/docs/linux/man/8-fsck/">fsck</a>(8) run from /etc/rc.boot during automatic reboot, when a HFS file system is detected. When preening file systems, <code>fsck_hfs</code> will fix common inconsistencies for file systems that were not unmounted cleanly. If more serious problems are found, <code>fsck_hfs</code> does not try to fix them, indicates that it was not successful, and exits.</p>
<p>The third form of <code>fsck_hfs</code> checks the specified file systems and tries to repair all detected inconsistencies.</p>
<p>If no options are specified <code>fsck_hfs</code> will always check and attempt to fix the specified file systems.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code> <var>size</var></dt> 
<dd>Specify the <var>size</var> of the cache used by <code>fsck_hfs</code> internally. Bigger <var>size</var> can result in better performance but can result in deadlock when used with <code>-l</code> option. Size can be specified as a decimal, octal, or hexadecimal number. If the number ends with a ``k'', ``m'', or ``g'', the number is multiplied by 1024 (1K), 1048576 (1M), or 1073741824 (1G), respectively.</dd> 
<dt><code>-d</code></dt> 
<dd>Display debugging information. This option may provide useful information when <code>fsck_hfs</code> cannot repair a damaged file system.</dd> 
<dt><code>-D</code> <var>flags</var></dt> 
<dd>Print extra debugging information. The <var>flags</var> are a bitmap that control which kind of debug information is printed. The following values are currently implemented: <dl> 
<dt>0x0001</dt> 
<dd>Informational messages</dd> 
<dt>0x0002</dt> 
<dd>Error messages</dd> 
<dt>0x0010</dt> 
<dd>Extended attributes related messages</dd> 
<dt>0x0020</dt> 
<dd>Overlapped extents related messages</dd> </dl> </dd> 
<dt><code>-b</code> <var>size</var></dt> 
<dd>Specify the size, in bytes, of the physical blocks used by the <code>-B</code> option.</dd> 
<dt><code>-B</code> <var>path</var></dt> 
<dd>Print the files containing the physical blocks listed in the file <var>path</var>. The file should contain one or more decimal, octal (with leading 0) or hexadecimal (with leading 0x) numbers separated by white space. The physical block numbers are relative to the start of the partition, so if you have block numbers relative to the start of the device, you will have to subtract the block number of the start of the partition. The size of a physical block is given with the <code>-b</code> option; the default is 512 bytes per block.</dd> 
<dt><code>-f</code></dt> 
<dd>When used with the <code>-p</code> option, force <code>fsck_hfs</code> to check `clean' file systems, otherwise it means force <code>fsck_hfs</code> to check and repair journaled HFS+ file systems.</dd> 
<dt><code>-g</code></dt> 
<dd>Causes <code>fsck_hfs</code> to generate its output strings in GUI format. This option is used when another application with a graphical user interface (like Mac OS X Disk Utility) is invoking the <code>fsck_hfs</code> tool.</dd> 
<dt><code>-x</code></dt> 
<dd>Causes <code>fsck_hfs</code> to generate its output strings in XML (plist) format. This option implies the <code>-g</code> option.</dd> 
<dt><code>-l</code></dt> 
<dd>Lock down the file system and perform a test-only check. This makes it possible to check a file system that is currently mounted, although no repairs can be made.</dd> 
<dt><code>-m</code> <var>mode</var></dt> 
<dd>Mode is an octal number that will be used to set the permissions for the lost+found directory when it is created. The lost+found directory is only created when a volume is repaired and orphaned files or directories are detected. <code>fsck_hfs</code> places orphaned files and directories into the lost+found directory (located at the root of the volume). The default mode is 01777.</dd> 
<dt><code>-p</code></dt> 
<dd>Preen the specified file systems.</dd> 
<dt><code>-q</code></dt> 
<dd>Causes <code>fsck_hfs</code> to quickly check whether the volume was unmounted cleanly. If the volume was unmounted cleanly, then the exit status is 0. If the volume was not unmounted cleanly, then the exit status will be non-zero. In either case, a message is printed to standard output describing whether the volume was clean or dirty.</dd> 
<dt><code>-y</code></dt> 
<dd>Always attempt to repair any damage that is found.</dd> 
<dt><code>-n</code></dt> 
<dd>Never attempt to repair any damage that is found.</dd> 
<dt><code>-E</code></dt> 
<dd>Cause <code>fsck_hfs</code> to exit (with a value of 47) if it encounters any major errors. A ``major error'' is considered one which would impact using the volume in normal usage; an inconsistency which would not impact such use is considered ``minor'' for this option. Only valid with the <code>-n</code> option.</dd> 
<dt><code>-R</code> <var>flags</var></dt> 
<dd>Rebuilds the requested btree. The following flags are supported: <dl> 
<dt>a</dt> 
<dd>Attribute btree</dd> 
<dt>c</dt> 
<dd>Catalog btree</dd> 
<dt>e</dt> 
<dd>Extents overflow btree</dd> </dl> Rebuilding a btree will only work if there is enough free space on the file system for the new btree file, and if <code>fsck_hfs</code> is able to traverse each of the nodes in the requested btree successfully. Rebuilding btrees is not supported on HFS Standard volumes.</dd> 
<dt><code>-r</code></dt> 
<dd>Rebuild the catalog btree. This is synonymous with <code>-Rc</code>.</dd>
</dl>
<p>Because of inconsistencies between the block device and the buffer cache, the raw device should always be used.</p> <h2>EXIT VALUES</h2>
<p><code>fsck_hfs</code> indicates some status by exit value. The current list of exit status results is:</p>
<dl> 
<dt>0</dt> 
<dd>No errors found, or successfully repaired.</dd> 
<dt>3</dt> 
<dd>A quick-check (the <code>-n</code> option) found a dirty filesystem; no repairs were made.</dd> 
<dt>4</dt> 
<dd>During boot, the root filesystem was found to be dirty; repairs were made, and the filesystem was remounted. The system should be rebooted.</dd> 
<dt>8</dt> 
<dd>A corrupt filesystem was found during a check, or repairs did not succeed.</dd> 
<dt>47</dt> 
<dd>A major error was found with <code>-E</code>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-fsck/">fsck</a>(8)</p> <h2>BUGS</h2>
<p><code>fsck_hfs</code> is not able to fix some inconsistencies that it detects.</p> <h2>HISTORY</h2>
<p>The <code>fsck_hfs</code> command appeared in Mac OS X Server 1.0 .</p>
