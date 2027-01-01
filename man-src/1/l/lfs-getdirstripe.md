---
title: "lfs-getdirstripe(1)"
name: "lfs-getdirstripe"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-getdirstripe/"
description: "lfs-getdirstripe – list the layout pattern of a given directory"
---

<p>lfs-getdirstripe – list the layout pattern of a given directory</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs getdirstripe</code></td> <td>[<b>-cDhHimOrRTvXy</b>]... <i>DIR</i>...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Get the layout pattern of striped directories. This <b>lfs</b>(1) command is similar to <b>lfs getstripe</b>, but is used for the directory layout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>-T</b>, <b>--mdt-count</b></dt> 
<dd>Only show the number of MDTs the directory is striped across.</dd> 
<dt><b>-D</b>, <b>--default</b></dt> 
<dd>Show the default layout used when creating new subdirectories.</dd> 
<dt><b>-F</b>, <b>--fid</b></dt> 
<dd>Show only the 128-bit unique Lustre File Identifier (FID).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage message.</dd> 
<dt><b>-H</b>, <b>--mdt-hash</b></dt> 
<dd>Only show the hash function being used for this directory. Also shows hash flags, such as overstriping (&gt;1 stripe per MDT).</dd> 
<dt><b>--hex-idx</b></dt> 
<dd>Print MDT indexes in hexadecimal rather than decimal.</dd> 
<dt><b>-i</b>, <b>-m</b>, <b>--mdt-index</b></dt> 
<dd>Only show the master MDT index of the directory.</dd> 
<dt><b>-O</b>, <b>--obd</b>=<i>FSNAME-MDTnnnn_UUID</i></dt> 
<dd>Limit the returned directories to those with objects on a specific MDT, whose UUID is <i>FSNAME-MDTnnnn_UUID.</i></dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>The default behavior when a directory is specified is to list the striping information for all sub-directories within the specified directory. This can be expanded with <b>--recursive</b>, which will recurse into all subdirectories.</dd> 
<dt><b>-R</b>, <b>--raw</b></dt> 
<dd>Print MDT index in raw format without converting to a name.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print verbose information about the directory striping.</dd> 
<dt><b>-X</b>, <b>--max-inherit</b></dt> 
<dd>Show the inherit depth of default layout.</dd> 
<dt><b>-y</b>, <b>--yaml</b></dt> 
<dd>Show the layout in YAML format for easier parsing.</dd> 
<dt><b>--max-inherit-rr</b></dt> 
<dd>Show the inherit depth of default layout to roundrobin mkdir.</dd>
</dl> <h2>EXAMPLES</h2>
<p>List the striping information of sub-directories, that are located on MDT1, under <b>/mnt/lustre/dir1:</b></p> <pre><b># lfs getdirstripe -O lustre-MDT0001_UUID -r /mnt/lustre/dir1</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lfs getdirstripe</b> is part of the <b>lustre</b>(7) filesystem package since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-getstripe</b>(1), <b>lfs-setdirstripe</b>(1), <b>lustre</b>(7)</p>
