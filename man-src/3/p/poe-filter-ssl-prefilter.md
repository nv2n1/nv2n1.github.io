---
title: "POE::Filter::SSL::PreFilter(3)"
name: "poe-filter-ssl-prefilter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-ssl-prefilter/"
description: "POE::Filter::SSL::Prefilter – Allow one to add a PreFilter on Components using Wheels"
---

<p>POE::Filter::SSL::Prefilter – Allow one to add a PreFilter on Components using Wheels</p> <h2>VERSION</h2>
<p>Version 0.39</p> <h2>DESCRIPTION</h2>
<p>This is an extension for some POE::Component::Server modules to use POE::Filters in front of their own used Filters</p> <h2>SYNOPSIS</h2>
<p>By default filters like POE::Filter::SSL can only be used if you specify the filters by manualy creating the POE::Wheel by our own. This allows this to be done if a component is doing this.</p><dl> 
<dt>HTTPS-Server</dt> 
<dd> <pre>  use POE::Filter::SSL;
  use POE::Component::Server::HTTP;
  use HTTP::Status;
  my $aliases = POE::Component::Server::HTTP-&gt;new(
    Port =&gt; 443,
    ContentHandler =&gt; {
      '/' =&gt; \&amp;handler,
      '/dir/' =&gt; sub { return; },
      '/file' =&gt; sub { return; }
    },
    Headers =&gt; { Server =&gt; 'My Server' },
    PreFilter =&gt; POE::Filter::SSL-&gt;new(
      crt    =&gt; 'server.crt',
      key    =&gt; 'server.key',
      cacrt  =&gt; 'ca.crt'
    )
  );
  sub handler {
    my ($request, $response) = @_;
    $response-&gt;code(RC_OK);
    $response-&gt;content(&quot;Hi, you fetched &quot;. $request-&gt;uri);
    return RC_OK;
  }
  POE::Kernel-&gt;run();
  POE::Kernel-&gt;call($aliases-&gt;{httpd}, &quot;shutdown&quot;);
  # next line isn't really needed
  POE::Kernel-&gt;call($aliases-&gt;{tcp}, &quot;shutdown&quot;);
    </pre> </dd>
</dl><h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2010-2017 Markus Schraeder, CryptoMagic GmbH, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
