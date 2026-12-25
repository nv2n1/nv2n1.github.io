---
title: "xfs_logprint(8)"
name: "xfs_logprint"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_logprint/"
description: "xfs_logprint – print the log of an XFS filesystem"
---

<p>xfs_logprint – print the log of an XFS filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_logprint [ options ] device</code></pre><h2>DESCRIPTION</h2>
<p><b>xfs_logprint</b> prints the log of an XFS filesystem (see <b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5)). The <i>device</i> argument is the pathname of the partition or logical volume containing the filesystem. The <i>device</i> can be a regular file if the <b>-f</b> option is used. The contents of the filesystem remain undisturbed. There are two major modes of operation in <b>xfs_logprint</b>.</p>
<p>One mode is better for filesystem operation debugging. It is called the transactional view and is enabled through the <b>-t</b> option. The transactional view prints only the portion of the log that pertains to recovery. In other words, it prints out complete transactions between the tail and the head. This view tries to display each transaction without regard to how they are split across log records.</p>
<p>The second mode starts printing out information from the beginning of the log. Some error blocks might print out in the beginning because the last log record usually overlaps the oldest log record. A message is printed when the physical end of the log is reached and when the logical end of the log is reached. A log record view is displayed one record at a time. Transactions that span log records may not be decoded fully.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Extract and print buffer information. Only used in transactional view.</dd> 
<dt><b>-c</b></dt> 
<dd>Attempt to continue when an error is detected.</dd> 
<dt><b>-C</b><i> filename</i></dt> 
<dd>Copy the log from the filesystem to the file <i>filename</i>. The log itself is not printed.</dd> 
<dt><b>-d</b></dt> 
<dd>Dump the log from front to end, printing where each log record is located on disk.</dd> 
<dt><b>-D</b></dt> 
<dd>Do not decode anything; just print data.</dd> 
<dt><b>-e</b></dt> 
<dd>Exit when an error is found in the log. Normally, <b>xfs_logprint</b> tries to continue and unwind from bad logs. However, sometimes it just dies in bad ways. Using this option prevents core dumps.</dd> 
<dt><b>-f</b></dt> 
<dd>Specifies that the filesystem image to be processed is stored in a regular file at <i>device</i> (see the <b>mkfs.xfs</b>(8) <b>-d</b> <i>file</i> option). This might happen if an image copy of a filesystem has been made into an ordinary file with <b><a href="/docs/linux/man/8-xfs_copy/">xfs_copy</a></b>(8).</dd> 
<dt><b>-h</b></dt> 
<dd>Print u32 hex dump data in host-endian order. The default is to print without any endian decoding.</dd> 
<dt><b>-l</b><i> logdev</i></dt> 
<dd>External log device. Only for those filesystems which use an external log.</dd> 
<dt><b>-i</b></dt> 
<dd>Extract and print inode information. Only used in transactional view.</dd> 
<dt><b>-q</b></dt> 
<dd>Extract and print quota information. Only used in transactional view.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not try and interpret log data; just interpret log header information.</dd> 
<dt><b>-o</b></dt> 
<dd>Also print buffer data in hex. Normally, buffer data is just decoded, so better information can be printed.</dd> 
<dt><b>-s</b><i> start-block</i></dt> 
<dd>Override any notion of where to start printing.</dd> 
<dt><b>-t</b></dt> 
<dd>Print out the transactional view.</dd> 
<dt><b>-v</b></dt> 
<dd>Print &quot;overwrite&quot; data.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mkfs.xfs</b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</p>
