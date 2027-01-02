---
title: "Forest::Tree::Writer::ASCIIWithBranches(3)"
name: "forest-tree-writer-asciiwithbranches"
section: "3"
letter: "f"
url: "/docs/linux/man/3-forest-tree-writer-asciiwithbranches/"
description: "Forest::Tree::Writer::ASCIIWithBranches – A slightly more complex ASCII writer"
---

<p>Forest::Tree::Writer::ASCIIWithBranches – A slightly more complex ASCII writer</p> <h2>SYNOPSIS</h2>
<pre><code>  use Forest::Tree::Writer::ASCIIWithBranches;
  my $w = Forest::Tree::Writer::ASCIIWithBranches-&gt;new(tree =&gt; $tree);
  print $w-&gt;as_string; # outputs ....
  # root
  #    |---1.0
  #    |   |---1.1
  #    |   |---1.2
  #    |       |---1.2.1
  #    |---2.0
  #    |   |---2.1
  #    |---3.0
  #    |---4.0
  #        |---4.1
  #            |---4.1.1</code></pre> <h2>METHODS</h2>
<dl> 
<dt><b></b></dt> 

</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2014 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
