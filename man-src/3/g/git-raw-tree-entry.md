---
title: "Git::Raw::Tree::Entry(3)"
name: "git-raw-tree-entry"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-tree-entry/"
description: "Git::Raw::Tree::Entry – Git tree entry class"
---

<p>Git::Raw::Tree::Entry – Git tree entry class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Tree::Entry represents an entry in a Git::Raw::Tree.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>id( )</h3>
<p>Get the id of the object pointed by the entry, as a string.</p> <h3>name( )</h3>
<p>Retrieve the filename of the tree entry.</p> <h3>file_mode( )</h3>
<p>Retrieve the file mode of the tree entry, as an integer. For example, a normal file has mode 0100644 = 33188.</p> <h3>type( )</h3>
<p>Retrieve the type of the object pointed by the tree entry. Returns a constant from the Git::Raw::Object namespace.</p> <h3>object( )</h3>
<p>Retrieve the object pointed by the tree entry.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
