---
title: "PONAPI::Client::Request::Role::HasRelationshipUpdateData(3)"
name: "ponapi-client-request-role-hasrelationshipupdatedata"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ponapi-client-request-role-hasrelationshipupdatedata/"
description: "PONAPI::Client::Request::Role::HasRelationshipUpdateData – request - role - has relationship-update-data"
---

<p>PONAPI::Client::Request::Role::HasRelationshipUpdateData – request - role - has relationship-update-data</p> <h2>VERSION</h2>
<p>version 0.002012</p> <h2>DESCRIPTION</h2>
<p>Similar to PONAPI::Client::Request::Role::HasData, but for relationship updates. Unlike the rest of the spec, relationship updates can take not just a hashref of data, but also undef, or an arrayref.</p>

<pre>    # Replaces the specified relationship(s) with a one-to-one relationship to foo.
    $client-&gt;update_relationships( ..., data =&gt; { type =&gt; &quot;foo&quot;, id =&gt; 4 } );
    # Replaces the
    $client-&gt;update_relationships( ..., data =&gt; [ { type =&gt; &quot;foo&quot;, id =&gt; 4 }, { ... } ] );
    # Clears the relationship
    $client-&gt;update_relationships( ..., data =&gt; undef );
    $client-&gt;update_relationships( ..., data =&gt; [] );
</pre>
<p>The underlaying repository decides whether the one-to-one or one-to-many difference is significant.</p> <h2>AUTHORS</h2>
<ul> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Brian Fraser &lt;hugmeir@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019 by Mickey Nasriachi, Stevan Little, Brian Fraser.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
