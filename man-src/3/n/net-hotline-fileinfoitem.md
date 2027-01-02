---
title: "Net::Hotline::FileInfoItem(3)"
name: "net-hotline-fileinfoitem"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-hotline-fileinfoitem/"
description: "Net::Hotline::FileInfoItem – File object used internally by Net::Hotline::Client"
---

<p>Net::Hotline::FileInfoItem – File object used internally by Net::Hotline::Client</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Hotline::FileInfoItem;
    $file = new Net::Hotline::FileInfoItem;
    $file-&gt;name("smile");
    $file-&gt;comments("A happy file.");
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Net::Hotline::FileInfoItem is a simple class for storing and retrieving file information, You should never have to create your own Net::Hotline::FileInfoItem objects when using Net::Hotline::Client. Getting and (to a lesser extent) setting attributes is all that should be necessary.</p> <h2>CONSTRUCTION</h2>
<dl> 
<dt>new</dt> 
<dd>Creates a new Net::Hotline::FileInfoItem object with all attributes set to undef.</dd>
</dl> <h2>METHODS</h2>
<p>All the Net::Hotline::FileInfoItem methods are simple attribute get/set routines. If given an argument, they set an attribute. In all cases, they return the current value of the attribute.</p>
<dl> 
<dt>comment TEXT</dt> 
<dd>The file comments (as seen in the Mac OS Finder).</dd> 
<dt>ctime NUM</dt> 
<dd>The creation time of the file, given as a Mac OS native time value. Add the constant Net::Hotline::Constants::HTLC_MACOS_TO_UNIX_TIME to it to change it to seconds since the Unix epoch.</dd> 
<dt>creator TEXT</dt> 
<dd>The file creator, given as a four-letter Mac OS creator code (&quot;TTXT&quot;, &quot;SIT!&quot;, etc.)</dd> 
<dt>name TEXT</dt> 
<dd>The file name.</dd> 
<dt>icon</dt> 
<dd>The file icon given as a four-letter code.</dd> 
<dt>mtime NUM</dt> 
<dd>The modification time of the file, given as a Mac OS native time value. Add the constant Net::Hotline::Constants::HTLC_MACOS_TO_UNIX_TIME to it to change it to seconds since the Unix epoch.</dd> 
<dt>ctime NUM</dt> 
<dd>The creation time of the file, given as a Mac OS native time value. Add the constant Net::Hotline::Constants::HTLC_MACOS_TO_UNIX_TIME to it to change it to seconds since the Unix epoch.</dd> 
<dt>size NUM</dt> 
<dd>The size of the file in bytes.</dd> 
<dt>type TEXT</dt> 
<dd>The file type, given as a four-letter Mac OS type code (&quot;TEXT&quot;, &quot;PICT&quot;, etc.), Net::Hotline::Constants::HTLC_INFO_FOLDER_TYPE for folders, and Net::Hotline::Constants::HTLC_INFO_FALIAS_TYPE for folder aliases.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@mindspring.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright(c) 1999 by John Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
