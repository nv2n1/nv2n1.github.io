---
title: "fuseiso9660(1)"
name: "fuseiso9660"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fuseiso9660/"
description: "fuseiso – FUSE module to mount ISO filesystem images"
---

<p>fuseiso – FUSE module to mount ISO filesystem images</p> <h2>SYNOPSIS</h2>
<p>fuseiso [-npch] [FUSE library options] &lt;ISO image&gt; &lt;mount point&gt;</p><p>fuseiso [-npch] &lt;ISO image&gt; &lt;mount point&gt; [FUSE library options]</p><h2>DESCRIPTION</h2>
<p>With FUSE it is possible to implement a fully functional filesystem in a userspace program.</p>
<p><b>fuseiso</b> provides a module to mount ISO filesystem images using FUSE.</p>
<p><b>fuseiso</b> can read ISO, BIN and NRG images containing ISO9660 filesystems. Along with it, it supports some common extensions, like Joliet, RockRidge and zisofs.</p>
<p>It also supports non-standard images, like CloneCD's IMGs and Alcohol 120%'s MDFs, as their format looks exactly like BIN images. One major limitation of BIN images is that <b>fuseiso</b> does not handle CUE files in any way, and thus can only work with the first track of those images.</p>
<p>Other formats like CCD, ISZ and MDS are not supported, since their format is not public and no one knows it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>Do <i>not</i> maintain <i>~/.mtab.fuseiso</i>.</dd> 
<dt><b>-p</b></dt> 
<dd>Maintain mount point, create it if it doesn't exist and delete it on exit.</dd> 
<dt><b>-c</b><i> iocharset</i></dt> 
<dd>Specify <i>iocharset</i> for Joliet filesystems (defaults to UTF-8). Run <i>iconv --list</i> for a list of known character sets.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help screen and exit.</dd>
</dl> <h3>FUSE library options</h3>
<dl> 
<dt><b>-o</b><i> opts</i></dt> 
<dd>Use the specified mount options. The opts argument is a comma-separated list. Refer to <a href="https://manpages.debian.org/mount/mount.8#FILESYSTEM-INDEPENDENT_MOUNT_OPTIONS">FILESYSTEM-INDEPENDENT_MOUNT_OPTIONS</a> and <a href="https://manpages.debian.org/fuse3/mount.fuse3.8#OPTIONS">OPTIONS</a> for available options.</dd> 
<dt><b>-s</b></dt> 
<dd>Run single-threaded.</dd> 
<dt><b>-f</b></dt> 
<dd>Run in foreground, do not daemonize.</dd> 
<dt><b>-d</b></dt> 
<dd>Run in foreground and print debug information.</dd> 
<dt><b>-V</b></dt> 
<dd>Print libfuse version information and exit.</dd>
</dl>  <h2>AUTHOR</h2>
<p><b>fuseiso</b> was written by Dmitry Morozhnikov &lt;dmiceman@mail.ru&gt;.</p>
<p>This manual page was written by David Paleino &lt;dapal@debian.org&gt; and has been revised by Sven Geuer &lt;sge@debian.org&gt;, for the Debian project (and may be used by others).</p>
