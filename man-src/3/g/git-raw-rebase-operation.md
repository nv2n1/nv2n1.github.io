---
title: "Git::Raw::Rebase::Operation(3)"
name: "git-raw-rebase-operation"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-rebase-operation/"
description: "Git::Raw::Rebase::Operation – Git rebase operation class"
---

<p>Git::Raw::Rebase::Operation – Git rebase operation class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Rebase::Operation represents a git rebase operation.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>type( )</h3>
<p>The type of rebase operation.</p> <h3>id( )</h3>
<p>The commit ID being cherry-picked. This will return &quot;undef&quot; for &quot;EXEC&quot; operations.</p> <h3>exec( )</h3>
<p>The executable the user has requested to run. This will return &quot;undef&quot; for all but &quot;EXEC&quot; operations.</p> <h2>CONSTANTS</h2> <h3>PICK</h3>
<p>The given commit is to be cherry-picked. The client should commit the changes and continue if there are no conflicts.</p> <h3>REWORD</h3>
<p>The given commit is to be cherry-picked, but the client should prompt the user to provide an updated commit message.</p> <h3>EDIT</h3>
<p>The given commit is to be cherry-picked, but the client should stop to allow the user to edit the changes before committing them.</p> <h3>SQUASH</h3>
<p>The given commit is to be squashed into the previous commit. The commit message will be merged with the previous message.</p> <h3>FIXUP</h3>
<p>The given commit is to be squashed into the previous commit. The commit message from this commit will be discarded.</p> <h3>EXEC</h3>
<p>No commit will be cherry-picked. The client should run the given command and (if successful) continue.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
