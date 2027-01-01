---
title: "PPI::Statement::Data(3)"
name: "ppi-statement-data"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-data/"
description: "PPI::Statement::Data – The __DATA__ section of a file"
---

<p>PPI::Statement::Data – The __DATA__ section of a file</p> <h2>SYNOPSIS</h2>
<pre><code>  # Normal content
  
  __DATA__
  This: data
  is: part
  of: the
  PPI::Statement::Data: object</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Statement::Compound
  isa PPI::Statement
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>&quot;PPI::Statement::Data&quot; is a utility class designed to hold content in the __DATA__ section of a file. It provides a single statement to hold <b>all</b> of the data.</p> <h2>METHODS</h2>
<p>&quot;PPI::Statement::Data&quot; has no additional methods beyond the default ones provided by PPI::Statement, PPI::Node and PPI::Element.</p>
<p>However, it is expected to gain methods for accessing the data directly, (as a filehandle for example) just as you would access the data in the Perl code itself.</p> <h2>TO DO</h2>
<p>- Add the methods to read in the data</p>
<p>- Add some proper unit testing</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
