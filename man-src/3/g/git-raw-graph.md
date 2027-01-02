---
title: "Git::Raw::Graph(3)"
name: "git-raw-graph"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-graph/"
description: "Git::Raw::Graph – Git graph class"
---

<p>Git::Raw::Graph – Git graph class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>SYNOPSIS</h2>
<pre><code>    use Git::Raw;
    # open the Git repository at $path
    my $repo = Git::Raw::Repository -&gt; open($path);
    my $commit1 = Git::Raw::Commit -&gt; lookup($repo,
      '4a202b346bb0fb0db7eff3cffeb3c70babbd2045');
    my $commit2 = Git::Raw::Commit -&gt; lookup($repo,
      '5b5b025afb0b4c913b4c338a42934a3863bf3644');
    if (Git::Raw::Graph -&gt; is_descendant_of($repo, $commit1, $commit2)) {
      print $commit1 -&gt; id, ' is a descendant of ', $commit2 -&gt; id, "\n";
    } else {
      print $commit1 -&gt; id, ' is a not descendant of ', $commit2 -&gt; id, "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h3>ahead( $repo, $local, $upstream )</h3>
<p>Get the commits $local is ahead of $upstream. $local and $upstream should be peelable to a Git::Raw::Commit object, that is, it should be a Git::Raw::Commit or Git::Raw::Reference object, or alternatively a commit id or commit id prefix. This method returns a list of Git::Raw::Commit objects, sorted in topological order.</p> <h3>behind( $repo, $local, $upstream )</h3>
<p>Get the commits $local is behind $upstream. $local and $upstream should be peelable to a Git::Raw::Commit object, that is, it should be a Git::Raw::Commit or Git::Raw::Reference object, or alternatively a commit id or commit id prefix. This method returns a list of Git::Raw::Commit objects, sorted in topological order.</p> <h3>ahead_behind( $repo, $local, $upstream )</h3>
<p>Get the unique commits between $local and $upstream. $local and $upstream should be peelable to a Git::Raw::Commit object, that is, it should be a Git::Raw::Commit or Git::Raw::Reference object, or alternatively a commit id or commit id prefix. This method returns a hash reference with optional members &quot;ahead&quot; and &quot;behind&quot;, each an array of Git::Raw::Commit objects, sorted in topological order.</p> <h3>is_descendant_of( $repo, $commitish, $ancestor )</h3>
<p>Determine if $commitish is the descendant of $ancestor. $commitish and $ancestor should be peelable to a Git::Raw::Commit object, that is, it should be a Git::Raw::Commit or Git::Raw::Reference object, or alternatively a commit id or commit id prefix.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
