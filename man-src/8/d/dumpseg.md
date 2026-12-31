---
title: "dumpseg(8)"
name: "dumpseg"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dumpseg/"
description: "dumpseg – print segment information of NILFS2"
---

<p>dumpseg – print segment information of NILFS2</p> <h2>SYNOPSIS</h2>
<p>dumpseg [-hV]</p><p>dumpseg [device] segment-number ...</p><h2>DESCRIPTION</h2>
<p>The <b>dumpseg</b> program is an analysis tool for on-disk logs of a NILFS2 file system found in <i>device</i>. It displays the configuration of every log stored in the segments specified by one or more <i>segment-numbers</i>. The term segment here means a contiguous lump of disk blocks giving an allocation unit of NILFS2 disk space. When <i>device</i> is omitted, it tries to find an active NILFS2 file system from <i>/proc/mounts</i>.</p>
<p><b>dumpseg</b> is a tool for debugging rather than administration. To list a summary of segments, <b><a href="/docs/linux/man/1-lssu/">lssu</a></b>(1) is available instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit.</dd>
</dl> <h2>FIELD DESCRIPTION</h2>
<p><b>dumpseg</b> shows the configuration of each log with the following fields, where each field is printed in the style of ``<i>field-name</i> <b>=</b> <i>value</i>''.</p>
<dl> 
<dt><b>creation time</b></dt> 
<dd>Creation date and time of the log.</dd> 
<dt><b>nfinfo</b></dt> 
<dd>Number of file information summaries.</dd> 
<dt><b>finfo</b></dt> 
<dd>File information summary. This information starts with the following fields:</dd>
</dl> <dl> 
<dt><b>ino</b></dt> 
<dd>Inode number of the file.</dd> 
<dt><b>cno</b></dt> 
<dd>Number of the checkpoint that the blocks included in the file belong to. For normal writings, this is equal to the latest checkpoint number. For the writings involved in garbage collection, this indicates a past checkpoint number.</dd> 
<dt><b>nblocks</b></dt> 
<dd>Number of blocks of the file written in the log. This number is a sum of the number of data blocks and B-tree node blocks. The contents of these blocks are written serially in the payload part of the log. Only modified or newly created blocks are written to each log.</dd> 
<dt><b>ndatblk</b></dt> 
<dd>Number of data blocks of the file written in the log.</dd>
</dl> <dl> 
<dt><b> </b></dt> 
<dd>Then, for each update block in the file, the following information will follow these headings.</dd>
</dl> <dl> 
<dt><b>vblocknr</b></dt> 
<dd>Virtual block number. Not printed for data blocks of the Disk Address Translation file (DAT file).</dd> 
<dt><b>blkoff</b></dt> 
<dd>Block offset number. Not printed for B-tree node blocks except for the DAT file.</dd> 
<dt><b>level</b></dt> 
<dd>Level of B-tree node block. Printed only for the DAT file.</dd> 
<dt><b>blocknr</b></dt> 
<dd>Block address on the <i>device</i>. This is not an actual field in the summary but is calculated from the disk address of each log.</dd>
</dl> <h2>AUTHOR</h2>
<p>Koji Sato</p> <h2>AVAILABILITY</h2>
<p><b>dumpseg</b> is part of the nilfs-utils package and is available from https://nilfs.sourceforge.io.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nilfs/">nilfs</a></b>(8), <b><a href="/docs/linux/man/1-lssu/">lssu</a></b>(1).</p>
