---
title: "Git::Raw::Stash(3)"
name: "git-raw-stash"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-stash/"
description: "Git::Raw::Stash – Git stash class"
---

<p>Git::Raw::Stash – Git stash class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>Helper class to manage stashes.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>apply( $repo, $index, [\%stash_apply_opts] )</h3>
<p>Apply a single stashed state from the stash list. If local changes in the working directory conflict with changes in the stash this function will throw a &quot;Git::Raw::Error&quot; exception with a &quot;Git::Raw::Error::EMERGECONFLICT&quot; error code. If you are restoring untracked files or ignored files and there is a conflict when applying the modified files, then those files will remain in the working directory. Valid fields for %stash_apply_opts include:</p>
<ul> <li>&quot;checkout_opts&quot; <p>See &quot;Git::Raw::Repository-&gt;checkout()&quot;.</p> </li> <li>&quot;flags&quot;</li>
</ul> <dl> 
<dt>•</dt> 
<dd>&quot;reinstate_index&quot; <p>Try to reinstate not only the working tree's changes, but also the index's changes.</p> </dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;callbacks&quot;</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;apply_progress&quot; <p>Progress notification function. The callback receives a single $progress value which may be any constant provided by &quot;Git::Raw::Stash::Progress&quot;.</p> </dd>
</dl>  <h3>pop( $repo, $index, [\%stash_apply_opts] )</h3>
<p>Apply a single stashed state from the stash list and remove it from the list if successful.</p> <h3>save( $repo, $stasher, $msg [, \@opts] )</h3>
<p>Save the local modifications to a new stash. Non-default options may be specified by providing the optional @opts argument. If files were stashed, this function will return a Git::Raw::Commit object, otherwise &quot;undef&quot;.</p>
<p>Valid fields for the @opts array are:</p>
<ul> <li>&quot;keep_index&quot; <p>All changes already added to the index are left intact in the working directory. The default is to also stash changes in the index.</p> </li> <li>&quot;include_untracked&quot; <p>All untracked files are also stashed and then cleaned up from the working directory. The default is to leave untracked files in the working directory.</p> </li> <li>&quot;include_ignored&quot; <p>All ignored files are also stashed and then cleaned up up from the working directory. The default is to leave ignored files in the working directory.</p> </li>
</ul> <h3>foreach( $repo, $callback )</h3>
<p>Run $callback for every stash in the repo. The callback receives three arguments: the stash $index, the stash $message and the stash $commit, a Git::Raw::Commit object. A non-zero return value will stop the loop.</p> <h3>drop( $repo, $index )</h3>
<p>Remove a single stash from the stash list.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
