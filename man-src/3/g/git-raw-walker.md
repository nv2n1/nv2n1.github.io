---
title: "Git::Raw::Walker(3)"
name: "git-raw-walker"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-walker/"
description: "Git::Raw::Walker – Git revwalker class"
---

<p>Git::Raw::Walker – Git revwalker class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>SYNOPSIS</h2>
<pre><code>    use Git::Raw;
    # open the Git repository at $path
    my $repo = Git::Raw::Repository -&gt; open($path);
    # create a new walker
    my $log  = $repo -&gt; walker;
    # push the head of the repository
    $log -&gt; push_head;
    # print all commit messages
    while (my $commit = $log -&gt; next) {
      say $commit -&gt; message;
    }</code></pre><h2>DESCRIPTION</h2>
<p>A Git::Raw::Walker represents a graph walker used to walk through the repository's revisions (sort of like &quot;git log&quot;).</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>create( $repo )</h3>
<p>Create a new revision walker.</p> <h3>sorting( \@order )</h3>
<p>Change the sorting mode when iterating through the repository's contents. Values for @order may be one or more of the following:</p>
<ul> <li>&quot;none&quot; <p>Sort the repository contents in no particular ordering, that is, sorting is arbitrary, implementation-specific and subject to change at any time. (Default)</p> </li> <li>&quot;topological&quot; <p>Sort the repository contents in topological order (parents before children). This sorting mode may be combined with time sorting.</p> </li> <li>&quot;time&quot; <p>Sort the repository contents by commit time. This sorting mode may be combined with topological sorting.</p> </li> <li>&quot;reverse&quot; <p>Iterate through the repository contents in reverse order. This sorting mode may be combined with any of the above.</p> </li>
</ul> <h3>push( $commit )</h3>
<p>Push a Git::Raw::Commit to the list of commits to be used as roots when starting a revision walk.</p> <h3>push_glob( $glob )</h3>
<p>Push references by $glob to the list of commits to be used as roots when starting a revision walk.</p> <h3>push_ref( $name )</h3>
<p>Push a reference by $name to the list of commits to be used as roots when starting a revision walk.</p> <h3>push_head( )</h3>
<p>Push HEAD of the repository to the list of commits to be used as roots when starting a revision walk.</p> <h3>push_range( $start, $end )</h3>
<p>Push and hide the respective endpoints of the given range. $start and $end should be &quot;commitish&quot;, that is, it should be a Git::Raw::Commit or Git::Raw::Reference object, or alternatively a commit id or commit id prefix.</p> <h3>push_range( $range )</h3>
<p>Push and hide the respective endpoints of the given range. $range should be of the form &quot;start_commit_id..end_commit_id&quot;.</p> <h3>hide( $commit )</h3>
<p>Hide a Git::Raw::Commit and its ancestors from the walker.</p> <h3>hide_glob( $glob )</h3>
<p>Hide references by $glob and all ancestors from the walker.</p> <h3>hide_ref( $name )</h3>
<p>Hide a reference by $name and its ancestors from the walker.</p> <h3>hide_head( )</h3>
<p>Hide HEAD of the repository and its ancestors from the walker.</p> <h3>next( )</h3>
<p>Retrieve the next commit from the revision walk. Returns a Git::Raw::Commit object or &quot;undef&quot; if there are no commits.</p> <h3>all( )</h3>
<p>Retrieve all commits. Returns a list of Git::Raw::Commit objects.</p> <h3>reset( )</h3>
<p>Reset the revision walker (this is done automatically at the end of a walk).</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
