---

title: "blkcat(1)"
name: "blkcat"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blkcat/"
description: "blkcat – Display the contents of file system data unit in a disk image."
---

<p>blkcat – Display the contents of file system data unit in a disk image.</p> <h2>SYNOPSIS</h2>
<pre><code>blkcat [-ahswvV] [-f fstype] [-u unit_size] [-i imgtype] [-o imgoffset] [-b dev_sector_size] image [images] unit_addr [num]</code></pre><h2>DESCRIPTION</h2>
<p><b>blkcat</b> displays <b>num</b> data units (default is one) starting at the unit address <b>unit_addr</b> from <b>image</b> to stdout in different formats (default is raw). <b>blkcat</b> was called <b>dcat</b> in TSK versions prior to 3.0.0.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt>-a</dt> 
<dd>Display the contents in ASCII</dd> 
<dt>-f fstype</dt> 
<dd>Specify image as a specific file type. If 'swap' is given here, the image will be displayed in pages of size 4096 bytes. If 'raw' is given, then 512-bytes is used as the default size. The '-u' flag can change the default size. Use '-f list' to list the supported file system types. If not given, autodetection methods are used.</dd> 
<dt>-h</dt> 
<dd>Display the contents in hexdump</dd> 
<dt>-s</dt> 
<dd>Display statistics on the image (unit size, file block size, and number of fragments).</dd> 
<dt>-u unit_size</dt> 
<dd>Specify the size of the default data unit for raw, blkls, and swap images.</dd> 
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
<dt>-w</dt> 
<dd>Display the contents in an HTML table format.</dd> 
<dt>image [images]</dt> 
<dd>The disk or partition image to read, whose format is given with '-i'. Multiple image file names can be given if the image is split into multiple segments. If only one image file is given, and its name is the first in a sequence (e.g., as indicated by ending in '.001'), subsequent image segments will be included automatically.</dd> 
<dt>unit_addr</dt> 
<dd>Address of the disk unit to display. The size of a unit on this file system can be determined using the -s option.</dd> 
<dt>num</dt> 
<dd>Number of data units to display.  </dd>
</dl>
<p>The basic functionality of <b>blkcat</b> can also be achieved using <b>dd.</b> To determine which inode has allocated a given unit, the <b><a href="/docs/linux/man/1-ifind/">ifind</a>(1)</b> command can be used.</p>
 <h2>EXAMPLES</h2>
<p># blkcat -hw image 264 4</p>
<p>or</p>
<p># blkcat -hw image 264</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ifind/">ifind</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>Brian Carrier &lt;carrier at sleuthkit dot org&gt;</p>
<p>Send documentation updates to &lt;doc-updates at sleuthkit dot org&gt;</p>
