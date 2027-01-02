---
title: "newfs_udf(8)"
name: "newfs_udf"
section: "8"
letter: "n"
url: "/docs/linux/man/8-newfs_udf/"
description: "newfs_udf – construct a new UDF file system"
---

<p><code>newfs_udf</code> – construct a new UDF file system</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>newfs_udf</code></td> <td>[<code>-cFM</code>] [<code>-B</code> <var>blockingsize</var>] [<code>-L</code> <var>loglabel</var>] [<code>-P</code> <var>discid</var>] [<code>-p</code> <var>percentage</var>] [<code>-S</code> <var>sectorsize</var>] [<code>-s</code> <var>size</var>] [<code>-t</code> <var>gmtoff</var>] [<code>-V</code> <var>max_udf</var>] [<code>-v</code> <var>min_udf</var>] <var>special</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>newfs_udf</code> utility creates an UDF file system on device <var>special</var> suitable for the media currently inserted.</p>
<p>The options are as follow:</p>
<dl> 
<dt><code>-B</code> <var>blockingsize</var></dt> 
<dd>When creating image files, specify the blocking size or packetsize of the media to <var>blockingsize</var>.</dd> 
<dt><code>-c</code></dt> 
<dd>Perform a crude surface check first to weed out disc faults on rewritable media.</dd> 
<dt><code>-F</code></dt> 
<dd>Force file system construction on non-empty recordable media or create an image file.</dd> 
<dt><code>-L</code> <var>loglabel</var></dt> 
<dd>Set the disc logical label to the specified <var>loglabel</var>.</dd> 
<dt><code>-M</code></dt> 
<dd>Disable metadata partition creation when selected UDF version or media dictates this. For strict conformance and interchange, don't disable this unless its causing problems.</dd> 
<dt><code>-P</code> <var>discid</var></dt> 
<dd>Set the physical disc label to the specified <var>discid</var>. <p>Prepend <var>discid</var> with volsetname separated with a ':' if wanted. For strict conformance and interchange, don't set this manually unless it has a unique hex number in the first 8 character positions.</p> </dd> 
<dt><code>-p</code> <var>percentage</var></dt> 
<dd>Percentage of partition to be initially reserved for metadata on the Metadata partition. It defaults to 20 %.</dd> 
<dt><code>-S</code> <var>sectorsize</var></dt> 
<dd>Set the sectorsize for image files. For strict conformance and interchange, don't set this manually.</dd> 
<dt><code>-s</code> <var>size</var></dt> 
<dd>For image files, set the file size to the humanized size <var>size</var>.</dd> 
<dt><code>-t</code> <var>gmtoff</var></dt> 
<dd>Use the specified <var>gmtoff</var> as gmt time offset for recording times on the disc.</dd> 
<dt><code>-V</code> <var>max_udf</var></dt> 
<dd>Select <var>max_udf</var> as the maximum UDF version to be supported. For UDF version 2.50, use “0x250” or “2.50”.</dd> 
<dt><code>-v</code> <var>min_udf</var></dt> 
<dd>Select <var>min_udf</var> as the minimum UDF version to be supported. For UDF version 2.01, use “0x201” or “2.01”.</dd>
</dl> <h2>NOTES</h2>
<p>The UDF file system is defined for the entire optical medium. It can only function on the entire CD/DVD/BD so the raw partition has to be specified for read/write actions. For <code>newfs_udf</code> this means specifying the raw device with the raw partition, i.e. /dev/rcd0d or /dev/rcd0c.</p>
<p>Some rewritable optical media needs to be formatted first before it can be used by UDF. This can be done using mmcformat(8).</p>
<p>The default UDF version is version 2.01.</p> <h2>EXAMPLES</h2>
<p>Create a file system, using the specified names on the device /dev/rcd0d with the default UDF version :</p> <pre>newfs_udf -P &quot;Encyclopedia:copy-nr-1&quot; -L &quot;volume 2&quot; /dev/rcd0d</pre> <p>Create a 4.8 GiB sparse file and configure it using vnconfig(8) to be a 2048 sector size disc and create a new UDF file system on /dev/rvnd0d :</p> <pre>dd if=/dev/zero of=bigdisk.2048.udf seek=9999999 count=1
vnconfig -c vnd0 bigdisk.2048.udf 2048/1/1/1
newfs_udf -L bigdisk /dev/rvnd0d</pre> <p>Create a 2 GiB file and create a new UDF file system on it using the default 512 byte sector size :</p> <pre>newfs_udf -L bigdisk2 -F -s 2G bigdisk2.iso</pre> <p>Create a 200 MiB file and create a new UDF file system on it using a sector size of 2048 :</p> <pre>newfs_udf -L bigdisk2 -F -s 200M -S 2048 bigdisk3.iso</pre> <p>Create a new UDF file system on the inserted USB stick using its native sectorsize of 512 :</p> <pre>newfs_udf -L &quot;My USB stick&quot; /dev/rsd0d</pre> <h2>SEE ALSO</h2>
<p>disktab(5), disklabel(8), mmcformat(8), newfs(8)</p> <h2>HISTORY</h2>
<p>The <code>newfs_udf</code> command first appeared in NetBSD 5.0.</p> <h2>AUTHORS</h2>
<p>Reinoud Zandijk &lt;<a href="mailto:reinoud@NetBSD.org">reinoud@NetBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>The <var>P</var> and the <var>S</var> arguments have changed meaning. The meaning of <var>S</var> has been merged into <var>P</var> since NetBSD 6.1.</p>
