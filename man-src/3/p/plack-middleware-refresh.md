---
title: "Plack::Middleware::Refresh(3)"
name: "plack-middleware-refresh"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-refresh/"
description: "Plack::Middleware::Refresh – Refresh all modules in %INC"
---

<p>Plack::Middleware::Refresh – Refresh all modules in %INC</p> <h2>SYNOPSIS</h2>
<pre><code>  enable "Refresh", cooldown =&gt; 3;
  $app;</code></pre><h2>DESCRIPTION</h2>
<p>This is <i>yet another</i> approach to refresh modules in %INC during the development cycle, without the need to have a forking process to watch for filesystem updates. This middleware, in a request time, compares the last refresh time and the current time and if the difference is bigger than <i>cooldown</i> seconds which defaults to 10, call Module::Refresh to reload all Perl modules in %INC if the files have been modified.</p>
<p>Note that this only reloads modules and not other files such as templates.</p>
<p>This middleware is quite similar to what Rack::Reoader does. If you have issues with this reloading technique, for instance when you have in-file templates that needs to be recompiled, or Moose classes that has &quot;make_immutable&quot;, take a look at plackup's default -r option or Plack::Loader::Shotgun instead.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Module::Refresh Rack::Reloader</p>
