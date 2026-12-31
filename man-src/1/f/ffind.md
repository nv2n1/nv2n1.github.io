---

title: "ffind(1)"
name: "ffind"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffind/"
description: "ffind – Finds the name of the file or directory using a given inode"
---

<p>ffind – Finds the name of the file or directory using a given inode</p> <h2>SYNOPSIS</h2>
<pre><code>ffind [-aduvV] [-f fstype] [-i imgtype] [-o imgoffset] [-b dev_sector_size] image [images] inode</code></pre><h2>DESCRIPTION</h2>
<p><b>ffind</b> finds the names of files or directories that are allocated to <i>inode</i> on disk image <i>image.</i> By default it only will only return the first name it finds. With some file systems, this will find deleted file names.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt>-a</dt> 
<dd>Find all occurrences of inode.</dd> 
<dt>-d</dt> 
<dd>Find deleted entries only.</dd> 
<dt>-f fstype</dt> 
<dd>Identify the file system type of the image. Use '-f list' to list the supported file system types. If not given, autodetection methods are used.</dd> 
<dt>-u</dt> 
<dd>Find undeleted entries only.</dd> 
<dt>-i imgtype</dt> 
<dd>Identify the type of image file, such as raw. Use '-i list' to list the supported types. If not given, autodetection methods are used.</dd> 
<dt>-o imgoffset</dt> 
<dd>The sector offset where the file system starts in the image.</dd> 
<dt>-b dev_sector_size</dt> 
<dd>The size, in bytes, of the underlying device sectors. If not given, the value in the image format is used (if it exists) or 512-bytes is assumed.</dd> 
<dt>-v</dt> 
<dd>Verbose output to stderr.</dd> 
<dt>-V</dt> 
<dd>Display version.</dd> 
<dt>image [images]</dt> 
<dd>The disk or partition image to read, whose format is given with '-i'. Multiple image file names can be given if the image is split into multiple segments. If only one image file is given, and its name is the first in a sequence (e.g., as indicated by ending in '.001'), subsequent image segments will be included automatically.</dd> 
<dt>inode</dt> 
<dd>Integer of inode to find.  </dd>
</dl>
<p>This program searches all directory entries looking for the given inode. This is useful when an inode has been identified from a disk unit address using <b><a href="/docs/linux/man/1-ifind/">ifind</a>(1).</b></p>
 <h2>EXAMPLE</h2>
<p># ffind -a image 212</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ifind/">ifind</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Brian Carrier &lt;carrier at sleuthkit dot org&gt;</p>
<p>Send documentation updates to &lt;doc-updates at sleuthkit dot org&gt;</p>
