---
title: "Sys::Filesystem::Darwin(3)"
name: "sys-filesystem-darwin"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-filesystem-darwin/"
description: "Sys::Filesystem::Darwin – Return Darwin (Mac OS X) filesystem information to Sys::Filesystem"
---

<p>Sys::Filesystem::Darwin – Return Darwin (Mac OS X) filesystem information to Sys::Filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>See Sys::Filesystem.</code></pre><h2>DESCRIPTION</h2>
<p>The filesystem information is taken from diskutil, the system utility supplied on Mac OS X.</p> <h2>INHERITANCE</h2>
<pre>  Sys::Filesystem::Darwin
  ISA Sys::Filesystem::Unix
    ISA UNIVERSAL
</pre> <h2>METHODS</h2>
<dl> 
<dt>version ()</dt> 
<dd>Return the version of the (sub)module.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>The following is a list of filesystem properties which may be queried as methods through the parent Sys::Filesystem object.</p>
<p>The property 'label' is also set, but cannot be queried by Sys::Filesystem yet.</p>
<dl> 
<dt>mount_point</dt> 
<dd>The mount point (usually either '/' or '/Volumes/...').</dd> 
<dt>device</dt> 
<dd>The mounted device</dd> 
<dt>format</dt> 
<dd>Describes the type of the filesystem. So far I encountered the following types:</dd>
</dl> <dl> 
<dt>hfs</dt> 
<dd>The standard Mac OS X HFS(+) filesystem. Disk images (.dmg) and Mac Software DVDs normally also use the HFS(+) format.</dd> 
<dt>msdos</dt> 
<dd>DOS image files (e.g. floppy disk images)</dd> 
<dt>cd9660</dt> 
<dd>CD-ROM image files or real CD-ROMs</dd> 
<dt>cddafs</dt> 
<dd>Audio CDs</dd> 
<dt>udf</dt> 
<dd>UDF filesystem (e.g. DVDs)</dd>
</dl> 
<dl> 
<dt>(empty)</dt> 
<dd>For mounted FTP servers, disktool returns an empty filesystem type (ie, '').</dd>
</dl> <h2>BUGS</h2>
<p>Doesn't take /etc/fstab or /etc/xtab into account right now, since they are normally not used. Contact the author if you need this.</p> <h2>SEE ALSO</h2>
<p>Sys::Filesystem, diskutil</p> <h2>AUTHOR</h2>
<p>Christian Renz &lt;crenz@web42.com&gt;</p>
<p>Jens Rehsack &lt;rehsack@cpan.org&gt; - &lt;http://www.rehsack.de/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004,2005,2006 Nicola Worthington.</p>
<p>Copyright 2009-2020 Jens Rehsack.</p>
<p>This software is licensed under The Apache Software License, Version 2.0.</p>
<p>&lt;http://www.apache.org/licenses/LICENSE-2.0&gt;</p>
