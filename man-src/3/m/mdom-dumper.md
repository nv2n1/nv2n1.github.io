---
title: "MDOM::Dumper(3)"
name: "mdom-dumper"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdom-dumper/"
description: "MDOM::Dumper – Dumping of MDOM trees"
---

<p>MDOM::Dumper – Dumping of MDOM trees</p> <h2>SYNOPSIS</h2>
<pre><code>  # Load a document
  my $Module = MDOM::Document-&gt;new( 'MyMakefile' );
  
  # Create the dumper
  my $Dumper = MDOM::Dumper-&gt;new( $Module );
  
  # Dump the document
  $Dumper-&gt;print;</code></pre><h2>DESCRIPTION</h2>
<p>The MDOM trees in MDOM are quite complex, and getting a dump of their structure for development and debugging purposes is important.</p>
<p>This module provides that functionality.</p>
<p>The process is relatively simple. Create a dumper object with a particular set of options, and then call one of the dump methods to generate the dump content itself.</p> <h2>METHODS</h2> <h3>new $Element, param =&gt; value, ...</h3>
<p>The &quot;new&quot; constructor creates a dumper, and takes as argument a single MDOM::Element object of any type to serve as the root of the tree to be dumped, and a number of key-&gt;value parameters to control the output format of the Dumper. Details of the parameters are listed below.</p>
<p>Returns a new &quot;MDOM::Dumper&quot; object, or &quot;undef&quot; if the constructor is not passed a correct MDOM::Element root object.</p>
<dl> 
<dt>memaddr</dt> 
<dd>Should the dumper print the memory addresses of each MDOM element. True/false value, off by default.</dd> 
<dt>indent</dt> 
<dd>Should the structures being dumped be indented. This value is numeric, with the number representing the number of spaces to use when indenting the dumper output. Set to '2' by default.</dd> 
<dt>class</dt> 
<dd>Should the dumper print the full class for each element. True/false value, on by default.</dd> 
<dt>content</dt> 
<dd>Should the dumper show the content of each element. True/false value, on by default.</dd> 
<dt>whitespace</dt> 
<dd>Should the dumper show whitespace tokens. By not showing the copious numbers of whitespace tokens the structure of the code can often be made much clearer. True/false value, on by default.</dd> 
<dt>comments</dt> 
<dd>Should the dumper show comment tokens. In situations where you have a lot of comments, the code can often be made clearer by ignoring comment tokens. True/value value, on by default.</dd> 
<dt>locations</dt> 
<dd>Should the dumper show the location of each token. The values shown are [ line, rowchar, column ]. See &quot;location&quot; in MDOM::Element for a description of what these values really are. True/false value, off by default.</dd>
</dl> <h3>print</h3>
<p>The &quot;print&quot; method generates the dump and prints it to STDOUT.</p>
<p>Returns as for the internal print function.</p> <h3>string</h3>
<p>The &quot;string&quot; method generates the dump and provides it as a single string.</p>
<p>Returns a string or undef if there is an error while generating the dump.</p> <h3>list</h3>
<p>The &quot;list&quot; method generates the dump and provides it as a raw list, without trailing newlines.</p>
<p>Returns a list or the null list if there is an error while generation the dump.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Yichun &quot;agentzh&quot; Zhang &quot;&lt;agentzh@gmail.com&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2006 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
