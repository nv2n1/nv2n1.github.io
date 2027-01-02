---
title: "Dancer2::Core::Dispatcher(3)"
name: "dancer2-core-dispatcher"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-dispatcher/"
description: "Dancer2::Core::Dispatcher – Class for dispatching request to the appropriate route handler"
---

<p>Dancer2::Core::Dispatcher – Class for dispatching request to the appropriate route handler</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dancer2::Core::Dispatcher;
    # Create an instance of dispatcher
    my $dispatcher = Dancer2::Core::Dispatcher-&gt;new( apps =&gt; [$app] );
    # Dispatch a request
    my $resp = $dispatcher-&gt;dispatch($env)-&gt;to_psgi;
    # Capture internal error of a response (if any) after a dispatch
    $dispatcher-&gt;response_internal_error($app, $error);
    # Capture response not found for an application the after dispatch
    $dispatcher-&gt;response_not_found($env);</code></pre><h2>ATTRIBUTES</h2> <h3>apps</h3>
<p>The apps is an array reference to Dancer2::Core::App.</p> <h3>default_content_type</h3>
<p>The default_content_type is a string which represents the context of the request. This attribute is read-only.</p> <h2>METHODS</h2> <h3>dispatch</h3>
<p>The &quot;dispatch&quot; method accepts the list of applications, hash reference for the <b>env</b> attribute of Dancer2::Core::Request and optionally the request object and an env as input arguments.</p>
<p>&quot;dispatch&quot; returns a response object of Dancer2::Core::Response.</p>
<p>Any before hook and matched route code is wrapped to allow DSL keywords such as forward and redirect to short-circuit remaining code, returning across multiple stack frames without having to throw an exception.</p> <h3>response_internal_error</h3>
<p>The &quot;response_internal_error&quot; takes as input the list of applications and a variable error and returns an object of Dancer2::Core::Error.</p> <h3>response_not_found</h3>
<p>The &quot;response_not_found&quot; consumes as input the list of applications and an object of type Dancer2::Core::App and returns an object Dancer2::Core::Error.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
