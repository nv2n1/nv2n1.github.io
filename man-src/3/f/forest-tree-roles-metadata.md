---
title: "Forest::Tree::Roles::MetaData(3)"
name: "forest-tree-roles-metadata"
section: "3"
letter: "f"
url: "/docs/linux/man/3-forest-tree-roles-metadata/"
description: "Forest::Tree::Roles::MetaData – A role mixin to support tree node metadata"
---

<p>Forest::Tree::Roles::MetaData – A role mixin to support tree node metadata</p> <h2>DESCRIPTION</h2>
<p>This role mixin adds support for each tree node to have arbitrary metadata stored in a HASHref. The metadata is inherited in the tree as well, so a child will inherit the parents metadata.</p>
<p>This is really useful, at least for me it is :)</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><i>metadata</i></dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt><b>fetch_metadata_for ($key)</b></dt> 
<dd>This will first check locally, if it doesn't fund anything then will climb back to the root looking.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2014 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
