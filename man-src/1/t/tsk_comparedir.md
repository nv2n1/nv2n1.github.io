---

title: "tsk_comparedir(1)"
name: "tsk_comparedir"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsk_comparedir/"
description: "tsk_comparedir – compare the contents of a directory with the contents of an image or local device."
---

<p>tsk_comparedir – compare the contents of a directory with the contents of an image or local device.</p> <h2>SYNOPSIS</h2>
<pre><code>tsk_comparedir [-vV] [-n start_inum ] [ -f fstype ] [ -i imgtype ] [ -b dev_sector_size ] [ -o sector_offset ] image [images] comparison_directory</code></pre><h2>DESCRIPTION</h2>
<p><b>tsk_comparedir</b> compares the contents of <i>image</i> to the contents of <i>comparison_directory.</i> This can be useful for detecting rootkits and when testing. Rootkits can be detected by comparing the contents of a local directory and a local raw device. The rootkits typically don't hide data when it is read directly from the raw device.</p>
<p>The arguments are as follows:</p>
<dl> 
<dt>-o sector_offset</dt> 
<dd>Sector offset for a partition in the image or device to compare with.</dd> 
<dt>-n start_inum</dt> 
<dd>Starting inum for a directory in the image to start the comparison at.</dd> 
<dt>-v</dt> 
<dd>verbose output to stderr</dd> 
<dt>-V</dt> 
<dd>Print version</dd> 
<dt>-f fstype</dt> 
<dd>Specify the file system type. Use '-f list' to list the supported file system types. If not given, autodetection methods are used.</dd> 
<dt>-i imgtype</dt> 
<dd>The format of the image file, such as raw. Use '-i list' to list the supported types. If not given, autodetection methods are used.</dd> 
<dt>-b dev_sector_size</dt> 
<dd>The size (in bytes) of the device sectors. If not given, autodetection methods are used.</dd> 
<dt>image [images]</dt> 
<dd>The disk or partition image to read, whose format is given with '-i'. Multiple image file names can be given if the image is split into multiple segments. If only one image file is given, and its name is the first in a sequence (e.g., as indicated by ending in '.001'), subsequent image segments will be included automatically.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To compare the directories in image.dd to those in directory:</p>
<p>	# tsk_comparedir ./image.dd ./directory</p>

 <h2>AUTHOR</h2>
<p>Brian Carrier &lt;carrier at sleuthkit dot org&gt;</p>
<p>Send documentation updates to &lt;doc-updates at sleuthkit dot org&gt;</p>
