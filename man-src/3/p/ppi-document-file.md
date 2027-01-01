---
title: "PPI::Document::File(3)"
name: "ppi-document-file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-document-file/"
description: "PPI::Document::File – A Perl Document located in a specific file"
---

<p>PPI::Document::File – A Perl Document located in a specific file</p> <h2>DESCRIPTION</h2>
<p><b>WARNING: This class is experimental, and may change without notice</b></p>
<p><b>PPI::Document::File</b> provides a PPI::Document subclass that represents a Perl document stored in a specific named file.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $file = PPI::Document::File-&gt;new( 'Module.pm' );
</pre>
<p>The &quot;new&quot; constructor works the same as for the regular one, except that the only params allowed is a file name. You cannot create an &quot;anonymous&quot; PPI::Document::File object, not can you create an empty one.</p>
<p>Returns a new PPI::Document::File object, or &quot;undef&quot; on error.</p> <h3>save</h3>
<pre>  # Save to the file we were loaded from
  $file-&gt;save;
  
  # Save a copy to somewhere else
  $file-&gt;save( 'Module2.pm' );
</pre>
<p>The &quot;save&quot; method works similarly to the one in the parent PPI::Document class, saving a copy of the document to a file.</p>
<p>The difference with this subclass is that if &quot;save&quot; is not passed any filename, it will save it back to the file it was loaded from.</p>
<p>Note: When saving to a different file, it is considered to be saving a <b>copy</b> and so the value returned by the &quot;filename&quot; accessor will stay the same, and not change to the new filename.</p> <h2>TO DO</h2>
<p>- May need to overload some methods to forcefully prevent Document objects becoming children of another Node.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
