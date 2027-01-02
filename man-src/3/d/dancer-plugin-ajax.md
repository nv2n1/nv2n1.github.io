---
title: "Dancer::Plugin::Ajax(3)"
name: "dancer-plugin-ajax"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-plugin-ajax/"
description: "Dancer::Plugin::Ajax – a plugin for adding Ajax route handlers"
---

<p>Dancer::Plugin::Ajax – a plugin for adding Ajax route handlers</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyWebApp;
    use Dancer;
    use Dancer::Plugin::Ajax;
    ajax '/check_for_update' =&gt; sub {
        # ... some Ajax code
    };
    dance;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;ajax&quot; keyword which is exported by this plugin allow you to define a route handler optimized for Ajax queries.</p>
<p>The route handler code will be compiled to behave like the following:</p>
<ul> <li>Pass if the request header X-Requested-With doesn't equal XMLHttpRequest</li> <li>Disable the layout</li> <li>The action built matches POST / GET requests.</li>
</ul> <h2>CONFIGURATION</h2>
<p>By default the plugin will use a content-type of 'text/xml' but this can be overwritten with plugin setting 'content_type'.</p>
<p>Here is example to use JSON:</p>

<pre>  plugins:
    'Ajax':
      content_type: 'application/json'
</pre> <h2>AUTHOR</h2>
<p>This module has been written by Alexis Sukrieh &lt;sukria@sukria.net&gt;</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
