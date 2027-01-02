---
title: "recoverdm(1)"
name: "recoverdm"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recoverdm/"
description: "recoverdm – recover files on disks with damaged sectors"
---

<p><b>recoverdm </b>- recover files on disks with damaged sectors</p> <h2>SYNOPSIS</h2>
<pre><code>recoverdm -t &lt;type&gt; -i &lt;file/device-in&gt; -o &lt;output_file&gt; [-l &lt;sectors_file&gt;] [-n retries]
          [-s rotation_speed] [-r retries] [-b start_offset] [-p skip_blocks_count]</code></pre><h2>DESCRIPTION</h2>
<p><b>recoverdm</b> recover disks with bad sectors. You can recover files as well complete devices. In case it finds sectors which simply cannot be recovered, it writes an empty sector to the output file and continues. <br/>
</p>
<p>When recovering a CD or a DVD and the program cannot read the sector in &quot;normal mode&quot;, then the program will try to read the sector in &quot;RAW mode&quot; (without error checking etc.). This toolkit also has a utility called mergebad which merges multiple images into one.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-t</b> &lt;type&gt;</b></dt> 
<dd>See the above table to choose a value for &lt;type&gt;.</dd> 
<dt><b><b>-i</b> &lt;file/device-in&gt;</b></dt> 
<dd>Device or file to recover.</dd> 
<dt><b><b>-o</b> &lt;output_file&gt;</b></dt> 
<dd>File where to write to. This file should not already exist.</dd> 
<dt><b><b>-l</b> &lt;sectors_file&gt;</b></dt> 
<dd>Generates a mapfile containing checksums and a list of bad sectors. This mapfile can then be used with mergebad to create one correct image from several damaged images.</dd> 
<dt><b><b>-n</b> <i>retries</i></b></dt> 
<dd>Number of <i>retries</i> before going on with next sector. Default is 6. For CDROMs it is advised to use 1.</dd> 
<dt><b><b>-s</b> <i>rotation_speed</i></b></dt> 
<dd>Rotation speed of CDROM/DVD. Default is 1.</dd> 
<dt><b><b>-r</b> <i>retries</i></b></dt> 
<dd>Number of <i>retries</i> while reading in RAW mode before going on with next sector. Default is 6. It is advised to use at least 3.</dd> 
<dt><b><b>-b</b> <i>start_offset</i></b></dt> 
<dd>Point to start.</dd> 
<dt><b><b>-p</b> <i>skip_blocks_count</i></b></dt> 
<dd>How many sectors are skipped after non-read one. Use more to speed-up the recover process. Default is 1.</dd>
</dl> <h2>TYPE OF DEVICES</h2>
<p>These are the values can be used with <b>-t</b> option:</p>

<pre>    FILE            1
    FLOPPY          10
    FLOPPY_IDE      11
    FLOPPY_SCSI     12
    CDROM_IDE       20
    CDROM_SCSI      21
    DVD_IDE         30
    DVD_SCSI        31
    DISK_IDE        40
    DISK_SCSI       41</pre> <h2>SEE ALSO</h2>
<p><b>mergebad</b>(1)</p> <h2>AUTHOR</h2>
<p>The <b>recoverdm</b> was written by Folkert van Heusden &lt;folkert@vanheusden.com&gt;.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>
