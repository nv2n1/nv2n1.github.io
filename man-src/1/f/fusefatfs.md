---
title: "fusefatfs(1)"
name: "fusefatfs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fusefatfs/"
description: "fusefatfs, vufusefatfs – mount FAT file systems using FUSE and vufuse"
---

<p>fusefatfs, vufusefatfs – mount FAT file systems using FUSE and vufuse</p> <h2>SYNOPSIS</h2>
<p>fusefatfs [-hVdfs] [-o options ] disk_image mountpoint</p><p>in a umvu session:</p><p>mount -t vufusefatfs [-o options ] disk_image mountpoint</p><h2>DESCRIPTION</h2>
<p><b>fusefatfs</b> mounts the file tree contained in <i>disk_image</i> on the directory <i>mountpoint</i>. It supports FAT12, FAT16, FAT32 and exFAT formats.</p>
<p><b>vufusefatfs</b> is the VUOS/vufuse submodule of <b>fusefatfs</b></p> <h2>OPTIONS</h2>
<p><b>fusefatfs</b> is build upon FUSE (Filesystem in Userspace) library. the complete set of available options depends upon the specific FUSE installed. Execute <b>fusefatfs -h</b> to retrieve the actual complete list.</p> <h3>general options</h3>
<dl> 
<dt><b>-o</b> opt,[opt...]</dt> 
<dd>FUSE and file specific mount options.</dd>
</dl>
<p><b>-h</b> display a usage and options summary <b>-V</b>   <b>--version</b> display version</p> <h3>fusefatfs specific options</h3>
<dl> 
<dt><b>-o ro</b></dt> 
<dd>mount the file system in read-only mode.</dd>
</dl>
<p><b>-o rw</b> mount the file system in read-write mode only if also <b>-o force</b> is present. Read-write mounting can potentially manage the file system structure so an extra option is required to test the awareness fo the user. <b>-o force</b> confirm the request of read-write access. <b>-o rw+</b> mount the file system in read-write mode, a shortcut of <b>-o rw,force</b>.</p> <h3>main FUSE mount options</h3>
<p>These options are not valid in VUOS/vufuse.</p>
<dl> 
<dt><b>-d</b>   <b>-o debug</b></dt> 
<dd>enable debug output (implies -f)</dd>
</dl>
<p><b>-f</b> foreground operation <b>-s</b> disable multi-threaded operation</p> <h2>SEE ALSO</h2>
<p><b>fuse</b>(8), <b>umvu</b>(1)</p> <h2>CREDITS</h2>
<p><b>fusefatfs</b> is based on the FAT file system module for embedded systems <b>fatfs</b> developed by ChaN: <i>http://elm-chan.org</i>.</p> <h2>AUTHOR</h2>
<p>VirtualSquare. Project leader: Renzo Davoli.</p>
