---
title: "gzbd(8)"
name: "gzbd"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gzbd/"
description: "gzbd – zoned block device management graphical interface"
---

<p>gzbd – zoned block device management graphical interface</p>
 <h2>SYNOPSIS</h2>
<pre><code>gzbd [options] device</code></pre><h2>DESCRIPTION</h2>
<p><b>gzbd</b> is a graphical user interface allowing to view a zoned block device zones and to execute zone commands. The zone reset, open, close and finish commands can be applied to zones selected from the list of zones displayed. The list of zones displayed can be filtered based on zone type and condition. Zones are also represented graphically using colored boxes using a similar color coding as gzbd-viewer.</p>

<p>The <i>device</i> argument must be the pathname of the target zoned block device.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b>,<b> --help</b></dt> 
<dd>Show help options and exit.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options and exit.</dd> 
<dt><b>--help-gtk</b></dt> 
<dd>Show GTK+ options and exit.</dd> 
<dt><b>-v</b>,<b> --verbose</b></dt> 
<dd>Use libzbd verbose mode (for debug).</dd> 
<dt><b>-b</b>,<b> --block </b><i>size</i></dt> 
<dd>Use <i>size</i> as the unit for displaying a zone position, length and write pointer position instead of the default byte value.</dd> 
<dt><b>--display=DISPLAY</b></dt> 
<dd>Specify the X display to use.  </dd>
</dl> <h2>AUTHOR</h2>
<pre>Damien Le Moal &lt;damien.lemoal@wdc.com&gt;</pre>
 <h2>SEE ALSO</h2>
<p><b>zbd</b>(8)<b>, </b>gzbd-viewer<b>(8)</b></p>
 <h2>AVAILABILITY</h2>
<p>The gzbd utility is part of the libzbd library available from <a href="https://github.com/westerndigitalcorporation/libzbd">https://github.com/westerndigitalcorporation/libzbd</a>.</p>
