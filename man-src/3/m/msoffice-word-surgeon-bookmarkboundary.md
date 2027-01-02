---
title: "MsOffice::Word::Surgeon::BookmarkBoundary(3)"
name: "msoffice-word-surgeon-bookmarkboundary"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msoffice-word-surgeon-bookmarkboundary/"
description: "MsOffice::Word::Surgeon::BookmarkBoundary – internal representation for a MsWord bookmark"
---

<p>MsOffice::Word::Surgeon::BookmarkBoundary – internal representation for a MsWord bookmark</p> <h2>DESCRIPTION</h2>
<p>This is used internally by MsOffice::Word::Surgeon for storing bookmark fragments.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $field = MsOffice::Word::Surgeon::Bookmark(%args);
</pre>
<p>Constructor for a new bookmark object. Arguments are :</p>
<dl> 
<dt>kind</dt> 
<dd>Either &quot;Start&quot; or &quot;End&quot;</dd> 
<dt>id</dt> 
<dd>Numerical identifier for the bookmark</dd> 
<dt>name</dt> 
<dd>The bookmark name. Only present in &quot;Start&quot; boundaries.</dd> 
<dt>xml_before</dt> 
<dd>A string containing arbitrary XML preceding that bookmark in the complete document.</dd> 
<dt>node_xml</dt> 
<dd>The complete XML for this node.</dd>
</dl> <h2>METHODS</h2> <h3>prepend_xml</h3>
<p>Adds an XML fragment in front of the current node_xml.</p> <h3>append_xml</h3>
<p>Adds an XML fragment after the current node_xml.</p> <h2>AUTHOR</h2>
<p>Laurent Dami, &lt;dami AT cpan DOT org&lt;gt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2024 by Laurent Dami.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
