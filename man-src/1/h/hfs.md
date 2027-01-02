---
title: "hfs(1)"
name: "hfs"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfs/"
description: "hfs – shell for manipulating HFS volumes"
---

<p>hfs – shell for manipulating HFS volumes</p> <h2>SYNOPSIS</h2>
<pre><code>hfs [hfs-path [partition-no]]</code></pre><h2>DESCRIPTION</h2>
<p><b>hfs</b> is an interactive command-oriented tool for manipulating HFS volumes. <b>hfs</b> is based on the Tcl interpreter, so basic Tcl constructs can be used in addition to the following commands:</p>
<dl> 
<dt><b>mount</b> path [partition-no]</dt> 
<dd>The specified UNIX path is opened as an HFS volume. If a partition number <i>n</i> is specified and the volume source is located on a partitioned medium, the <i>n</i>th discovered HFS partition will be mounted. The default <i>partition-no</i> is 1.</dd> 
<dt><b>umount</b> [path]</dt> 
<dd>The volume previously mounted from the specified path (or the current volume, if none specified) is unmounted.</dd> 
<dt><b>vol</b> path</dt> 
<dd>The volume previously mounted from the specified path is made current.</dd> 
<dt><b>info</b></dt> 
<dd>General information about the currently mounted volume is displayed. This information is also displayed automatically when the volume is mounted.</dd> 
<dt><b>pwd</b></dt> 
<dd>The full path to the current working HFS directory is displayed.</dd> 
<dt><b>cd</b> [hfs-path]</dt> 
<dd>The current working directory is changed to the given HFS path. If no path is given, the working directory is changed to the root of the volume.</dd> 
<dt><b>dir</b> [hfs-path]</dt> 
<dd>A directory listing of the specified HFS directory is displayed. If no path is given, the contents of the current working directory are shown.</dd> 
<dt><b>mkdir</b> hfs-path</dt> 
<dd>A new, empty directory is created with the specified path.</dd> 
<dt><b>rmdir</b> hfs-path</dt> 
<dd>The specified directory is removed. It must be empty.</dd> 
<dt><b>create</b> hfs-path [type [creator]]</dt> 
<dd>An empty file is created with the specified path. The Macintosh type and creator may be specified, or they will default to <b>TEXT</b> and <b>UNIX</b>, respectively.</dd> 
<dt><b>del</b> hfs-path</dt> 
<dd>Both forks of the specified file are deleted.</dd> 
<dt><b>stat</b> hfs-path</dt> 
<dd>Status information about the specified HFS path-identified entity is displayed.</dd> 
<dt><b>cat</b> hfs-path</dt> 
<dd>The data fork of the specified HFS file is displayed.</dd> 
<dt><b>copyin</b> unix-path [hfs-path [mode]]</dt> 
<dd>The specified UNIX file is copied to the named HFS destination path. Unless specified otherwise, the file will be copied into the current HFS working directory using a heuristically chosen mode. The <i>mode</i> may be one of: <b>macb</b> (MacBinary II), <b>binh</b> (BinHex), <b>text</b>, or <b>raw</b>.</dd> 
<dt><b>copyout</b> hfs-path [unix-path [mode]]</dt> 
<dd>The specified HFS file is copied into the named UNIX destination path. Unless specified otherwise, the file will be copied into the current UNIX working directory using a heuristically chosen mode. The modes are the same as for <b>copyin</b>.</dd> 
<dt><b>format</b> path [partition-no [volume-name]]</dt> 
<dd>The specified UNIX path is initialized as an empty HFS volume with the given name, and this volume is subsequently mounted. The default volume name is <b>Untitled</b>.</dd>
</dl>
<p>The shell is scriptable, however it should be understood that the above commands are actually implemented by Tcl procedures prefixed with the character &quot;h&quot;, e.g. hmount, hcd, etc., in order to avoid name collisions with other Tcl utilities. The &quot;h&quot; may be omitted in interactive use for convenience.</p> <h2>SEE ALSO</h2>
<p>hfsutils(1), xhfs(1)</p> <h2>BUGS</h2>
<p><b>cat</b> can only display the data fork of a file. Text translations are performed unconditionally on the output. Furthermore, binary data cannot be handled properly from within Tcl scripts since the character with value 0 cannot be represented in Tcl strings. Use <b>copyout</b> to copy files without these limitations.</p> <h2>AUTHOR</h2>
<p>Robert Leslie &lt;rob@mars.org&gt;</p>
