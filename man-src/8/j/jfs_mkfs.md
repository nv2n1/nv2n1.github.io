---
title: "jfs_mkfs(8)"
name: "jfs_mkfs"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jfs_mkfs/"
description: "jfs_mkfs – create a JFS formatted partition"
---

<p><b>jfs_mkfs</b> - create a JFS formatted partition</p>
 <h2>SYNOPSIS</h2>
<pre><code>jfs_mkfs [options] device [ blocks ]</code></pre><h2>DESCRIPTION</h2>
<p><b>jfs_mkfs</b> is used to create (format) a JFS partition. <b>jfs_mkfs</b> must be run as root.</p>

<p><i>device</i> is the special file name corresponding to the actual device (e.g.<i> /dev/hdb1</i>) on which a JFS file system and/or JFS journal will be created. <i>blocks</i> is the number of blocks to be used for the file system. If omitted, <b>jfs_mkfs</b> automatically figures the file system size.</p>

<p>The default block size is <b>4096</b>.</p>
 <h2>WARNING</h2>
<p><b>jfs_mkfs</b> will destroy all data on the specified device!</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Check the device for bad blocks before building the file system.   </dd> 
<dt><b>-j</b><i> journal_device</i></dt> 
<dd>Create the external JFS journal on <i>journal_device</i> , create the JFS file system on <i>device</i> , and attach the external journal to the file system.  </dd> 
<dt><b>-J</b><i> journal-options</i></dt> 
<dd>Create the JFS journal on its own device or attach an external JFS journal to the JFS file system using options specified on the command-line. The following journal options are supported:</dd>
</dl> <dl> 
<dt><b>journal_dev</b></dt> 
<dd>Create an external JFS journal on the given device.</dd> 
<dt><b>device=</b><i>external-journal</i></dt> 
<dd>Attach an existing external JFS journal located on <i>external-journal</i> to the JFS file system that will be created on <i>device</i>. The external journal must already have been created using the command</dd>
<dd><b>jfs_mkfs -J journal_dev</b> <i>external-journal</i></dd> 
 
<dd>Attach the external journal to the file system being created by using the command</dd> 
 
<dd><b>jfs_mkfs -J device=</b><i>external-journal</i> <i>device</i></dd> 
 
<dd>Instead of specifying a device name directly, <i>external-journal</i> can also be specified by either <b>LABEL=</b><i>label</i> or <b>UUID=</b><i>UUID</i> to locate the external journal by either the volume label or UUID stored in the JFS external log superblock at the start of the journal. Use <b><a href="/docs/linux/man/8-jfs_tune/">jfs_tune</a></b>(8) to display a journal device's volume label and UUID. (See the <b>-l</b>, <b>-L</b>, and <b>-U</b> options of <b><a href="/docs/linux/man/8-jfs_tune/">jfs_tune</a></b>(8).)</dd><dd>Only one of the <b>journal_dev</b> or <b>device=</b> options can be given per <b>jfs_mkfs</b> issuance.  </dd></dl>
<dl> 
<dt><b>-L</b><i> volume_label</i></dt> 
<dd>Set the volume label for the newly formatted device.</dd>
<dd>If <b>-L</b><i> volume_label</i> is used along with <b>-J journal_device</b>, the volume label of the specified external journal device will be set to <i>volume_label</i>. Otherwise, the volume label of the JFS file system will be set to <i>volume_label</i>.  </dd></dl>
<dl> 
<dt><b>-O</b></dt> 
<dd>Provide case-insensitive support for compatibility with OS/2.  </dd> 
<dt><b>-q</b></dt> 
<dd>Quiet execution - do not ask for confirmation before creating the file system.  </dd> 
<dt><b>-s</b><i> log_size</i></dt> 
<dd>Set the log size (in megabytes) of the inline log. If the <b>-s</b> option is not used, the default log size is 0.4% of the aggregate size.  </dd> 
<dt><b>-V</b></dt> 
<dd>Print version information and exit (regardless of any other chosen options).  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Format 3rd partition on 2nd hard disk with the volume label &quot;JFS_hdb3&quot;:</p>
<dl> 
 
<dd><b>jfs_mkfs -L JFS_hdb3 /dev/hdb3</b></dd>
</dl>
<p>Format 5th partition on 1st hard disk, verifying each block created:</p>
<dl> 
 
<dd><b>jfs_mkfs -c /dev/hda5</b></dd>
</dl>
<p>Format 3rd partition on 2nd hard disk as external journal, format 4th partition on 1st hard disk as JFS file system, and attach the external journal to the file system:</p>
<dl> 
 
<dd><b>jfs_mkfs -j /dev/hdb3 /dev/hda4</b></dd> 
 

</dl> <h2>REPORTING BUGS</h2>
<p>If you find a bug in <b>JFS</b> or <b>jfs_mkfs</b>, please report it via the bug tracking system (&quot;Report Bugs&quot; section) of the JFS project web site:</p>
<pre>http://jfs.sourceforge.net/</pre>
<p>Please send as much pertinent information as possible including any error messages resulting from running <b>jfs_mkfs</b>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8)<b>,</b> <b><a href="/docs/linux/man/8-jfs_fsck/">jfs_fsck</a></b>(8)<b>,</b> <b><a href="/docs/linux/man/8-jfs_fscklog/">jfs_fscklog</a></b>(8)<b>,</b> <b><a href="/docs/linux/man/8-jfs_tune/">jfs_tune</a></b>(8)<b>,</b> <b><a href="/docs/linux/man/8-jfs_logdump/">jfs_logdump</a></b>(8)<b>,</b> <b><a href="/docs/linux/man/8-jfs_debugfs/">jfs_debugfs</a></b>(8)</p>

 <h2>AUTHORS</h2>
<pre>Barry Arndt  (barndt@us.ibm.com)
William Braswell, Jr.
</pre>
<p><b>jfs_mkfs</b> is maintained by IBM.</p>
<pre>See the JFS project web site for more details:
http://jfs.sourceforge.net/</pre>
