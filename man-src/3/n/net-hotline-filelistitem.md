---
title: "Net::Hotline::FileListItem(3)"
name: "net-hotline-filelistitem"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-hotline-filelistitem/"
description: "Net::Hotline::FileListItem – File object used internally by Net::Hotline::Client"
---

<p>Net::Hotline::FileListItem – File object used internally by Net::Hotline::Client</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Hotline::FileListItem;
    $file = new Net::Hotline::FileListItem;
    $file-&gt;name("foo.txt");
    $file-&gt;type("TEXT");
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Net::Hotline::FileListItem is a simple class for storing and retrieving file information, You should never have to create your own Net::Hotline::FileListItem objects when using Net::Hotline::Client. Getting and (to a lesser extent) setting attributes is all that should be necessary.</p> <h2>CONSTRUCTION</h2>
<dl> 
<dt>new</dt> 
<dd>Creates a new Net::Hotline::FileListItem object with all attributes set to undef (or zero for numeric attributes).</dd>
</dl> <h2>METHODS</h2>
<p>All the Net::Hotline::FileListItem methods are simple attribute get/set routines. If given an argument, they set an attribute. In all cases, they return the current value of the attribute.</p>
<dl> 
<dt>creator TEXT</dt> 
<dd>The file creator, given as a four-letter Mac OS creator code (&quot;TTXT&quot;, &quot;SIT!&quot;, etc.)</dd> 
<dt>name TEXT</dt> 
<dd>The file name.</dd> 
<dt>size NUM</dt> 
<dd>The size of the file in bytes.</dd> 
<dt>type TEXT</dt> 
<dd>The file type, given as a four-letter Mac OS type code (&quot;TEXT&quot;, &quot;PICT&quot;, etc.) or Net::Hotline::Constants::HTLC_FOLDER_TYPE for folders.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@mindspring.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright(c) 1999 by John Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
