---
title: "PPI::Transform(3)"
name: "ppi-transform"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-transform/"
description: "PPI::Transform – Abstract base class for document transformation classes"
---

<p>PPI::Transform – Abstract base class for document transformation classes</p> <h2>DESCRIPTION</h2>
<p>&quot;PPI::Transform&quot; provides an API for the creation of classes and objects that modify or transform PPI documents.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $transform = PPI::Transform-&gt;new(
      param1 =&gt; 'value1',
      param2 =&gt; 'value2',
  );
</pre>
<p>The &quot;new&quot; constructor creates a new object for your &quot;PPI::Transform&quot; subclass. A default constructor is provided for you which takes no params and creates a basic, empty, object.</p>
<p>If you wish to have your transform constructor take params, these <b>must</b> be in the form of a list of key/value pairs.</p>
<p>Returns a new &quot;PPI::Transform&quot;-compatible object, or returns &quot;undef&quot; on error.</p> <h3>document</h3>
<p>The &quot;document&quot; method should be implemented by each subclass, and takes a single argument of a PPI::Document object, modifying it <b>in place</b> as appropriate for the particular transform class.</p>
<p>That's right, this method <b>will not clone</b> and <b>should not clone</b> the document object. If you do not want the original to be modified, you need to clone it yourself before passing it in.</p>
<p>Returns the numbers of changes made to the document. If the transform is unable to track the quantity (including the situation where it cannot tell <b>IF</b> it made a change) it should return 1. Returns zero if no changes were made to the document, or &quot;undef&quot; if an error occurs.</p>
<p>By default this error is likely to only mean that you passed in something that wasn't a PPI::Document, but may include additional errors depending on the subclass.</p> <h3>apply</h3>
<p>The &quot;apply&quot; method is used to apply the transform to something. The argument must be a PPI::Document, or something which can be turned into one and then be written back to again.</p>
<p>Currently, this list is limited to a &quot;SCALAR&quot; reference, although a handler registration process is available for you to add support for additional types of object should you wish (see the source for this module).</p>
<p>Returns true if the transform was applied, false if there is an error in the transform process, or may die if there is a critical error in the apply handler.</p> <h3>file</h3>
<pre>  # Read from one file and write to another
  $transform-&gt;file( 'Input.pm' =&gt; 'Output.pm' );
  
  # Change a file in place
  $transform-&gt;file( 'Change.pm' );
</pre>
<p>The &quot;file&quot; method modifies a Perl document by filename. If passed a single parameter, it modifies the file in-place. If provided a second parameter, it will attempt to save the modified file to the alternative filename.</p>
<p>Returns true on success, or &quot;undef&quot; on error.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
