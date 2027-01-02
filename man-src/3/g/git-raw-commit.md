---
title: "Git::Raw::Commit(3)"
name: "git-raw-commit"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-commit/"
description: "Git::Raw::Commit – Git commit class"
---

<p>Git::Raw::Commit – Git commit class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>SYNOPSIS</h2>
<pre><code>    use Git::Raw;
    # open the Git repository at $path
    my $repo = Git::Raw::Repository -&gt; open($path);
    # add a file to the repository default index
    my $index = $repo -&gt; index;
    $index -&gt; add('test');
    $index -&gt; write;
    # create a new tree out of the repository index
    my $tree_id = $index -&gt; write_tree;
    my $tree    = $repo -&gt; lookup($tree_id);
    # retrieve user's name and email from the Git configuration
    my $config = $repo -&gt; config;
    my $name   = $config -&gt; str('user.name');
    my $email  = $config -&gt; str('user.email');
    # create a new Git signature
    my $me = Git::Raw::Signature -&gt; now($name, $email);
    # create a new commit out of the above tree, with the repository HEAD as
    # parent
    my $commit = $repo -&gt; commit(
      'some commit', $me, $me, [ $repo -&gt; head -&gt; target ], $tree
    );</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Git::Raw::Commit&quot; represents a Git commit.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>create( $repo, $msg, $author, $committer, [@parents], $tree [, $update_ref ] )</h3>
<p>Create a new commit given a message, two Git::Raw::Signature (one is the commit author and the other the committer), a list of parent commits and a Git::Raw::Tree. If $update_ref is provided and is defined, the reference with the corresponding name is automatically updated or created. If $update_ref is &quot;undef&quot;, no reference is updated. If $update_ref is not provided, &quot;HEAD&quot; is updated.</p> <h3>annotated( )</h3>
<p>Create a Git::Raw::AnnotatedCommit from the commit.</p> <h3>amend( $baseline, [@parents], $tree [, $update_ref ] )</h3>
<p>Create a new commit using $baseline as a template for the message, author and committer. This method is useful for rewriting a commit, by replacing its parents and trees. See &quot;Git::Raw::Commit-&gt;create()&quot;</p> <h3>lookup( $repo, $id )</h3>
<p>Retrieve the commit corresponding to $id. This function is pretty much the same as &quot;$repo-&gt;lookup($id)&quot; except that it only returns commits. If the commit doesn't exist, this function will return &quot;undef&quot;.</p> <h3>owner( )</h3>
<p>Retrieve the Git::Raw::Repository owning the commit.</p> <h3>id( )</h3>
<p>Retrieve the id of the commit, as a string.</p> <h3>message( )</h3>
<p>Retrieve the message of the commit.</p> <h3>message_trailers( )</h3>
<p>Retrieve the message trailers of the commit. Returns a hash.</p> <h3>summary( )</h3>
<p>Retrieve the summary of the commit message.</p> <h3>body( )</h3>
<p>Retrieve the body of the commit message.</p> <h3>author( )</h3>
<p>Retrieve the Git::Raw::Signature representing the author of the commit.</p> <h3>committer( )</h3>
<p>Retrieve the Git::Raw::Signature representing the committer.</p> <h3>time( )</h3>
<p>Retrieve the committer time of the commit.</p> <h3>offset( )</h3>
<p>Retrieve the committer time offset (in minutes) of the commit.</p> <h3>tree( )</h3>
<p>Retrieve the Git::Raw::Tree the commit points to.</p> <h3>parents( )</h3>
<p>Retrieve the list of parents of the commit.</p> <h3>merge( $commit, [ \%merge_opts ])</h3>
<p>Merge $commit into this commit. See &quot;Git::Raw::Repository-&gt;merge()&quot; for valid %merge_opts values. Returns a Git::Raw::Index object containing the merge result.</p> <h3>ancestor( $gen )</h3>
<p>Retrieve the Git::Raw::Commit object that is the $gen'th generation ancestor of this commit, following only the first parents.</p> <h3>diff( [$parent_no, \%diff_opts] )</h3>
<p>Retrieve the diff associated with the commit. If the commit has no parents, $parent_no should not specified. Similarly, for merge commits, $parent_no should be specified. See &quot;Git::Raw::Repository-&gt;diff()&quot; for valid %diff_opts values. In this context, specifying a Git::Raw::Tree in %diff_opts will have no effect as it will be determined from the commit's parent.</p> <h3>as_email( [\%format_opts, \%diff_opts] )</h3>
<p>Retrieve the patch e-mail associated with the commit. See &quot;Git::Raw::Repository-&gt;diff()&quot; for valid %diff_opts values. In this context, specifying a Git::Raw::Tree in %diff_opts will have no effect as it will be determined from the commit's parent. Valid fields for the %format_opts hash are:</p>
<ul> <li>&quot;patch_no&quot; <p>The patch number for this commit.</p> </li> <li>&quot;total_patches&quot; <p>Total number of patches.</p> </li> <li>&quot;flags&quot; <p>E-mail generation flags. Valid fields for this hash include:</p> </li>
</ul> <dl> 
<dt>•</dt> 
<dd>&quot;exclude_subject_patch_marker&quot; <p>Don't insert &quot;[PATCH]&quot; in the subject header.</p> </dd>
</dl>  <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
