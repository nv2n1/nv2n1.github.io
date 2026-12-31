---

title: "tsk_recover(1)"
name: "tsk_recover"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsk_recover/"
description: "tsk_recover – Export files from an image into a local directory"
---

<p>tsk_recover – Export files from an image into a local directory</p> <h2>SYNOPSIS</h2>
<pre><code>tsk_recover [-vVae] [ -f fstype ] [ -i imgtype ] [ -b dev_sector_size ] [ -o sector_offset ] [ -d dir_inum ] image [images] output_dir</code></pre><h2>DESCRIPTION</h2>
<p><b>tsk_recover</b> recovers files to the <i>output_dir</i> from the <i>image.</i> By default recovers only unallocated files. With flags, it will export all files.</p>
<p>The arguments are as follows:</p>
<dl> 
<dt>-v</dt> 
<dd>verbose output to stderr</dd> 
<dt>-V</dt> 
<dd>Print version</dd> 
<dt>-a</dt> 
<dd>Recover allocated files only</dd> 
<dt>-e</dt> 
<dd>Recover all files (allocated and unallocated)</dd> 
<dt>-f fstype</dt> 
<dd>Specify the file system type. Use '-f list' to list the supported file system types. If not given, autodetection methods are used.</dd> 
<dt>-i imgtype</dt> 
<dd>The format of the image file, such as raw. Use '-i list' to list the supported types. If not given, autodetection methods are used.</dd> 
<dt>-b dev_sector_size</dt> 
<dd>The size (in bytes) of the device sectors. If not given, autodetection methods are used.</dd> 
<dt>-o sector_offset</dt> 
<dd>Sector offset for a volume to recover (recovers only that volume) If not given, will attempt to recover all volumes in image and save them to different folders.</dd> 
<dt>-d dir_inum</dt> 
<dd>Directory inum to recover from (must also specify a specific partition using -o or there must not be a volume system)</dd> 
<dt>image [images]</dt> 
<dd>The disk or partition image to read, whose format is given with '-i'. Multiple image file names can be given if the image is split into multiple segments. If only one image file is given, and its name is the first in a sequence (e.g., as indicated by ending in '.001'), subsequent image segments will be included automatically.</dd> 
<dt>output_dir</dt> 
<dd>The directory in which to save recovered files.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To recover only unallocated files from image.dd to the recovered directory:</p>
<p>	# tsk_recover ./image.dd ./recovered</p>
 <h2>AUTHOR</h2>
<p>Brian Carrier &lt;carrier at sleuthkit dot org&gt;</p>
<p>Send documentation updates to &lt;doc-updates at sleuthkit dot org&gt;</p>
