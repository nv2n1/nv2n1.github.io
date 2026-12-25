---
title: "File::MimeInfo::Magic(3)"
name: "file-mimeinfo-magic"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-mimeinfo-magic/"
description: "File::MimeInfo::Magic – Determine file type with magic"
---

<p>File::MimeInfo::Magic – Determine file type with magic</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::MimeInfo::Magic;
    my $mime_type = mimetype($file);</code></pre><h2>DESCRIPTION</h2>
<p>This module inherits from File::MimeInfo, it is transparent to its functions but adds support for the freedesktop magic file.</p>
<p>Magic data is hashed when you need it for the first time. If you want to force hashing earlier use the rehash() function.</p> <h2>EXPORT</h2>
<p>The method &quot;mimetype&quot; is exported by default. The methods &quot;magic&quot;, &quot;inodetype&quot;, &quot;globs&quot; and &quot;describe&quot; can be exported on demand.</p> <h2>METHODS</h2>
<p>See also File::MimeInfo for methods that are inherited.</p>
<dl> 
<dt>mimetype($file)</dt> 
<dd>Returns a mime-type string for $file, returns undef on failure. <p>This method bundles inodetype(), globs() and magic().</p> <p>Magic rules with an priority of 80 and higher are checked before globs() is called, all other magic rules afterwards.</p> <p>If this doesn't work the file is read and the mime-type defaults to 'text/plain' or to 'application/octet-stream' when the first ten chars of the file match ascii control chars (white spaces excluded). If the file doesn't exist or isn't readable &quot;undef&quot; is returned.</p> <p>If $file is an object reference only &quot;magic&quot; and the default method are used. See below for details.</p> </dd> 
<dt>magic($file)</dt> 
<dd>Returns a mime-type string for $file based on the magic rules, returns undef on failure. <p>$file can be an object reference, in that case it is supposed to have a seek() and a read() method. This allows you for example to determine the mimetype of data in memory by using IO::Scalar.</p> <p>Be aware that when using a filehandle or an &quot;IO::&quot; object you need to set the &quot;:utf8&quot; binmode yourself if appropriate.</p> </dd> 
<dt>rehash()</dt> 
<dd>Rehash the data files. Glob and magic information is preparsed when this method is called. <p>If you want to by-pass the XDG basedir system you can specify your database directories by setting @File::MimeInfo::DIRS. But normally it is better to change the XDG basedir environment variables.</p> </dd> 
<dt>&quot;default&quot;</dt> 
 
<dt>&quot;describe&quot;</dt> 
 
<dt>&quot;extensions&quot;</dt> 
 
<dt>&quot;globs&quot;</dt> 
 
<dt>&quot;inodetype&quot;</dt> 
<dd>These routines are imported from File::MimeInfo.</dd>
</dl> <h2>SEE ALSO</h2>
<p>File::MimeInfo</p> <h2>LIMITATIONS</h2>
<p>Only word sizes of 1, 2 or 4 are supported. Any other word size is ignored and will cause a warning.</p> <h2>AUTHOR</h2>
<p>Jaap Karssenberg &lt;pardus@cpan.org&gt; Maintained by Michiel Beijen &lt;mb@x14.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003, 2012 Jaap G Karssenberg. All rights reserved. Copyright (c) 2013-2026 Michiel W. Beijen. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
