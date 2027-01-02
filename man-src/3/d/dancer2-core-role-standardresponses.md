---
title: "Dancer2::Core::Role::StandardResponses(3)"
name: "dancer2-core-role-standardresponses"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-role-standardresponses/"
description: "Dancer2::Core::Role::StandardResponses – Role to provide commonly used responses"
---

<p>Dancer2::Core::Role::StandardResponses – Role to provide commonly used responses</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>METHODS</h2> <h3>response</h3>
<p>Generic method that produces a custom response given with a code and a message:</p>

<pre>    $self-&gt;response( $app, 404, 'Not Found' );
</pre>
<p>This could be used to create your own, which is separate from the standard one:</p>

<pre>    $self-&gt;response( $app, 404, 'File missing in action' );
</pre> <h3>standard_response</h3>
<p>Produces a standard response using the code.</p>

<pre>    # first example can be more easily written as
    $self-&gt;standard_response( $app, 404 );
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
