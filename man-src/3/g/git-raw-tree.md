---
title: "Git::Raw::Tree(3)"
name: "git-raw-tree"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-tree/"
description: "Git::Raw::Tree – Git tree class"
---

<p>Git::Raw::Tree – Git tree class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Tree represents a Git tree.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>lookup( $repo, $id )</h3>
<p>Retrieve the tree corresponding to $id. This function is pretty much the same as &quot;$repo-&gt;lookup($id)&quot; except that it only returns trees. If the tree doesn't exist, this function will return &quot;undef&quot;.</p> <h3>owner( )</h3>
<p>Retrieve the Git::Raw::Repository owning the tree.</p> <h3>id( )</h3>
<p>Retrieve the id of the tree, as a string.</p> <h3>entries( )</h3>
<p>Retrieve a list of Git::Raw::Tree::Entry objects.</p> <h3>entry_byname( $name )</h3>
<p>Retrieve a Git::Raw::Tree::Entry object by name. If the entry cannot be found, this function will return &quot;undef&quot;.</p> <h3>entry_bypath( $path )</h3>
<p>Retrieve a Git::Raw::Tree::Entry object by path. If the entry cannot be found, this function will return &quot;undef&quot;.</p> <h3>merge( $ancestor, $theirs, [\%merge_opts] )</h3>
<p>Merge $theirs into this tree. $ancestor and $theirs should be Git::Raw::Tree objects. See &quot;Git::Raw::Repository-&gt;merge()&quot; for valid %merge_opts values. Returns a Git::Raw::Index object containing the merge result.</p> <h3>diff( [\%diff_opts] )</h3>
<p>Compute the Git::Raw::Diff between two trees. See &quot;Git::Raw::Repository-&gt;diff()&quot; for valid %diff_opts values.</p> <h3>is_tree( )</h3>
<p>Returns true.</p> <h3>is_blob( )</h3>
<p>Returns false.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
