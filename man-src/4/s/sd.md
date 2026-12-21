---
title: "sd(4)"
name: "sd"
section: "4"
letter: "s"
url: "/docs/linux/man/4-sd/"
description: "sd – driver for SCSI disk drives"
---

<p>sd – driver for SCSI disk drives</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/hdreg.h&gt;        /* for HDIO_GETGEO */
#include &lt;linux/fs.h&gt;           /* for BLKGETSIZE and BLKRRPART */</code></pre><h2>CONFIGURATION</h2>
<p>The block device name has the following form: <b>sd</b><i>lp,</i> where <i>l</i> is a letter denoting the physical drive, and <i>p</i> is a number denoting the partition on that physical drive. Often, the partition number, <i>p</i>, will be left off when the device corresponds to the whole drive.</p>
<p>SCSI disks have a major device number of 8, and a minor device number of the form (16 * <i>drive_number</i>) + <i>partition_number</i>, where <i>drive_number</i> is the number of the physical drive in order of detection, and <i>partition_number</i> is as follows:</p>
<dl> 
<dt>•</dt> 
<dd>partition 0 is the whole drive</dd> 
<dt>•</dt> 
<dd>partitions 1–4 are the DOS &quot;primary&quot; partitions</dd> 
<dt>•</dt> 
<dd>partitions 5–8 are the DOS &quot;extended&quot; (or &quot;logical&quot;) partitions</dd>
</dl>
<p>For example, <i>/dev/sda</i> will have major 8, minor 0, and will refer to all of the first SCSI drive in the system; and <i>/dev/sdb3</i> will have major 8, minor 19, and will refer to the third DOS &quot;primary&quot; partition on the second SCSI drive in the system.</p>
<p>At this time, only block devices are provided. Raw devices have not yet been implemented.</p> <h2>DESCRIPTION</h2>
<p>The following <i>ioctl</i>s are provided:</p>
<dl> 
<dt><b>HDIO_GETGEO</b></dt> 
<dd>Returns the BIOS disk parameters in the following structure:</dd>
</dl>

<pre>struct hd_geometry {
    unsigned char  heads;
    unsigned char  sectors;
    unsigned short cylinders;
    unsigned long  start;
};
</pre><dl> 
 
<dd>A pointer to this structure is passed as the <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) parameter.</dd> 
 
<dd>The information returned in the parameter is the disk geometry of the drive <i>as understood by DOS!</i> This geometry is <i>not</i> the physical geometry of the drive. It is used when constructing the drive's partition table, however, and is needed for convenient operation of <b>fdisk</b>(1), <b>efdisk</b>(1), and <b>lilo</b>(1). If the geometry information is not available, zero will be returned for all of the parameters.</dd>
</dl>
<dl> 
<dt><b>BLKGETSIZE</b></dt> 
<dd>Returns the device size in sectors. The <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) parameter should be a pointer to a <i>long</i>.</dd> 
<dt><b>BLKRRPART</b></dt> 
<dd>Forces a reread of the SCSI disk partition tables. No parameter is needed.</dd>
<dd>The SCSI <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations are also supported. If the <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) parameter is required, and it is NULL, then <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) fails with the error <b>EINVAL</b>.</dd></dl> <h2>FILES</h2>
<dl> 
<dt><i>/dev/sd[a-h]</i></dt> 
<dd>the whole device</dd> 
<dt><i>/dev/sd[a-h][0-8]</i></dt> 
<dd>individual block partitions</dd>
</dl>
