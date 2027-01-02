---
title: "fs_diskfree(1)"
name: "fs_diskfree"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_diskfree/"
description: "fs_diskfree – Shows data about the partition housing a directory or file"
---

<p>fs_diskfree – Shows data about the partition housing a directory or file</p> <h2>SYNOPSIS</h2>
<p>fs diskfree [-path &lt;dir/file path&gt;+] [-human] [-help]</p><p>fs df [-p &lt;dir/file path&gt;+] [-hu] [-he]</p><p>fs di [-p &lt;dir/file path&gt;+] [-hu] [-he]</p><h2>DESCRIPTION</h2>
<p>The <b>fs diskfree</b> command formats and displays information about the partition that houses the volume containing the specified directory or file, including its size and how much space is currently used.</p>
<p>To display information about the volume itself, use the <b>fs examine</b> command. The <b>fs examine</b> and <b>fs quota</b> commands also display information about a volume.</p> <h2>CAUTIONS</h2>
<p>The partition-related statistics in this command's output do not always agree with the corresponding values in the output of the standard UNIX <b>df</b> command. The statistics reported by this command can be up to five minutes old, because the Cache Manager polls the File Server for partition information at that frequency. Also, on some operating systems, the <b>df</b> command's report of partition size includes reserved space not included in this command's calculation, and so is likely to be about 10% larger.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-path</b> &lt;<i>dir/file path</i>&gt;+</dt> 
<dd>Names a file or directory that resides on the partition about which to produce output. Partial pathnames are interpreted relative to the current working directory, which is also the default value if this argument is omitted.</dd> 
<dt><b>-human</b></dt> 
<dd>Print space in a &quot;human-readable&quot; format. Instead of always printing space in kilobytes, show disk space in kilobytes, megabytes, gigabytes, terabytes, or petabytes, as appropriate.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output reports the following information about the volume and partition that houses each file or directory:</p>
<dl> 
<dt>Volume Name</dt> 
<dd>The name of the volume.</dd> 
<dt>total</dt> 
<dd>The partition's total size. If <b>-human</b> is not specified, this value is in kilobytes.</dd> 
<dt>used</dt> 
<dd>The amount of space used on the partition. If <b>-human</b> is not specified, this value is in kilobytes.</dd> 
<dt>avail</dt> 
<dd>The amount of space available on the partition. If <b>-human</b> is not specified, this value is in kilobytes.</dd> 
<dt>%used</dt> 
<dd>The percentage of the partition's total space that is used (the &quot;used&quot; statistic divided by the &quot;kbytes&quot; statistic, times 100).</dd>
</dl>
<p>If the %used statistic is greater than 90%, it is marked with the string &quot;&lt;&lt;WARNING&quot; at the right margin.</p>
<p>If the volume is a read-only volume, the output includes information about only one of the partitions that houses it, generally the one on the file server machine with the lowest preference rank. To verify which machine the output is referring to, use the <b>vos listvldb</b> command to list the volume's locations, and the <b>vos partinfo</b> command to display the size of each one.</p> <h2>EXAMPLES</h2>
<p>The following example shows the output for the partitions housing the volumes &quot;user.smith&quot; and &quot;sun4x_56.bin&quot;:</p>

<pre>  % fs diskfree -path /afs/example.com/usr/smith /afs/example.com/sun4x_56/bin
  Volume Name      total    used   avail     %used
  user.smith     4177920 3841258  336662       92% &lt;&lt;WARNING
  sun4x_56.bin   4423680 3174500 1249180       72%
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have the &quot;r&quot; (read) permission on the ACL of the root directory of the volume that houses the file or directory named by the <b>-path</b> argument, and &quot;l&quot; (list) permission on the ACL of each directory that precedes it in the pathname.</p> <h2>SEE ALSO</h2>
<p><b>fs_examine</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
