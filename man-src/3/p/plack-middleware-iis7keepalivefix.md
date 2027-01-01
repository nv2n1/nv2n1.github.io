---
title: "Plack::Middleware::IIS7KeepAliveFix(3)"
name: "plack-middleware-iis7keepalivefix"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-iis7keepalivefix/"
description: "Plack::Middleware::IIS7KeepAliveFix – fixes buffer being cut off on redirect when keep-alive is active on IIS."
---

<p>Plack::Middleware::IIS7KeepAliveFix – fixes buffer being cut off on redirect when keep-alive is active on IIS.</p> <h2>SYNOPSIS</h2>
<pre><code>  # in your app.psgi
  use Plack::Builder;
  builder {
    enable "IIS7KeepAliveFix";
    $app;
  };
  # Or from the command line
  plackup -s FCGI -e 'enable "IIS7KeepAliveFix"' /path/to/app.psgi</code></pre><h2>DESCRIPTION</h2>
<p>This middleware fixes buffer being cut off on redirect when keep-alive is active on IIS7.</p> <h2>AUTHORS</h2>
<p>KnowZeroX</p>
