---
title: "Sys::Filesystem::Solaris(3)"
name: "sys-filesystem-solaris"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-filesystem-solaris/"
description: "Sys::Filesystem::Solaris – Return Solaris filesystem information to Sys::Filesystem"
---

<p>Sys::Filesystem::Solaris – Return Solaris filesystem information to Sys::Filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>See Sys::Filesystem.</code></pre><h2>INHERITANCE</h2>
<pre>  Sys::Filesystem::Solaris
  ISA Sys::Filesystem::Unix
    ISA UNIVERSAL
</pre> <h2>METHODS</h2>
<dl> 
<dt>version ()</dt> 
<dd>Return the version of the (sub)module.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>The following is a list of filesystem properties which may be queried as methods through the parent Sys::Filesystem object.</p>
<dl> 
<dt>device</dt> 
<dd>Resource name.</dd> 
<dt>device_to_fsck</dt> 
<dd>The raw device to fsck.</dd> 
<dt>mount_point</dt> 
<dd>The default mount directory.</dd> 
<dt>fs_vfstype</dt> 
<dd>The name of the file system type.</dd> 
<dt>fs_freq</dt> 
<dd>The number used by fsck to decide whether to check the file system automatically.</dd> 
<dt>mount_at_boot</dt> 
<dd>Whether the file system should be mounted automatically by mountall.</dd> 
<dt>fs_mntops</dt> 
<dd>The file system mount options.</dd> 
<dt>time</dt> 
<dd>The time at which the file system was mounted.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Solaris::DeviceTree</p> <h2>AUTHOR</h2>
<p>Nicola Worthington &lt;nicolaw@cpan.org&gt; - &lt;http://perlgirl.org.uk&gt;</p>
<p>Jens Rehsack &lt;rehsack@cpan.org&gt; - &lt;http://www.rehsack.de/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004,2005,2006 Nicola Worthington.</p>
<p>Copyright 2009-2020 Jens Rehsack.</p>
<p>This software is licensed under The Apache Software License, Version 2.0.</p>
<p>&lt;http://www.apache.org/licenses/LICENSE-2.0&gt;</p>
