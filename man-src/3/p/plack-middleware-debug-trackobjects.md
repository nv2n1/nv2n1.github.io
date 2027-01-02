---
title: "Plack::Middleware::Debug::TrackObjects(3)"
name: "plack-middleware-debug-trackobjects"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-debug-trackobjects/"
description: "Plack::Middleware::Debug::TrackObjects – Track Objects panel"
---

<p>Plack::Middleware::Debug::TrackObjects – Track Objects panel</p> <h2>SYNOPSIS</h2>
<pre><code>  enable "Debug";
  enable "Debug::TrackObjects";</code></pre><p>And when you load the application with plackup or other launcher:</p><pre><code>  # track everything
  plackup -MDevel::TrackObjects=/^/ myapp.psgi</code></pre><p>You can specify the namespace with a regular expression. See Devel::TrackObjects for details.</p><h2>DESCRIPTION</h2>
<p>This debug panel captures objects created in a request cycle by using Devel::TrackObjects. You can run your applications multiple times (i.e. refreshing the page) to see if the count of tracked objects increases, in which case there are leaked objects.</p> <h2>SEE ALSO</h2>
<p>Plack::Middleware::Debug Devel::TrackObjects</p>
