---
title: "dumpimage(1)"
name: "dumpimage"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dumpimage/"
description: "dumpimage – extract data from U-Boot images"
---

<p>dumpimage – extract data from U-Boot images</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dumpimage</code></td> <td>[<b>-T</b> <i>type</i>] <b>-l </b><i>image</i></td> </tr>
</table><table> <tr> <td><code>dumpimage</code></td> <td>[<b>-T</b> <i>type</i>] [<b>-p</b> <i>position</i>] <b>-o </b><i>outfile</i> <i>image</i></td> </tr>
</table><table> <tr> <td><code>dumpimage</code></td> <td><b>-h</b></td> </tr>
</table><table> <tr> <td><code>dumpimage</code></td> <td><b>-V</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>dumpimage</b> lists and extracts data from U-Boot images. If <b>-l</b> is specified, <b>dumpimage</b> lists the components in <i>image</i>. Otherwise, <b>dumpimage</b> extracts the component at <i>position</i> to <i>outfile</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-l</b></dt> 
<dd>Print the header information for <i>image</i>, including a list of components.</dd> 
<dt><b>-o</b><i> outfile</i></dt> 
<dd>The file to write the dumped component to.</dd> 
<dt><b>-p</b><i> position</i></dt> 
<dd>Specify the <i>position</i> of the component to dump. This should be a numeric index, starting at 0. If not specified, the default <i>position</i> is 0.</dd> 
<dt><b>-T</b><i> type</i></dt> 
<dd>Specify the <i>type</i> of the image. If not specified, the image type will be automatically detected. A list of supported image types may be printed by running <b>mkimage -T list</b>.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs to the <a href="https://source.denx.de/u-boot/u-boot/issues">U-Boot bug tracker</a>.</p> <h2>EXAMPLES</h2>
<p>Create a multi-file image and then extract part of that image</p>

<pre>$ 
<b>mkimage -A x86 -O linux -T multi -n x86 \</b>
<b>-d vmlinuz:initrd.img:System.map multi.img</b>
Image Name:   x86
Created:      Thu Jul 25 10:29:13 2013
Image Type:   Intel x86 Linux Multi-File Image (gzip compressed)
Data Size:    13722956 Bytes = 13401.32 kB = 13.09 MB
Load Address: 00000000
Entry Point:  00000000
Contents:
   Image 0: 4040128 Bytes = 3945.44 kB = 3.85 MB
   Image 1: 7991719 Bytes = 7804.41 kB = 7.62 MB
   Image 2: 1691092 Bytes = 1651.46 kB = 1.61 MB
$ 
<b>dumpimage -p 2 -o System.map multi.img</b>
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkimage/">mkimage</a></b>(1)</p>
