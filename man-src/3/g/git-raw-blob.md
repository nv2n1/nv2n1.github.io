---
title: "Git::Raw::Blob(3)"
name: "git-raw-blob"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-blob/"
description: "Git::Raw::Blob – Git blob class"
---

<p>Git::Raw::Blob – Git blob class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Blob represents a Git blob.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>create( $repo, $buffer )</h3>
<p>Create a new blob from the given buffer.</p> <h3>lookup( $repo, $id )</h3>
<p>Retrieve the blob corresponding to $id. This function is pretty much the same as &quot;$repo-&gt;lookup($id)&quot; except that it only returns blobs. If the blob doesn't exist, this function wil return &quot;undef&quot;.</p> <h3>owner( )</h3>
<p>Retrieve the Git::Raw::Repository owning the blob.</p> <h3>content( )</h3>
<p>Retrieve the raw content of a blob.</p> <h3>size( )</h3>
<p>Retrieve the size of the raw content of a blob.</p> <h3>id( )</h3>
<p>Return the raw ID (the SHA-1 hash) of the blob as a string.</p> <h3>is_binary( )</h3>
<p>Determine if the blob content is most certainly binary or not.</p> <h3>is_blob( )</h3>
<p>Returns true.</p> <h3>is_tree( )</h3>
<p>Returns false.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
