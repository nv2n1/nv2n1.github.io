---
title: "jfs_tune(8)"
name: "jfs_tune"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jfs_tune/"
description: "jfs_tune – adjust tunable file system parameters on JFS"
---

<p><b>jfs_tune</b> - adjust tunable file system parameters on JFS</p>
 <h2>SYNOPSIS</h2>
<pre><code>jfs_tune [options] device</code></pre><h2>DESCRIPTION</h2>
<p><b>jfs_tune</b> adjusts tunable parameters on a Linux JFS file system or external journal. <b>jfs_tune</b> must be run as root.</p>

<p><i>device</i> is the special file name corresponding to the actual device (e.g.<i> /dev/hdb1</i>) on which a JFS file system or JFS external journal has been created.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-J device=</b><i>external-journal</i></dt> 
<dd>Attach the JFS external journal located on <i>external-journal</i> to the JFS file system on <i>device</i>.</dd>
<dd>The external journal must already have been created using the command. More than one file system may share the same external journal.</dd> 
 
<dd><b>mkfs.jfs -J journal_dev</b> <i>external-journal</i></dd> 
 
<dd>Attach the external journal to the file system by using the command</dd> 
 
<dd><b>jfs_tune -J device=</b><i>external-journal</i> <i>device</i></dd> 
 
<dd>Instead of specifying a device name directly, <i>external-journal</i> can also be specified by either <b>LABEL=</b><i>label</i> or <b>UUID=</b><i>UUID</i> (Use <b>jfs_tune -l </b><i>device</i> to display a journal device's volume label and UUID.)  </dd></dl>
<dl> 
<dt><b>-l</b></dt> 
<dd>List the contents of the JFS file system or external journal superblock that resides on <i>device</i>.  </dd> 
<dt><b>-L</b><i> volume-label</i></dt> 
<dd>Set the volume label of the JFS file system or external journal. JFS labels can be at most 16 characters long; if <i>volume-label</i> is longer than 16 characters, <b>jfs_tune</b> will truncate it and print a warning. The volume label can be used by <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8), and <b>/etc/fstab</b>(5) (and possibly others) by specifying <b>LABEL=</b><i>volume_label</i> instead of a block special device name like <b>/dev/hda5</b>.  </dd> 
<dt><b>-U</b><i> UUID</i></dt> 
<dd>Set the universally unique identifier (UUID) of the file system or external journal device to <i>UUID</i>. The format of the UUID is a series of hex digits separated by hyphens, like this: &quot;c1b9d5a2-f162-11cf-9ece-0020afc76f16&quot;. The <i>UUID</i> parameter may also be one of the following:</dd>
</dl> <dl> 
<dt><i>clear</i></dt> 
<dd>clear the file system UUID</dd> 
<dt><i>random</i></dt> 
<dd>generate a new randomly-generated UUID</dd> 
<dt><i>time</i></dt> 
<dd>generate a new time-based UUID</dd>
<dd>The UUID may be used by <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8), and <b>/etc/fstab</b>(5) (and possibly others) by specifying <b>UUID=</b><i>uuid</i> instead of a block special device name like <b>/dev/hda1</b>.</dd> 
 
<dd>See <b>uuidgen</b>(8) for more information.  </dd></dl>
<dl> 
<dt><b>-V</b></dt> 
<dd>Print version information and exit (regardless of any other chosen options).  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Set a randomly-generated UUID for the JFS file system on the 3rd partition of the 2nd hard disk, and view the resultant superblock:</p>
<dl> 
 
<dd><b>jfs_tune -l -U random /dev/hdb3</b></dd> 
 

</dl>
<p>Attach an already existing external journal on a device labeled JFSLog to a JFS file system on /dev/hda8:</p>
<dl> 
 
<dd><b>jfs_tune -J device=LABEL=JFSLog /dev/hda8</b></dd> 
 

</dl> <h2>REPORTING BUGS</h2>
<p>If you find a bug in <b>JFS</b> or <b>jfs_tune</b>, please report it via the bug tracking system (&quot;Report Bugs&quot; section) of the JFS project web site:</p>
<pre>http://jfs.sourceforge.net/</pre>
<p>Please send as much pertinent information as possible including any error messages resulting from running <b>jfs_tune</b>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-jfs_fsck/">jfs_fsck</a></b>(8)<b>,</b> <b><a href="/docs/linux/man/8-jfs_mkfs/">jfs_mkfs</a></b>(8)<b>,</b> <b><a href="/docs/linux/man/8-jfs_fscklog/">jfs_fscklog</a></b>(8)<b>,</b> <b><a href="/docs/linux/man/8-jfs_logdump/">jfs_logdump</a></b>(8)<b>,</b> <b><a href="/docs/linux/man/8-jfs_debugfs/">jfs_debugfs</a></b>(8)</p>

 <h2>AUTHOR</h2>
<pre>Barry Arndt  (barndt@us.ibm.com)
</pre>
<p><b>jfs_tune</b> is maintained by IBM.</p>
<pre>See the JFS project web site for more details:
http://jfs.sourceforge.net/</pre>
