---
title: "gzbd-viewer(8)"
name: "gzbd-viewer"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gzbd-viewer/"
description: "gzbd-viewer – zoned block devices zone state graphical interface"
---

<p>gzbd-viewer – zoned block devices zone state graphical interface</p>
 <h2>SYNOPSIS</h2>
<pre><code>gzbd-viewer [options] device</code></pre><h2>DESCRIPTION</h2>
<p><b>gzbd-viewer</b> is used to dynamically display the state of zones of a zoned block device. Each zone is displayed as a box representing the sector range of the zone. A zone box is filled with different colors based on the zone type and on the use of sectors within the zone. The condition of zones is indicated by highlighting a zone box border with different colors.</p>
<p><b>Zone type and usage color codes</b></p>
<table> <tr> <td>Magenta</td> <td>Conventional zones</td> </tr> <tr> <td>Red</td> <td>Written sectors of a sequential zone</td> </tr> <tr> <td>Green</td> <td>Unwritten and usable sectors of a sequential zone</td> </tr> <tr> <td>Rosy brown</td> <td>Unusable sectors of a sequential zone</td> </tr>
</table>
<p><b>Zone condition color codes</b></p>
<table> <tr> <td>Light blue</td> <td>Explicitly opened zones</td> </tr> <tr> <td>Dark blue</td> <td>Implicitly opened zones</td> </tr> <tr> <td>Dark orange</td> <td>Closed zones</td> </tr> <tr> <td>Grey</td> <td>Offline zones</td> </tr>
</table>

<p>The <i>device</i> argument must be the pathname of the target zoned block device.</p>

<p>By default, <b>gzbd-viewer</b> will display at most 100 zones using a 10 x 10 grid. This default display size can be changed using options as explained below.</p>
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
<dt><b>-i</b>,<b> --interval </b><i>msec</i></dt> 
<dd>Set refresh interval to <i>msec</i> milliseconds (default: 500).</dd> 
<dt><b>-w</b>,<b> --width </b><i>columns</i></dt> 
<dd>Display zones in a matrix of <i>columns</i> columns.</dd> 
<dt><b>-h</b>,<b> --height </b><i>rows</i></dt> 
<dd>Display zones in a matrix of <i>rows</i> rows.</dd> 
<dt><b>-b</b>,<b> --block </b><i>size</i></dt> 
<dd>Use <i>size</i> as the unit for displaying a zone position, length and write pointer position instead of the default byte value.</dd> 
<dt><b>--display=DISPLAY</b></dt> 
<dd>Specify the X display to use.  </dd>
</dl> <h2>AUTHOR</h2>
<pre>Damien Le Moal &lt;damien.lemoal@wdc.com&gt;</pre>
 <h2>SEE ALSO</h2>
<p><b>zbd</b>(8)<b>, </b>gzbd<b>(8)</b></p>
 <h2>AVAILABILITY</h2>
<p>The gzbd-viewer utility is part of the libzbd library available from <a href="https://github.com/westerndigitalcorporation/libzbd">https://github.com/westerndigitalcorporation/libzbd</a>.</p>
