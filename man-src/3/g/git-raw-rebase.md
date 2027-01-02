---
title: "Git::Raw::Rebase(3)"
name: "git-raw-rebase"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-rebase/"
description: "Git::Raw::Rebase – Git rebase class"
---

<p>Git::Raw::Rebase – Git rebase class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Rebase represents a git rebase.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>abort( )</h3>
<p>Abort the current rebase, resetting the repository and working directory to their state before rebase began.</p> <h3>commit( $author, $committer )</h3>
<p>Commit the current patch. All conflicts that may have been introduced by the last call to &quot;next&quot; must have been resolved. Returns a Git::Raw::Commit object. Both $author and $committer should be Git::Raw::Signature objects.</p> <h3>current_operation( )</h3>
<p>Get the current operation. Returns a Git::Raw::Rebase::Operation object or &quot;undef&quot; is there is no operation.</p> <h3>finish( $signature )</h3>
<p>Finish the current rebase.</p> <h3>inmemory_index( )</h3>
<p>Get the index produced by the last operation which will be committed by the next call to &quot;commit&quot;. This is useful for resolving conflicts before committing them. Returns a Git::Raw::Index object.</p> <h3>new( $repo, $branch, $upstream, $onto, [\%rebase_opts])</h3>
<p>Initialise a new rebase operation, to rebase the changs in $branch relative to $upstream onto $onto. $branch, $upstream and $onto must be Git::Raw::AnnotatedCommit objects. Valid fields for the %rebase_opts hash include:</p>
<ul> <li>&quot;quiet&quot; <p>Instruct other clients working on this rebase that a quiet rebase experienced is required. This is provided for interoperability with other Git tools.</p> </li> <li>&quot;inmemory&quot; <p>Perform an in-memory rebase. This allows for stepping through each operation and committing the rebased changes without rewinding HEAD or putting the repository in a rebase state. This will not interfere with the working directory.</p> </li> <li>&quot;rewrite_notes_ref&quot; <p>Name of the notes reference used to rewrite notes for rebased commits when finishing the rebase. If not provided, the contents of the configuration option &quot;notes.rewriteRef&quot; is examined unless the configuration option &quot;notes.rewrite.rebase&quot; is set to a false value. If &quot;notes.rewriteRef&quot; is also not set, no notes will be rewritten.</p> </li> <li>&quot;merge_opts&quot; <p>See &quot;Git::Raw::Repository-&gt;merge()&quot; for valid %merge_opts values.</p> </li> <li>&quot;checkout_opts&quot; <p>See &quot;Git::Raw::Repository-&gt;checkout()&quot; for valid %checkout_opts values.</p> </li>
</ul> <h3>next( )</h3>
<p>Perform the next rebase operation. If the operation is one that applies a patch then the patch will be applied and the index and working directory will be updated with the changes. If there are conflicts, these need to be resolved before calling &quot;commit&quot;. Returns a Git::Raw::Rebase::Operation object, or &quot;undef&quot; if there aren't any rebase operations left.</p> <h3>open( )</h3>
<p>Open an existing rebase.</p> <h3>operation_count( )</h3>
<p>Get the number of operations that are to be applied.</p> <h3>operations( )</h3>
<p>Get all operations that are to be applied. Returns a list of Git::Raw::Rebase::Operation objects.</p> <h3>orig_head_name( )</h3>
<p>Get the original HEAD ref name.</p> <h3>orig_head_id( )</h3>
<p>Get the original HEAD id.</p> <h3>onto_name( )</h3>
<p>Get the onto ref name.</p> <h3>onto_id( )</h3>
<p>Get the onto id.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2018 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
