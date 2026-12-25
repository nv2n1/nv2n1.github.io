---
title: "File::MimeInfo(3)"
name: "file-mimeinfo"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-mimeinfo/"
description: "File::MimeInfo – Determine file type from the file name"
---

<p>File::MimeInfo – Determine file type from the file name</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::MimeInfo;
  my $mime_type = mimetype($file);
  my $mime_type2 = mimetype('test.png');</code></pre><h2>DESCRIPTION</h2>
<p>This module can be used to determine the mime type of a file. It tries to implement the freedesktop specification for a shared MIME database.</p>
<p>For this module shared-mime-info-spec 0.13 was used.</p>
<p>This package only uses the globs file. No real magic checking is used. The File::MimeInfo::Magic package is provided for magic typing.</p>
<p>If you want to determine the mimetype of data in a memory buffer you should use File::MimeInfo::Magic in combination with IO::Scalar.</p>
<p>This module loads the various data files when needed. If you want to hash data earlier see the &quot;rehash&quot; methods below.</p> <h2>EXPORT</h2>
<p>The method &quot;mimetype&quot; is exported by default. The methods &quot;inodetype&quot;, &quot;globs&quot;, &quot;extensions&quot;, &quot;describe&quot;, &quot;mimetype_canon&quot; and &quot;mimetype_isa&quot; can be exported on demand.</p> <h2>METHODS</h2>
<dl> 
<dt>new()</dt> 
<dd>Simple constructor to allow Object Oriented use of this module. If you want to use this, include the package as &quot;use File::MimeInfo ();&quot; to avoid importing sub mimetype().</dd> 
<dt>mimetype($file)</dt> 
<dd>Returns a mimetype string for $file, returns undef on failure. <p>This method bundles &quot;inodetype&quot; and &quot;globs&quot;.</p> <p>If these methods are unsuccessful the file is read and the mimetype defaults to 'text/plain' or to 'application/octet-stream' when the first ten chars of the file match ascii control chars (white spaces excluded). If the file doesn't exist or isn't readable &quot;undef&quot; is returned.</p> </dd> 
<dt>inodetype($file)</dt> 
<dd>Returns a mimetype in the 'inode' namespace or undef when the file is actually a normal file.</dd> 
<dt>globs($file)</dt> 
<dd>Returns a mimetype string for $file based on the filename and filename extensions. Returns undef on failure. The file doesn't need to exist. <p>Behaviour in list context (wantarray) is unspecified and will change in future releases.</p> </dd> 
<dt>default($file)</dt> 
<dd>This method decides whether a file is binary or plain text by looking at the first few bytes in the file. Used to decide between &quot;text/plain&quot; and &quot;application/octet-stream&quot; if all other methods have failed. <p>The spec states that we should check for the ascii control chars and let higher bit chars pass to allow utf8. We try to be more intelligent using perl utf8 support.</p> </dd> 
<dt>extensions($mimetype)</dt> 
<dd>In list context, returns the list of filename extensions that map to the given mimetype. In scalar context, returns the first extension that is found in the database for this mimetype.</dd> 
<dt>&quot;describe($mimetype, $lang)&quot;</dt> 
<dd>Returns a description of this mimetype as supplied by the mime info database. You can specify a language with the optional parameter $lang, this should be the two letter language code used in the xml files. Also you can set the global variable $File::MimeInfo::LANG to specify a language. <p>This method returns undef when no xml file was found (i.e. the mimetype doesn't exist in the database). It returns an empty string when the xml file doesn't contain a description in the language you specified.</p> <p><i>Currently no real xml parsing is done, it trusts the xml files are nicely formatted.</i></p> </dd> 
<dt>mimetype_canon($mimetype)</dt> 
<dd>Returns the canonical mimetype for a given mimetype. Deprecated mimetypes are typically aliased to their canonical variants. This method only checks aliases, doesn't check whether the mimetype exists. <p>Use this method as a filter when you take a mimetype as input.</p> </dd> 
<dt>mimetype_isa($mimetype)</dt> 
 
<dt>&quot;mimetype_isa($mimetype, $mimetype)&quot;</dt> 
<dd>When give only one argument this method returns a list with mimetypes that are parent classes for this mimetype. <p>When given two arguments returns true if the second mimetype is a parent class of the first one.</p> <p>This method checks the subclasses table and applies a few rules for implicit subclasses.</p> </dd> 
<dt>has_mimeinfo_database()</dt> 
<dd>Check if there are mimeinfo database files available; returns 1 on success. If you don't have the shared-mime-info package installed or not in the PATH or @File::MimeInfo::DIRS does not contain database directories, you will not get the successful reply. <p>New in version 0.30.</p> </dd> 
<dt>rehash()</dt> 
<dd>Rehash the data files. Glob information is preparsed when this method is called. <p>If you want to by-pass the XDG basedir system you can specify your database directories by setting @File::MimeInfo::DIRS. But normally it is better to change the XDG basedir environment variables.</p> </dd> 
<dt>rehash_aliases()</dt> 
<dd>Rehashes the <i>mime/aliases</i> files.</dd> 
<dt>rehash_subclasses()</dt> 
<dd>Rehashes the <i>mime/subclasses</i> files.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>This module throws an exception when it can't find any data files, when it can't open a data file it found for reading or when a subroutine doesn't get enough arguments. In the first case you either don't have the freedesktop mime info database installed, or your environment variables point to the wrong places, in the second case you have the database installed, but it is broken (the mime info database should logically be world readable).</p> <h2>TODO</h2>
<p>Make an option for using some caching mechanism to reduce init time.</p>
<p>Make describe() use real xml parsing ?</p> <h2>LIMITATIONS</h2>
<p>Perl versions prior to 5.8.0 do not have the ':utf8' IO Layer, thus for the default method and for reading the xml files utf8 is not supported for these versions.</p>
<p>Since it is not possible to distinguish between encoding types (utf8, latin1, latin2 etc.) in a straightforward manner only utf8 is supported (because the spec recommends this).</p>
<p>This module does not yet check extended attributes for a mimetype. Patches for this are very welcome.</p>
<p>This module uses the FreeDesktop.org shared mime info database. On your desktop linux this is typically pre-installed so it's not a problem. On your server you can install the shared-mime-info package via apt or dnf or apk or whatnot.</p>
<p>To install on macOS, you can install it like this:</p>

<pre>    brew install shared-mime-info
</pre> <h2>AUTHOR</h2>
<p>Jaap Karssenberg &lt;pardus@cpan.org&gt; Maintained by Michiel Beijen &lt;mb@x14.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003, 2012 Jaap G Karssenberg. All rights reserved. Copyright (c) 2013-2026 Michiel W. Beijen. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>File::BaseDir, File::MimeInfo::Magic, File::MimeInfo::Applications, File::MimeInfo::Rox</p>
<dl> 
<dt>related CPAN modules</dt> 
<dd>File::MMagic</dd> 
<dt>freedesktop specifications used</dt> 
<dd>&lt;http://www.freedesktop.org/wiki/Specifications/shared-mime-info-spec&gt;, &lt;http://www.freedesktop.org/wiki/Specifications/basedir-spec&gt;, &lt;http://www.freedesktop.org/wiki/Specifications/desktop-entry-spec&gt;</dd> 
<dt>freedesktop mime database</dt> 
<dd>&lt;http://www.freedesktop.org/wiki/Software/shared-mime-info&gt;</dd>
</dl>
