---
title: "Git::Raw::Worktree(3)"
name: "git-raw-worktree"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-worktree/"
description: "Git::Raw::Worktree – Git worktree class"
---

<p>Git::Raw::Worktree – Git worktree class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Worktree represents a git worktree.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>add( $repo, $name, $path )</h3>
<p>Add a new worktree.</p> <h3>lookup( $repo, $name )</h3>
<p>Lookup a worktree.</p> <h3>name( )</h3>
<p>Retrieve the name of the worktree.</p> <h3>path( )</h3>
<p>Retrieve the filesystem path for the worktree.</p> <h3>repository( )</h3>
<p>Open the worktree as a repository. Returns a Git::Raw::Repository object.</p> <h3>list( $repo )</h3>
<p>List all worktress for $repo.</p> <h3>is_locked( )</h3>
<p>Check if the worktree is locked. Returns the reason for locking or a falsy value.</p> <h3>is_prunable( \%prune_opts )</h3>
<p>Check if the worktree can be pruned. Valid fields for th %prune_opts hash are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;flags&quot; <p>Prune flags. Valid values include:</p> </dd>
</dl> <ul> <li>&quot;valid&quot; <p>Prune the working tree even if working tree is valid.</p> </li> <li>&quot;locked&quot; <p>Prune the working tree even if it is locked.</p> </li> <li>&quot;working_tree&quot; <p>Prune checked out working tree.</p> </li>
</ul>  <h3>lock( $reason )</h3>
<p>Lock the worktree with $reason.</p> <h3>unlock( )</h3>
<p>Unlock the worktree.</p> <h3>validate( )</h3>
<p>Check if the worktree is valid. A valid worktree requirest both the git data structures inside the linked parent repository and the linked working copy to be present.</p> <h3>prune( \%prune_opts )</h3>
<p>Prune the working tree. Pruning the working tree removes the git data structures on disk. See &quot;is_prunable&quot; for valid values of %prune_opts.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2018 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
