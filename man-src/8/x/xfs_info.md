---
title: "xfs_info(8)"
name: "xfs_info"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_info/"
description: "xfs_info – display XFS filesystem geometry information"
---

<p>xfs_info – display XFS filesystem geometry information</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_info [ -t mtab ] [ mount-point |
    block-device | file-image ]
  
  xfs_info -V</code></pre><h2>DESCRIPTION</h2>
<p><b>xfs_info</b> displays geometry information about an existing XFS filesystem. The <i>mount-point</i> argument is the pathname of a directory where the filesystem is mounted. The <i>block-device</i> or <i>file-image</i> contain a raw XFS filesystem. The existing contents of the filesystem are undisturbed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b></dt> 
<dd>Specifies an alternate mount table file (default is <i>/proc/mounts</i> if it exists, else <i>/etc/mtab</i>). This is used when working with filesystems mounted without writing to <i>/etc/mtab</i> file - refer to <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) for further details. This option has no effect with the <i>block-device</i> or <i>file-image</i> parameters.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits. The <i>mount-point</i> argument is not required with <b>-V</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Understanding xfs_info output.</p>
<p>Suppose one has the following &quot;xfs_info /dev/sda&quot; output:</p>
 <pre>meta-data=/dev/pmem0             isize=512    agcount=8, agsize=5974144 blks
         =                       sectsz=512   attr=2, projid32bit=1
         =                       crc=1        finobt=1, sparse=1, rmapbt=1
         =                       reflink=1
data     =                       bsize=4096   blocks=47793152, imaxpct=25
         =                       sunit=32     swidth=128 blks
naming   =version 2              bsize=4096   ascii-ci=0, ftype=1
log      =internal log           bsize=4096   blocks=23336, version=2
         =                       sectsz=512   sunit=0 blks, lazy-count=1
realtime =none                   extsz=4096   blocks=0, rtextents=0
</pre> <p>Here, the data section of the output indicates &quot;bsize=4096&quot;, meaning the data block size for this filesystem is 4096 bytes. This section also shows &quot;sunit=32 swidth=128 blks&quot;, which means the stripe unit is 32*4096 bytes = 128 kibibytes and the stripe width is 128*4096 bytes = 512 kibibytes. A single stripe of this filesystem therefore consists of four stripe units (128 blocks / 32 blocks per unit).</p> <h2>SEE ALSO</h2>
<p><b>mkfs.xfs</b>(8), <b><a href="/docs/linux/man/4-md/">md</a></b>(4), <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</p>
