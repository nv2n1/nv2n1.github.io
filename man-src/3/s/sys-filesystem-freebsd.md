---
title: "Sys::Filesystem::Freebsd(3)"
name: "sys-filesystem-freebsd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-filesystem-freebsd/"
description: "Sys::Filesystem::Freebsd – Return Freebsd filesystem information to Sys::Filesystem"
---

<p>Sys::Filesystem::Freebsd – Return Freebsd filesystem information to Sys::Filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>See Sys::Filesystem.</code></pre><h2>INHERITANCE</h2>
<pre>  Sys::Filesystem::Freebsd
  ISA Sys::Filesystem::Unix
    ISA UNIVERSAL
</pre> <h2>METHODS</h2>
<dl> 
<dt>version ()</dt> 
<dd>Return the version of the (sub)module.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>The following is a list of filesystem properties which may be queried as methods through the parent Sys::Filesystem object.</p>
<dl> 
<dt>fs_spec</dt> 
<dd>Describes the block special device or remote filesystem to be mounted.</dd> 
<dt>fs_file</dt> 
<dd>Describes the mount point for the filesystem. For swap partitions, this field should be specified as none. If the name of the mount point contains spaces these can be escaped as \040.</dd> 
<dt>fs_vfstype</dt> 
<dd>Dscribes the type of the filesystem.</dd> 
<dt>fs_mntops</dt> 
<dd>Describes the mount options associated with the filesystem.</dd> 
<dt>fs_freq</dt> 
<dd>Used for these filesystems by the <b><a href="/docs/linux/man/8-dump/">dump</a></b>(8) command to determine which filesystems need to be dumped.</dd> 
<dt>fs_passno</dt> 
<dd>Used by the <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8) program to determine the order in which filesystem checks are done at reboot time.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Sys::Filesystem, Sys::Filesystem::Unix, <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Nicola Worthington &lt;nicolaw@cpan.org&gt; - &lt;http://perlgirl.org.uk&gt;</p>
<p>Jens Rehsack &lt;rehsack@cpan.org&gt; - &lt;http://www.rehsack.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004,2005,2006 Nicola Worthington.</p>
<p>Copyright 2009-2020 Jens Rehsack.</p>
<p>This software is licensed under The Apache Software License, Version 2.0.</p>
<p>&lt;http://www.apache.org/licenses/LICENSE-2.0&gt;</p>
