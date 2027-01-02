---
title: "Pithub::Users::Keys(3)"
name: "pithub-users-keys"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-users-keys/"
description: "Pithub::Users::Keys – Github v3 User Keys API"
---

<p>Pithub::Users::Keys – Github v3 User Keys API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a public key  <pre>    POST /user/keys
    </pre> <p>Examples:</p>  <pre>    my $k = Pithub::Users::Keys-&gt;new( token =&gt; 'b3c62c6' );
    my $result = $k-&gt;create(
        data =&gt; {
            title =&gt; 'plu@localhost',
            key   =&gt; 'ssh-rsa AAA...',
        }
    );
    </pre> </dd>
</dl> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Delete a public key  <pre>    DELETE /user/keys/:id
    </pre> <p>Examples:</p>  <pre>    my $k = Pithub::Users::Keys-&gt;new( token =&gt; 'b3c62c6' );
    my $result = $k-&gt;delete( key_id =&gt; 123 );
    </pre> </dd>
</dl> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single public key  <pre>    GET /user/keys/:id
    </pre> <p>Examples:</p>  <pre>    my $k = Pithub::Users::Keys-&gt;new( token =&gt; 'b3c62c6' );
    my $result = $k-&gt;get( key_id =&gt; 123 );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List public keys for a user  <pre>    GET /user/keys
    </pre> <p>Examples:</p>  <pre>    my $k = Pithub::Users::Keys-&gt;new( token =&gt; 'b3c62c6' );
    my $result = $k-&gt;list;
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
