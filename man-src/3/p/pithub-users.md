---
title: "Pithub::Users(3)"
name: "pithub-users"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-users/"
description: "Pithub::Users – Github v3 Users API"
---

<p>Pithub::Users – Github v3 Users API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>emails</h3>
<p>Provides access to Pithub::Users::Emails.</p> <h3>followers</h3>
<p>Provides access to Pithub::Users::Followers.</p> <h3>get</h3>
<ul> <li>Get a single user  <pre>    GET /users/:user
    </pre> <p>Examples:</p>  <pre>    my $u = Pithub::Users-&gt;new;
    my $result = $u-&gt;get( user =&gt; 'plu');
    </pre> </li> <li>Get the authenticated user  <pre>    GET /user
    </pre> <p>Examples:</p>  <pre>    my $u = Pithub::Users-&gt;new( token =&gt; 'b3c62c6' );
    my $result = $u-&gt;get;
    </pre> </li>
</ul> <h3>keys</h3>
<p>Provides access to Pithub::Users::Keys.</p> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Update the authenticated user  <pre>    PATCH /user
    </pre> <p>Examples:</p>  <pre>    my $u = Pithub::Users-&gt;new( token =&gt; 'b3c62c6' );
    my $result = $u-&gt;update( data =&gt; { email =&gt; 'plu@cpan.org' } );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
