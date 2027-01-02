---
title: "dancer(1)"
name: "dancer"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dancer/"
description: "dancer – helper script to create new Dancer applications"
---

<p>dancer – helper script to create new Dancer applications</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>dancer [options] -a &lt;appname&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Helper script for providing a bootstrapping method to quickly and easily create the framework for a new Dancer application.</p> <h2>OPTIONS</h2>
<pre>    -h, --help            : print what you are currently reading
    -a, --application     : the name of your application
    -p, --path            : the path where to create your application
                              (current directory if not specified)
    -x, --no-check        : don't check for the latest version of Dancer
                              (checking version implies internet connection)
    -v, --version         : print the version of dancer being used
</pre> <h2>EXAMPLE</h2>
<p>Here is an application created with dancer:</p>

<pre>    $ dancer -a MyWeb::App
    + MyWeb-App
        + MyWeb-App/bin
        + MyWeb-App/bin/app.pl
        + MyWeb-App/config.yml
        + MyWeb-App/environments
        + MyWeb-App/environments/development.yml
        + MyWeb-App/environments/production.yml
        + MyWeb-App/views
        + MyWeb-App/views/index.tt
        + MyWeb-App/views/layouts
        + MyWeb-App/views/layouts/main.tt
        + MyWeb-App/MANIFEST.SKIP
        + MyWeb-App/lib
        + MyWeb-App/lib/MyWeb
        + MyWeb-App/lib/MyWeb/App.pm
        + MyWeb-App/public
        + MyWeb-App/public/css
        + MyWeb-App/public/css/style.css
        + MyWeb-App/public/css/error.css
        + MyWeb-App/public/images
        + MyWeb-App/public/500.html
        + MyWeb-App/public/404.html
        + MyWeb-App/public/dispatch.fcgi
        + MyWeb-App/public/dispatch.cgi
        + MyWeb-App/public/javascripts
        + MyWeb-App/public/javascripts/jquery.min.js
        + MyWeb-App/t
        + MyWeb-App/t/002_index_route.t
        + MyWeb-App/t/001_base.t
        + MyWeb-App/Makefile.PL
</pre>
<p>The application is ready to serve:</p>

<pre>    $ cd MyWeb-App
    $ ./bin/app.pl
    &gt;&gt; Listening on 127.0.0.1:3000
    == Entering the development dance floor ...
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
