---
title: "Sys::Filesystem::Unix(3)"
name: "sys-filesystem-unix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-filesystem-unix/"
description: "Sys::Filesystem::Unix – Return generic Unix filesystem information to Sys::Filesystem"
---

<p>Sys::Filesystem::Unix – Return generic Unix filesystem information to Sys::Filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>See Sys::Filesystem.</code></pre><h2>INHERITANCE</h2>
<pre>  Sys::Filesystem::Unix
  ISA UNIVERSAL
</pre> <h2>METHODS</h2>
<dl> 
<dt><b>version()</b></dt> 
<dd>Return the version of the (sub)module.</dd> 
<dt>readFsTab</dt> 
<dd>This method provides the capability to parse a standard unix fstab file. <p>It expects following arguments:</p> </dd>
</dl> <dl> 
<dt>fstabPath</dt> 
<dd>Full qualified path to the fstab file to read.</dd> 
<dt>fstabKeys</dt> 
<dd>The column names for the fstab file through an array reference.</dd> 
<dt>special_fs</dt> 
<dd>Hash reference containing the names of all special file systems having a true value as key.</dd>
</dl> <p>This method return true in case the specified file could be opened for reading, false otherwise.</p> <dl> 
<dt>readMntTab</dt> 
<dd>This method provides the capability to read abd parse a standard unix mount-tab file. The file is locked using flock after opening it. <p>It expects following arguments:</p> </dd>
</dl> <dl> 
<dt>mnttabPath</dt> 
<dd>Full qualified path to the mnttab file to read.</dd> 
<dt>mnttabKeys</dt> 
<dd>The column names for the mnttab file through an array reference.</dd> 
<dt>$special_fs</dt> 
<dd>Hash reference containing the names of all special file systems having a true value as key.</dd>
</dl> <p>This method return true in case the specified file could be opened for reading and locked, false otherwise.</p> <dl> 
<dt>readMounts</dt> 
<dd>This method is called to parse the information got from &quot;mount&quot; system command. It expects following arguments:</dd>
</dl> <dl> 
<dt>mount_rx</dt> 
<dd>Regular expression to extract the information from each mount line.</dd> 
<dt>pridx</dt> 
<dd>Array reference containing the index for primary keys of interest in match in following order: device, mount_point, type.</dd> 
<dt>keys</dt> 
<dd>Array reference of the columns of the match - in order of paranteses in regular expression.</dd> 
<dt>special</dt> 
<dd>Array reference containing the names of the special file system types.</dd> 
<dt>lines</dt> 
<dd>Array containing the lines to parse.</dd>
</dl> 
<dl> 
<dt>readSwap</dt> 
<dd>This method is called to parse the information from the swap status. It expects following arguments:</dd>
</dl> <dl> 
<dt>swap_rx</dt> 
<dd>Regular expression to extract the information from each swap status line. This regular expression should have exact one pair of parantheses to identify the swap device.</dd> 
<dt>lines</dt> 
<dd>Array containing the lines to parse.</dd>
</dl>  <h2>AUTHOR</h2>
<p>Nicola Worthington &lt;nicolaw@cpan.org&gt; - &lt;http://perlgirl.org.uk&gt;</p>
<p>Jens Rehsack &lt;rehsack@cpan.org&gt; - &lt;http://www.rehsack.de/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004,2005,2006 Nicola Worthington.</p>
<p>Copyright 2008-2020 Jens Rehsack.</p>
<p>This software is licensed under The Apache Software License, Version 2.0.</p>
<p>&lt;http://www.apache.org/licenses/LICENSE-2.0&gt;</p>
