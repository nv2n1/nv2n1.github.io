---
title: "Plack::Middleware::Conditional(3)"
name: "plack-middleware-conditional"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-conditional/"
description: "Plack::Middleware::Conditional – Conditional wrapper for Plack middleware"
---

<p>Plack::Middleware::Conditional – Conditional wrapper for Plack middleware</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  builder {
      enable_if { $_[0]-&gt;{REMOTE_ADDR} eq '127.0.0.1' } 'StackTrace', force =&gt; 1;
      $app;
  };
  # or using the OO interface:
  $app = Plack::Middleware::Conditional-&gt;wrap(
      $app,
      condition  =&gt; sub { $_[0]-&gt;{REMOTE_ADDR} eq '127.0.0.1' },
      builder =&gt; sub { Plack::Middleware::StackTrace-&gt;wrap($_[0], force =&gt; 1) },
  );</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::Conditional is a piece of meta-middleware, to run a specific middleware component under runtime conditions. The goal of this middleware is to avoid baking runtime configuration options in individual middleware components, and rather share them as another middleware component.</p> <h2>EXAMPLES</h2>
<p>Note that some of the middleware component names are just made up for the explanation and might not exist.</p>

<pre>  # Minify JavaScript if the browser is Firefox
  enable_if { $_[0]-&gt;{HTTP_USER_AGENT} =~ /Firefox/ } 'JavaScriptMinifier';
  # Enable Stacktrace when being accessed from the local network
  enable_if { $_[0]-&gt;{REMOTE_ADDR} =~ /^10\.0\.1\.*/ } 'StackTrace';
  # Work with other conditional setter middleware:
  # Transcode Jpeg on the fly for mobile clients
  builder {
      enable 'MobileDetector';
      enable_if { $_[0]-&gt;{'plack.mobile_detected'} }
        'TranscodeJpeg', max_size =&gt; 30_000;
      $app;
  };
</pre>
<p>Note that in the last example <i>MobileDetector</i> should come first because the conditional check runs in <i>pre-run</i> conditions, which is from outer to inner: that is, from the top to the bottom in the Builder DSL code.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p>
<p>Steve Cook</p> <h2>SEE ALSO</h2>
<p>Plack::Builder</p>
