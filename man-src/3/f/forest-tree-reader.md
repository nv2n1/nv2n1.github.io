---
title: "Forest::Tree::Reader(3)"
name: "forest-tree-reader"
section: "3"
letter: "f"
url: "/docs/linux/man/3-forest-tree-reader/"
description: "Forest::Tree::Reader – An abstract role for top down tree reader"
---

<p>Forest::Tree::Reader – An abstract role for top down tree reader</p> <h2>DESCRIPTION</h2>
<p><b>This role should generally not be used, it has been largely superseded by Forest::Tree::Builder</b>.</p>
<p>This is an abstract role for tree readers.</p>
<p>Tree readers are also Tree loaders, that is why this module also does the Forest::Tree::Loader role.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><i>tree</i></dt> 

</dl> <h2>REQUIRED METHODS</h2>
<dl> 
<dt><b>read</b></dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt><b>load</b></dt> 
<dd>This satisfies the Forest::Tree::Loader interface.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2014 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
