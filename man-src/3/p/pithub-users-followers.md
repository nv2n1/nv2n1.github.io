---
title: "Pithub::Users::Followers(3)"
name: "pithub-users-followers"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-users-followers/"
description: "Pithub::Users::Followers – Github v3 User Followers API"
---

<p>Pithub::Users::Followers – Github v3 User Followers API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>follow</h3>
<dl> 
<dt>•</dt> 
<dd>Follow a user  <pre>    PUT /user/following/:user
    </pre> <p>Examples:</p>  <pre>    my $f = Pithub::Users::Followers-&gt;new( token =&gt; 'b3c62c6' );
    my $result = $f-&gt;follow( user =&gt; 'plu' );
    </pre> </dd>
</dl> <h3>is_following</h3>
<dl> 
<dt>•</dt> 
<dd>Check if the authenticated user is following another given user  <pre>    GET /user/following/:user
    </pre> <p>Examples:</p>  <pre>    my $f = Pithub::Users::Followers-&gt;new( token =&gt; 'b3c62c6' );
    my $result = $f-&gt;is_following( user =&gt; 'rafl' );
    if ( $result-&gt;is_success ) {
        print &quot;plu is following rafl\n&quot;;
    }
    elsif ( $result-&gt;code == 404 ) {
        print &quot;plu is not following rafl\n&quot;;
    }
    </pre> </dd>
</dl> <h3>list</h3>
<ul> <li>List a user's followers:  <pre>    GET /users/:user/followers
    </pre> <p>Examples:</p>  <pre>    my $f = Pithub::Users::Followers-&gt;new;
    my $result = $f-&gt;list( user =&gt; 'plu' );
    </pre> </li> <li>List the authenticated user's followers:  <pre>    GET /user/followers
    </pre> <p>Examples:</p>  <pre>    my $f = Pithub::Users::Followers-&gt;new( token =&gt; 'b3c62c6' );
    my $result = $f-&gt;list;
    </pre> </li>
</ul> <h3>list_following</h3>
<ul> <li>List who a user is following:  <pre>    GET /users/:user/following
    </pre> <p>Examples:</p>  <pre>    my $f = Pithub::Users::Followers-&gt;new;
    my $result = $f-&gt;list_following( user =&gt; 'plu' );
    </pre> </li> <li>List who the authenticated user is following:  <pre>    GET /user/following
    </pre> <p>Examples:</p>  <pre>    my $f = Pithub::Users::Followers-&gt;new( token =&gt; 'b3c62c6' );
    my $result = $f-&gt;list_following;
    </pre> </li>
</ul> <h3>unfollow</h3>
<dl> 
<dt>•</dt> 
<dd>Unfollow a user  <pre>    DELETE /user/following/:user
    </pre> <p>Examples:</p>  <pre>    my $f = Pithub::Users::Followers-&gt;new;
    my $result = $f-&gt;unfollow( user =&gt; 'plu' );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
