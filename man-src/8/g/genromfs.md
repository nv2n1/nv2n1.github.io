---
title: "genromfs(8)"
name: "genromfs"
section: "8"
letter: "g"
url: "/docs/linux/man/8-genromfs/"
description: "genromfs – create a romfs image"
---

<p>genromfs – create a romfs image</p> <h2>SYNOPSIS</h2>
<pre><code>genromfs -f device [ -d source ] [ -V label ] [ -a alignment ] [ -A alignment,pattern ] [ -x pattern ] [ -v ]</code></pre><h2>DESCRIPTION</h2>
<p><b>genromfs</b> is used to create a romfs file system image, usually directly on a block device, or for test purposes, in a plain file. It is the <i>mkfs</i> equivalent of other filesystems.</p>
<p><b>genromfs</b> will scan the current directory and its subdirectories, build a romfs image from the files found, and output it to the file or device you specified.</p>
<p>During scanning, it recognizes a special notation. If a file begins with the @ sign (and is empty otherwise), it refers to a device special node in the format: <b>@name,type,major,minor.</b> type can be <i>b</i> for block devices, <i>c</i> for character devices, and <i>p</i> for fifos. The linux virtual console 1 can thus be included as a file with the name: <b>@tty1,c,4,1</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> output</i></dt> 
<dd>Specifies the file to output the image to. This option is required.</dd> 
<dt><b>-d</b><i> source</i></dt> 
<dd>Use the specified directory as the source, not the current directory.</dd> 
<dt><b>-V</b><i> label</i></dt> 
<dd>Build the image with the specified volume label. Currently it is not used by the kernel, but it will be recorded in the image.</dd> 
<dt><b>-a</b><i> alignment</i></dt> 
<dd>Align regular files to a larger boundary. <b>genromfs</b> will align data of each regular file in the resulting image to the specified alignment, while keeping the image compatible with the original romfs definition (by adding pad bytes between last node before the file and file's header). By default, <b>genromfs</b> will guarantee only an alignment of 16 bytes.</dd> 
<dt><b>-A</b><i> alignment,pattern</i></dt> 
<dd>Align objects matching shell wildcard pattern to alignment bytes. If one object matches more patterns, then the highest alignment is chosen. Alignment has to be a power of two. Patterns either don't contain any slashes, in which case files matching those patterns are matched in all directories, or start with a leading slash, in which case they are matched against absolute paths inside of the romfs filesystem (that is, as if you chrooted into the rom filesystem).</dd> 
<dt><b>-x</b><i> pattern</i></dt> 
<dd>Allow to exclude files that match a pattern. It's useful to exclude CVS directories and backup files (ending in a '~').</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose operation, <b>genromfs</b> will print each file which is included in the image, along with its offset.</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b>
   genromfs -d root -f /dev/fd0 -V 'Secret labs install disk'</b>
</pre>
<p>All files in the <i>root</i> directory will be written to <b>/dev/fd0</b> as a new romfs filesystem image.</p>

<pre><b>
   genromfs -d root -f /dev/fd0 -A 2048,/.. -A '4096,*.boot' -a 512 -V 'Bootable floppy'</b>
</pre>
<p>Generate the image and place file data of all regular files on 512 bytes boundaries or on 4K boundaries, if they have the .boot extension. Additionally, align the romfs header of the '..' entry in the root directory on a 2K boundary. Effectively, this makes sure that the romfs image uses the least possible space in the first 2048 bytes.</p>
<p>You can use the generated image (if you have the romfs module loaded, or compiled into the kernel) via:</p>

<pre><b>
   mount -t romfs /dev/fd0 /mnt</b>
</pre>
 <h2>AUTHOR</h2>
<p>This manual page was initially written by Christoph Lameter &lt;clameter@debian.org&gt;, for the Debian GNU/Linux system.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b>mkisofs</b>(8)</p>
