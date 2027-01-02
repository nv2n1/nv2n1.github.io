---
title: "Git::Raw::Tree::Builder(3)"
name: "git-raw-tree-builder"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-tree-builder/"
description: "Git::Raw::Tree::Builder – Git tree builder class"
---

<p>Git::Raw::Tree::Builder – Git tree builder class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Tree::Builder allows you to build Git tree objects.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>new( $repo, [$tree] )</h3>
<p>Creates a new tree builder that will build trees in $repo. If $tree is passed, the contents of the tree builder are initialized from the contents of $tree.</p> <h3>clear( )</h3>
<p>Clears the tree builder of all entries.</p> <h3>entry_count( )</h3>
<p>Returns the number of entries contained in this tree builder.</p> <h3>get( $filename )</h3>
<p>Return a Git::Raw::TreeEntry corresponding to $filename. Returns &quot;undef&quot; if no such entry exists.</p> <h3>insert( $filename, $object, $mode )</h3>
<p>Adds (or updates) an entry in this tree builder. $object can be either a Git::Raw::Tree or Git::Raw::Blob object. Returns a Git::Raw::Tree::Entry object on success.</p> <h3>remove( $filename )</h3>
<p>Removes the entry associated with the filename $filename from this tree builder.</p> <h3>write( )</h3>
<p>Writes the tree object we've been building into the repository. Returns a Git::Raw::Tree object on success.</p> <h2>AUTHOR</h2>
<p>Rob Hoelz &lt;rob@hoelz.ro&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
