---
title: "MetaCPAN::Client::Favorite(3)"
name: "metacpan-client-favorite"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-favorite/"
description: "MetaCPAN::Client::Favorite – A Favorite data object"
---

<p>MetaCPAN::Client::Favorite – A Favorite data object</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>SYNOPSIS</h2>
<pre><code>    # Query favorites for a given distribution:
    my $favorites = $mcpan-&gt;favorite( {
        distribution =&gt; 'Moose'
    } );
    # Total number of matches ("how many favorites does the dist have?"):
    print $favorites-&gt;total;
    # Iterate over the favorite matches
    while ( my $fav = $favorites-&gt;next ) { ... }</code></pre><h2>DESCRIPTION</h2>
<p>A MetaCPAN favorite entity object.</p> <h2>ATTRIBUTES</h2> <h3>date</h3>
<p>An ISO8601 datetime string like &quot;2016-11-19T12:41:46&quot; indicating when the favorite was created.</p> <h3>user</h3>
<p>The user ID (<b>not</b> PAUSE ID) of the person who favorited the thing in question.</p> <h3>release</h3>
<p>The release that was favorited.</p> <h3>id</h3>
<p>The favorite ID.</p> <h3>author</h3>
<p>The PAUSE ID of the author whose release was favorited.</p> <h3>distribution</h3>
<p>The distribution that was favorited.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
