---
title: "SVN::Dump::Text(3)"
name: "svn-dump-text"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-dump-text/"
description: "SVN::Dump::Text – A text block from a svn dump"
---

<p>SVN::Dump::Text – A text block from a svn dump</p> <h2>VERSION</h2>
<p>version 0.08</p> <h2>SYNOPSIS</h2>
<pre><code>    # SVN::Dump::Text objects are returned by the read_text_block()
    # method of SVN::Dump::Reader</code></pre><h2>DESCRIPTION</h2>
<p>A SVN::Dump::Text object represents the text of a SVN dump record.</p> <h2>METHODS</h2>
<p>The following methods are available:</p>
<dl> 
<dt>new( $text )</dt> 
<dd>Create a new SVN::Dump::Text object, initialised with the given text.</dd> 
<dt><b>get()</b></dt> 
<dd>Return the text of the SVN::Dump::Text object.</dd> 
<dt>set( $text )</dt> 
<dd>Set the text of the SVN::Dump::Text object.</dd> 
<dt><b>as_string()</b></dt> 
<dd>Return a string representation of the text block.</dd> 
<dt>digest( $algo )</dt> 
<dd>Return a digest of the text computed with the $algo algorithm in hexadecimal form. See the Digest module for valid values of $algo. <p>Return &quot;undef&quot; if the digest algorithm is not supported.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>SVN::Dump::Reader, SVN::Dump::Record.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2013 Philippe Bruhat (BooK), All Rights Reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
