---
title: "Git::Raw::AnnotatedCommit(3)"
name: "git-raw-annotatedcommit"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-annotatedcommit/"
description: "Git::Raw::AnnotatedCommit – Git note class"
---

<p>Git::Raw::AnnotatedCommit – Git note class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::AnnotatedCommit represents a git annotated commit.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>id( )</h3>
<p>Retrieve the id of the commit as a string.</p> <h3>lookup( $repo, $id )</h3>
<p>Create a Git::Raw::Annotated::Commit from the given commit $id.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
