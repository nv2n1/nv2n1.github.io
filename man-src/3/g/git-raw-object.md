---
title: "Git::Raw::Object(3)"
name: "git-raw-object"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-object/"
description: "Git::Raw::Object – Git object"
---

<p>Git::Raw::Object – Git object</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>Git::Raw::Object provides a namespace for object constants.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>id( )</h3>
<p>Retrieve the id of the object, as a string.</p> <h3>lookup( $id )</h3>
<p>Retrieve the object corresponding to $id. Returns a Git::Raw::Object.</p> <h3>type( )</h3>
<p>Get the object type.</p> <h2>CONSTANTS</h2> <h3>ANY</h3>
<p>Any</p> <h3>BAD</h3>
<p>Invalid</p> <h3>COMMIT</h3>
<p>Commit</p> <h3>TREE</h3>
<p>Tree (directory listing)</p> <h3>BLOB</h3>
<p>File revision (blob)</p> <h3>TAG</h3>
<p>Annotated tag</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
