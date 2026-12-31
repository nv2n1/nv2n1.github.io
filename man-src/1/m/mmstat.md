---

title: "mmstat(1)"
name: "mmstat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmstat/"
description: "mmstat – Display details about the volume system (partition tables)"
---

<p>mmstat – Display details about the volume system (partition tables)</p> <h2>SYNOPSIS</h2>
<pre><code>mmstat [-t mmtype ] [-o offset ] [ -i imgtype ] [-b dev_sector_size] [-vV] image [images]</code></pre><h2>DESCRIPTION</h2>
<p><b>mmstat</b> displays the general details of a volume system, which includes partition tables and disk labels. Mainly, the type is given.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt>-t mmtype</dt> 
<dd>Specify the media management type. Use '-t list' to list the supported types. If not given, autodetection methods are used.</dd> 
<dt>-o offset</dt> 
<dd>Specify the offset into the image where the volume containing the partition system starts. The relative offset of the partition system will be added to this value.</dd> 
<dt>-b dev_sector_size</dt> 
<dd>The size, in bytes, of the underlying device sectors. If not given, the value in the image format is used (if it exists) or 512-bytes is assumed.</dd> 
<dt>-i imgtype</dt> 
<dd>Identify the type of image file, such as raw. Use '-i list' to list the supported types. If not given, autodetection methods are used.</dd> 
<dt>-v</dt> 
<dd>Verbose output of debugging statements to stderr</dd> 
<dt>-V</dt> 
<dd>Display version</dd> 
<dt>image [images]</dt> 
<dd>The disk or partition image to read, whose format is given with '-i'. Multiple image file names can be given if the image is split into multiple segments. If only one image file is given, and its name is the first in a sequence (e.g., as indicated by ending in '.001'), subsequent image segments will be included automatically.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Brian Carrier &lt;carrier at sleuthkit dot org&gt;</p>
<p>Send documentation updates to &lt;doc-updates at sleuthkit dot org&gt;</p>
