---
title: "Git::Raw::Branch(3)"
name: "git-raw-branch"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-branch/"
description: "Git::Raw::Branch – Git branch class"
---

<p>Git::Raw::Branch – Git branch class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>SYNOPSIS</h2>
<pre><code>    use Git::Raw;
    # open the Git repository at $path
    my $repo = Git::Raw::Repository -&gt; open($path);
    # create a new branch named 'some_branch'
    $repo -&gt; branch('some_branch', $repo -&gt; head -&gt; target);</code></pre><h2>DESCRIPTION</h2>
<p>Helper class for branch manipulation. Note that a Git branch is nothing more than a Git::Raw::Reference, so this class inherits all methods from it.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>create( $repo, $name, $target )</h3>
<p>Create a new branch given a name and a target object (either a Git::Raw::Commit or a Git::Raw::Tag).</p> <h3>lookup( $repo, $name, $is_local )</h3>
<p>Retrieve the branch corresponding to the given branch name.</p> <h3>move( $name, $force )</h3>
<p>Rename the branch to $name. Note that in order to get the updated branch object, an additional &quot;Git::Raw::Branch-&gt;lookup()&quot; is needed.</p> <h3>upstream( [$upstream] )</h3>
<p>Retrieve or set the reference supporting the remote tracking branch, given the local branch. If there is no corresponding supporting reference, this function will return &quot;undef&quot;. $upstream may either be a Git::Raw::Reference, a string containing the upstream reference name or &quot;undef&quot;. If $upstream is set to &quot;undef&quot;, the remote tracking branch association is removed.</p> <h3>upstream_name( )</h3>
<p>Return the name of the reference supporting the remote tracking branch, given the the local branch. If there is no associated remote tracking branch, this function will return &quot;undef&quot;.</p> <h3>remote_name( )</h3>
<p>Return the name of remote that the remote tracking branch belongs to, given the local branch. If there is no associated remote tracking branch, this function will return &quot;undef&quot;.</p> <h3>is_head( )</h3>
<p>Check if the current local branch is pointed at by HEAD.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
