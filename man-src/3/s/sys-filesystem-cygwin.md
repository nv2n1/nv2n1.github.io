---
title: "Sys::Filesystem::Cygwin(3)"
name: "sys-filesystem-cygwin"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-filesystem-cygwin/"
description: "Sys::Filesystem::Cygwin – Return Cygwin filesystem information to Sys::Filesystem"
---

<p>Sys::Filesystem::Cygwin – Return Cygwin filesystem information to Sys::Filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>See Sys::Filesystem.</code></pre><h2>INHERITANCE</h2>
<pre>  Sys::Filesystem::Cygwin
  ISA Sys::Filesystem::Unix
    ISA UNIVERSAL
</pre> <h2>METHODS</h2>
<dl> 
<dt><b>version()</b></dt> 
<dd>Return the version of the (sub)module.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>The following is a list of filesystem properties which may be queried as methods through the parent Sys::Filesystem object.</p>
<dl> 
<dt>device</dt> 
<dd>Device mounted.</dd> 
<dt>mount_point</dt> 
<dd>Mount point.</dd> 
<dt>fs_vfstype</dt> 
<dd>Filesystem type.</dd> 
<dt>fs_mntops</dt> 
<dd>Mount options.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://cygwin.com/cygwin-ug-net/using.html&gt;</p> <h2>AUTHOR</h2>
<p>Nicola Worthington &lt;nicolaw@cpan.org&gt; - &lt;http://perlgirl.org.uk&gt;</p>
<p>Jens Rehsack &lt;rehsack@cpan.org&gt; - &lt;http://www.rehsack.de/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004,2005,2006 Nicola Worthington.</p>
<p>Copyright 2008-2020 Jens Rehsack.</p>
<p>This software is licensed under The Apache Software License, Version 2.0.</p>
<p>&lt;http://www.apache.org/licenses/LICENSE-2.0&gt;</p>
