---
title: "Plack::Loader::Shotgun(3)"
name: "plack-loader-shotgun"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-loader-shotgun/"
description: "Plack::Loader::Shotgun – forking implementation of plackup"
---

<p>Plack::Loader::Shotgun – forking implementation of plackup</p> <h2>SYNOPSIS</h2>
<pre><code>  plackup -L Shotgun</code></pre><h2>DESCRIPTION</h2>
<p>Shotgun loader delays the compilation and execution of your application until the runtime. When a new request comes in, this forks a new child, compiles your code and runs the application.</p>
<p>This should be an ultimate alternative solution when reloading with Plack::Middleware::Refresh doesn't work, or plackup's default &quot;-r&quot; filesystem watcher causes problems. I can imagine this is useful for applications which expects their application is only evaluated once (like in-file templates) or on operating systems with broken fork implementation, etc.</p>
<p>This is much like good old CGI's fork and run but you don't need a web server, and there's a benefit of preloading modules that are not likely to change. For instance if you develop a web application using Moose and DBIx::Class,</p>

<pre>  plackup -MMoose -MDBIx::Class -L Shotgun yourapp.psgi
</pre>
<p>would preload those modules and only re-evaluates your code in every request.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa with an inspiration from &lt;http://github.com/rtomayko/shotgun&gt;</p> <h2>SEE ALSO</h2>
<p>plackup</p>
