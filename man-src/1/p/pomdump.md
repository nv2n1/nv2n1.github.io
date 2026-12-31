---

title: "pomdump(1)"
name: "pomdump"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pomdump/"
description: "pomdump – dump the POM parse tree for a POD document"
---

<p>pomdump – dump the POM parse tree for a POD document</p> <h2>SYNOPSIS</h2>
<pre><code>    pomdump MyFile.pm</code></pre><h2>DESCRIPTION</h2>
<p>This script uses Pod::POM to parse a Pod document and then invokes the dump method on the top level node, resulting in a visualization of the structure of the POD document (the parse tree).</p> <h2>AUTHOR</h2>
<p>Andrew Ford &lt;A.Ford@ford-mason.co.uk&gt;</p> <h2>VERSION</h2>
<p>This is version 0.1 of pomdump.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009 Andrew Ford. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>For further information please see Pod::POM.</p>
