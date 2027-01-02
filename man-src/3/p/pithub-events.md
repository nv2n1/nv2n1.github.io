---
title: "Pithub::Events(3)"
name: "pithub-events"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-events/"
description: "Pithub::Events – Github v3 Events API"
---

<p>Pithub::Events – Github v3 Events API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>issue</h3>
<dl> 
<dt>•</dt> 
<dd>List issue events for a repository  <pre>    GET /repos/:user/:repo/issues/events
    </pre> <p>Examples:</p>  <pre>    my $e      = Pithub::Events-&gt;new;
    my $result = $e-&gt;issue(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
    );
    </pre> </dd>
</dl> <h3>network</h3>
<dl> 
<dt>•</dt> 
<dd>List public events for a network of repositories  <pre>    GET /networks/:user/:repo/events
    </pre> <p>Examples:</p>  <pre>    my $e      = Pithub::Events-&gt;new;
    my $result = $e-&gt;network(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
    );
    </pre> </dd>
</dl> <h3>org</h3>
<dl> 
<dt>•</dt> 
<dd>List public events for an organization  <pre>    GET /orgs/:org/events
    </pre> <p>Examples:</p>  <pre>    my $e = Pithub::Events-&gt;new;
    my $result = $e-&gt;org( org =&gt; 'CPAN-API' );
    </pre> </dd>
</dl> <h3>org_for_user</h3>
<dl> 
<dt>•</dt> 
<dd>List events for an organization  <pre>    GET /users/:user/events/orgs/:org
    </pre> <p>Examples:</p>  <pre>    my $e = Pithub::Events-&gt;new;
    my $result = $e-&gt;org(
        org  =&gt; 'CPAN-API',
        user =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h3>public</h3>
<dl> 
<dt>•</dt> 
<dd>List public events  <pre>    GET /events
    </pre> <p>Examples:</p>  <pre>    my $e      = Pithub::Events-&gt;new;
    my $result = $e-&gt;public;
    </pre> </dd>
</dl> <h3>repos</h3>
<dl> 
<dt>•</dt> 
<dd>List repository events  <pre>    GET /repos/:user/:repo/events
    </pre> <p>Examples:</p>  <pre>    my $e      = Pithub::Events-&gt;new;
    my $result = $e-&gt;repos(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
    );
    </pre> </dd>
</dl> <h3>user_performed</h3>
<dl> 
<dt>•</dt> 
<dd>List events performed by a user  <pre>    GET /users/:user/events
    </pre> <p>If you are authenticated as the given user, you will see your private events. Otherwise, you'll only see public events.</p> <p>Examples:</p>  <pre>    my $e = Pithub::Events-&gt;new;
    my $result = $e-&gt;user_performed( user =&gt; 'plu' );
    # List public events performed by a user
    my $e      = Pithub::Events-&gt;new;
    my $result = $e-&gt;user_performed(
        user   =&gt; 'plu',
        public =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>user_received</h3>
<dl> 
<dt>•</dt> 
<dd>List events that a user has received  <pre>    GET /users/:user/received_events
    </pre> <p>These are events that you've received by watching repos and following users. If you are authenticated as the given user, you will see private events. Otherwise, you'll only see public events.</p> <p>Examples:</p>  <pre>    my $e = Pithub::Events-&gt;new;
    my $result = $e-&gt;user_received( user =&gt; 'plu' );
    # List public events that a user has received
    my $e      = Pithub::Events-&gt;new;
    my $result = $e-&gt;user_received(
        user   =&gt; 'plu',
        public =&gt; 1,
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
