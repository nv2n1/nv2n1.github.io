---
title: "Sys::Filesystem::Mswin32(3)"
name: "sys-filesystem-mswin32"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-filesystem-mswin32/"
description: "Sys::Filesystem::Mswin32 – Return Win32 filesystem information to Sys::Filesystem"
---

<p>Sys::Filesystem::Mswin32 – Return Win32 filesystem information to Sys::Filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>See Sys::Filesystem.</code></pre><h2>INHERITANCE</h2>
<pre>  Sys::Filesystem::Mswin32
  ISA UNIVERSAL
</pre> <h2>METHODS</h2>
<dl> 
<dt>version ()</dt> 
<dd>Return the version of the (sub)module.</dd>
</dl> <h2>ATTRIBUTES</h2>
<dl> 
<dt>mount_point</dt> 
<dd>Mount point.</dd> 
<dt>device</dt> 
<dd>Device of the file system.</dd> 
<dt>mounted</dt> 
<dd>True when mounted.</dd>
</dl> <h2>AUTHOR</h2>
<p>Nicola Worthington &lt;nicolaw@cpan.org&gt; - &lt;http://perlgirl.org.uk&gt;</p>
<p>Jens Rehsack &lt;rehsack@cpan.org&gt; - &lt;http://www.rehsack.de/&gt;</p> <h2>BUGS AND LIMITATIONS</h2>
<p>As long no better data source as Win32::DriveInfo is available, only mounted drives are recognized, no UNC names neither file systems mounted to a path.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004,2005,2006 Nicola Worthington.</p>
<p>Copyright 2009-2020 Jens Rehsack.</p>
<p>This software is licensed under The Apache Software License, Version 2.0.</p>
<p>&lt;http://www.apache.org/licenses/LICENSE-2.0&gt;</p>
