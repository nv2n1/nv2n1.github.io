---
title: "Dancer2::Core::Route(3)"
name: "dancer2-core-route"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-route/"
description: "Dancer2::Core::Route – Dancer2's route handler"
---

<p>Dancer2::Core::Route – Dancer2's route handler</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>ATTRIBUTES</h2> <h3>method</h3>
<p>The HTTP method of the route (lowercase). Required.</p> <h3>code</h3>
<p>The code reference to execute when the route is ran. Required.</p> <h3>regexp</h3>
<p>The regular expression that defines the path of the route. Required. Coerce from Dancer2's route <i>patterns</i>.</p> <h3>prefix</h3>
<p>The prefix to prepend to the &quot;regexp&quot;. Optional.</p> <h3>options</h3>
<p>A HashRef of conditions on which the matching will depend. Optional.</p> <h2>METHODS</h2> <h3>match</h3>
<p>Try to match the route with a given Dancer2::Core::Request object. Returns the hash of matching data if success (captures and values of the route against the path of the request) or &quot;undef&quot; if not.</p>

<pre>    my $match = $route-&gt;match( $request );
</pre> <h3>execute</h3>
<p>Runs the coderef of the route.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
