---
title: "Pithub::Users::Emails(3)"
name: "pithub-users-emails"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-users-emails/"
description: "Pithub::Users::Emails – Github v3 User Emails API"
---

<p>Pithub::Users::Emails – Github v3 User Emails API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>add</h3>
<dl> 
<dt>•</dt> 
<dd>Add email address(es)  <pre>    POST /user/emails
    </pre> <p>Examples:</p>  <pre>    my $e = Pithub::Users::Emails-&gt;new( token =&gt; 'b3c62c6' );
    my $result = $e-&gt;add( data =&gt; [ 'plu@cpan.org', 'plu@pqpq.de' ] );
    </pre> </dd>
</dl> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Delete email address(es)  <pre>    DELETE /user/emails
    </pre> <p>Examples:</p>  <pre>    my $e = Pithub::Users::Emails-&gt;new( token =&gt; 'b3c62c6' );
    my $result = $e-&gt;delete( data =&gt; [ 'plu@cpan.org', 'plu@pqpq.de' ] );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List email addresses for a user  <pre>    GET /user/emails
    </pre> <p>Examples:</p>  <pre>    my $e = Pithub::Users::Emails-&gt;new( token =&gt; 'b3c62c6' );
    my $result = $e-&gt;list;
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
