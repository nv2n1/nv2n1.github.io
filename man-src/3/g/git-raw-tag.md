---
title: "Git::Raw::Tag(3)"
name: "git-raw-tag"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-tag/"
description: "Git::Raw::Tag – Git tag class"
---

<p>Git::Raw::Tag – Git tag class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>SYNOPSIS</h2>
<pre><code>    use Git::Raw;
    # open the Git repository at $path
    my $repo = Git::Raw::Repository -&gt; open($path);
    # retrieve user's name and email from the Git configuration
    my $config = $repo -&gt; config;
    my $name   = $config -&gt; str('user.name');
    my $email  = $config -&gt; str('user.email');
    # create a new Git signature
    my $me = Git::Raw::Signature -&gt; now($name, $email);
    # create a new tag
    my $tag = $repo -&gt; tag(
      'v0.1', 'Initial version', $me, $repo -&gt; head -&gt; target
    );</code></pre><h2>DESCRIPTION</h2>
<p>A Git::Raw::Tag represents an annotated Git tag.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>create( $repo, $name, $msg, $tagger, $target )</h3>
<p>Create a new annotated tag given a name, a message, a Git::Raw::Signature representing the tagger and a target object.</p> <h3>lookup( $repo, $id )</h3>
<p>Retrieve the tag corresponding to $id. This function is pretty much the same as &quot;$repo-&gt;lookup($id)&quot; except that it only returns tags. If the tag doesn't exist, this function will return &quot;undef&quot;.</p> <h3>owner( )</h3>
<p>Retrieve the Git::Raw::Repository owning the tag.</p> <h3>foreach( $repo, $callback, [$type] )</h3>
<p>Run $callback for every tag in the repo. The callback receives a tag object, which will either a be a Git::Raw::Tag object for annotated tags, or a Git::Raw::Reference for lightweight tags. $type may be &quot;all&quot;, &quot;annotated&quot; or &quot;lightweight&quot;. If $type is not specified or is &quot;undef&quot;, all tags will be returned. A non-zero return value stops the loop.</p> <h3>delete( )</h3>
<p>Delete the tag. The Git::Raw::Tag object must not be accessed afterwards.</p> <h3>id( )</h3>
<p>Retrieve the id of the tag, as a string.</p> <h3>name( )</h3>
<p>Retrieve the name of the tag.</p> <h3>message( )</h3>
<p>Retrieve the message of the tag.</p> <h3>tagger( )</h3>
<p>Retrieve the Git::Raw::Signature representing the tag's tagger. If there is no tagger, &quot;undef&quot; will be returned.</p> <h3>target( )</h3>
<p>Retrieve the target object of the tag.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
