---
title: "PPI::Document::Normalized(3)"
name: "ppi-document-normalized"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-document-normalized/"
description: "PPI::Document::Normalized – A normalized Perl Document"
---

<p>PPI::Document::Normalized – A normalized Perl Document</p> <h2>DESCRIPTION</h2>
<p>A &quot;Normalized Document&quot; object is the result of the normalization process contained in the PPI::Normal class. See the documentation for PPI::Normal for more information.</p>
<p>The object contains a version stamp and function list for the version of PPI::Normal used to create it, and a processed and delinked PPI::Document object.</p>
<p>Typically, the Document object will have been mangled by the normalization process in a way that would make it fatal to try to actually DO anything with it.</p>
<p>Put simply, <b>never</b> use the Document object after normalization. <b>YOU HAVE BEEN WARNED!</b></p>
<p>The object is designed the way it is to provide a bias towards false negatives. A comparison between two ::Normalized object will only return true if they were produced by the same version of PPI::Normal, with the same set of normalization functions (in the same order).</p>
<p>You may get false negatives if you are caching objects across an upgrade.</p>
<p>Please note that this is done for security purposes, as there are many cases in which low layer normalization is likely to be done as part of a code security process, and false positives could be highly dangerous.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The &quot;new&quot; method is intended for use only by the PPI::Normal class, and to get ::Normalized objects, you are highly recommended to use either that module, or the &quot;normalized&quot; method of the PPI::Document object itself.</p> <h3>version</h3>
<p>The &quot;version&quot; accessor returns the PPI::Normal version used to create the object.</p> <h3>functions</h3>
<p>The &quot;functions&quot; accessor returns a reference to an array of the normalization functions (in order) that were called when creating the object.</p> <h3>equal $Normalized</h3>
<p>The &quot;equal&quot; method is the primary comparison method, taking another PPI::Document::Normalized object, and checking for equivalence to it.</p>
<p>The &quot;==&quot; operator is also overload to this method, so that you can do something like the following:</p>

<pre>  my $first  = PPI::Document-&gt;load('first.pl');
  my $second = PPI::Document-&gt;load('second.pl');
  
  if ( $first-&gt;normalized == $second-&gt;normalized ) {
        print &quot;The two documents are equivalent&quot;;
  }
</pre>
<p>Returns true if the normalized documents are equivalent, false if not, or &quot;undef&quot; if there is an error.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
