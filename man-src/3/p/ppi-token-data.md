---
title: "PPI::Token::Data(3)"
name: "ppi-token-data"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-data/"
description: "PPI::Token::Data – The actual data in the __DATA__ section of a file"
---

<p>PPI::Token::Data – The actual data in the __DATA__ section of a file</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Data
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>The &quot;PPI::Token::Data&quot; class is used to represent the actual data inside a file's &quot;__DATA__&quot; section.</p>
<p>One &quot;PPI::Token::Data&quot; object is used to represent the entire of the data, primarily so that it can provide a convenient handle directly to the data.</p> <h2>METHODS</h2>
<p>&quot;PPI::Token::Data&quot; provides one method in addition to those provided by our parent PPI::Token and PPI::Element classes.</p> <h3>handle</h3>
<p>The &quot;handle&quot; method returns a IO::String handle that allows you to do all the normal handle-y things to the contents of the __DATA__ section of the file.</p>
<p>Unlike in perl itself, this means you can also do things like &quot;print&quot; new data onto the end of the __DATA__ section, or modify it with any other process that can accept an IO::Handle as input or output.</p>
<p>Returns an IO::String object.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
