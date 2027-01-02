---
title: "Dancer2::Handler::AutoPage(3)"
name: "dancer2-handler-autopage"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-handler-autopage/"
description: "Dancer2::Handler::AutoPage – Class for handling the AutoPage feature"
---

<p>Dancer2::Handler::AutoPage – Class for handling the AutoPage feature</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>The AutoPage feature is a Handler (turned off by default) that is responsible for serving pages that match an existing template. If a view exists with a name that matches the requested path, Dancer2 processes the request using the Autopage handler.</p>
<p>To turn it add to your config file:</p>

<pre>      auto_page: 1
</pre>
<p>This allows you to easily serve simple pages without having to write a route definition for them.</p>
<p>If there's no view with the name request, the route passes, allowing other matching routes to be dispatched.</p> <h2>METHODS</h2> <h3>register</h3>
<p>Creates the routes.</p> <h3>code</h3>
<p>A code reference that processes the route request.</p> <h3>methods</h3>
<p>The methods that should be served for autopages.</p>
<p>Default: <b>head</b>, <b>get</b>.</p> <h3>regexp</h3>
<p>The regexp (path) we want to match.</p>
<p>Default: <b>/:page</b>.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
