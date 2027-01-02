---
title: "hformat(1)"
name: "hformat"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hformat/"
description: "hformat – create a new HFS filesystem and make it current"
---

<p>hformat – create a new HFS filesystem and make it current</p> <h2>SYNOPSIS</h2>
<pre><code>hformat [-f] [-l label] destination-path [partition-no]</code></pre><h2>DESCRIPTION</h2>
<p><b>hformat</b> is used to write a new HFS filesystem to a volume. A UNIX pathname to the volume's destination must be specified. The destination may be either a block device or a regular file, but it must already exist and be writable.</p>
<p>An optional label can be specified to name the volume. The name must be between 1-27 characters and cannot contain a colon (:). By default, the volume will be named <b>Untitled</b>.</p>
<p>If the destination medium is partitioned, one partition must be selected to receive the filesystem. If there is only one HFS partition on the medium, it will be selected by default. Otherwise, the desired partition number must be specified (as the ordinal <i>n</i>th HFS partition) on the command-line. The size of the partition determines the size of the resulting volume.</p>
<p>Partition number <b>0</b> can be specified to format the entire medium as a single filesystem without a partition map, erasing any existing partition information. Since this will destroy all the partitions, the <b>-f</b> option must be specified to force this operation if the medium currently contains a partition map.</p>
<p>If the medium is not partitioned (or if partition 0 is specified), the size or capacity of the medium determines the size of the resulting volume.</p>
<p>The new volume will be empty and will become &quot;current&quot; so subsequent commands will refer to it. The current working directory for the volume is set to the root of the volume.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>% hformat /dev/fd0</dt> 
<dd>If a floppy disk is available as <b>/dev/fd0</b>, this formats the disk as an HFS volume named <b>Untitled</b>. (N.B. The floppy must already have received a low-level format by other means.)</dd> 
<dt>% dd if=/dev/zero of=disk.hfs bs=1k count=800</dt> 
 
<dt>% hformat -l &quot;Test Disk&quot; disk.hfs</dt> 
<dd>This sequence creates an 800K HFS volume image in the file <b>disk.hfs</b> in the current directory, and names it <b>Test Disk</b>.</dd> 
<dt>% hformat -l &quot;Loma Prieta&quot; /dev/sd2 1</dt> 
<dd>If a SCSI disk is available as <b>/dev/sd2</b>, this initializes the first HFS partition on the disk (which must already exist) with a new filesystem, naming the resulting volume <b>Loma Prieta</b>.</dd> 
<dt>% hformat -f /dev/sd2 0</dt> 
<dd>This causes the medium accessible as <b>/dev/sd2</b> to be reformatted as a single HFS volume, ignoring and erasing any existing partition information on the medium. The <b>-f</b> option must be specified if the medium is currently partitioned; otherwise the command will fail.</dd>
</dl> <h2>NOTES</h2>
<p>This command does not create or alter partition maps, although it can erase them (as described above). Any partition number specified on the command line must already exist.</p>
<p>The smallest volume size which can be formatted with <b>hformat</b> is 800K.</p> <h2>SEE ALSO</h2>
<p>hfsutils(1), hmount(1)</p> <h2>FILES</h2>
<p>$HOME/.hcwd</p> <h2>AUTHOR</h2>
<p>Robert Leslie &lt;rob@mars.org&gt;</p>
