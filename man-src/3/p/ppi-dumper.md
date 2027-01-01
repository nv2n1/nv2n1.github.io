---
title: "PPI::Dumper(3)"
name: "ppi-dumper"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-dumper/"
description: "PPI::Dumper – Dumping of PDOM trees"
---

<p>PPI::Dumper – Dumping of PDOM trees</p> <h2>SYNOPSIS</h2>
<pre><code>  # Load a document
  my $Module = PPI::Document-&gt;new( 'MyModule.pm' );
  
  # Create the dumper
  my $Dumper = PPI::Dumper-&gt;new( $Module );
  
  # Dump the document
  $Dumper-&gt;print;</code></pre><h2>DESCRIPTION</h2>
<p>The PDOM trees in PPI are quite complex, and getting a dump of their structure for development and debugging purposes is important.</p>
<p>This module provides that functionality.</p>
<p>The process is relatively simple. Create a dumper object with a particular set of options, and then call one of the dump methods to generate the dump content itself.</p> <h2>METHODS</h2> <h3>new $Element, param =&gt; value, ...</h3>
<p>The &quot;new&quot; constructor creates a dumper, and takes as argument a single PPI::Element object of any type to serve as the root of the tree to be dumped, and a number of key-&gt;value parameters to control the output format of the Dumper. Details of the parameters are listed below.</p>
<p>Returns a new &quot;PPI::Dumper&quot; object, or &quot;undef&quot; if the constructor is not passed a correct PPI::Element root object.</p>
<dl> 
<dt>memaddr</dt> 
<dd>Should the dumper print the memory addresses of each PDOM element. True/false value, off by default.</dd> 
<dt>indent</dt> 
<dd>Should the structures being dumped be indented. This value is numeric, with the number representing the number of spaces to use when indenting the dumper output. Set to '2' by default.</dd> 
<dt>class</dt> 
<dd>Should the dumper print the full class for each element. True/false value, on by default.</dd> 
<dt>content</dt> 
<dd>Should the dumper show the content of each element. True/false value, on by default.</dd> 
<dt>whitespace</dt> 
<dd>Should the dumper show whitespace tokens. By not showing the copious numbers of whitespace tokens the structure of the code can often be made much clearer. True/false value, on by default.</dd> 
<dt>comments</dt> 
<dd>Should the dumper show comment tokens. In situations where you have a lot of comments, the code can often be made clearer by ignoring comment tokens. True/false value, on by default.</dd> 
<dt>locations</dt> 
<dd>Should the dumper show the location of each token. The values shown are [ line, rowchar, column ]. See &quot;location&quot; in PPI::Element for a description of what these values really are. True/false value, off by default.</dd>
</dl> <h3>print</h3>
<p>The &quot;print&quot; method generates the dump and prints it to STDOUT.</p>
<p>Returns as for the internal print function.</p> <h3>string</h3>
<p>The &quot;string&quot; method generates the dump and provides it as a single string.</p>
<p>Returns a string or undef if there is an error while generating the dump.</p> <h3>list</h3>
<p>The &quot;list&quot; method generates the dump and provides it as a raw list, without trailing newlines.</p>
<p>Returns a list or the null list if there is an error while generating the dump.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
