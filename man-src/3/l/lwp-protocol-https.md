---
title: "LWP::Protocol::https(3)"
name: "lwp-protocol-https"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-protocol-https/"
description: "LWP::Protocol::https – Provide https support for LWP::UserAgent"
---

<p>LWP::Protocol::https – Provide https support for LWP::UserAgent</p> <h2>SYNOPSIS</h2>
<pre><code>  use LWP::UserAgent;
  $ua = LWP::UserAgent-&gt;new(ssl_opts =&gt; { verify_hostname =&gt; 1 });
  $res = $ua-&gt;get("https://www.example.com");
  # specify a CA path
  $ua = LWP::UserAgent-&gt;new(
      ssl_opts =&gt; {
          SSL_ca_path     =&gt; '/etc/ssl/certs',
          verify_hostname =&gt; 1,
      }
  );</code></pre><h2>DESCRIPTION</h2>
<p>The LWP::Protocol::https module provides support for using https schemed URLs with LWP. This module is a plug-in to the LWP protocol handling, so you don't use it directly. Once the module is installed LWP is able to access sites using HTTP over SSL/TLS.</p>
<p>If hostname verification is requested by LWP::UserAgent's &quot;ssl_opts&quot;, and neither &quot;SSL_ca_file&quot; nor &quot;SSL_ca_path&quot; is set, then &quot;SSL_ca_file&quot; is implied to be the one provided by Mozilla::CA. If the Mozilla::CA module isn't available SSL requests will fail. Either install this module, set up an alternative &quot;SSL_ca_file&quot; or disable hostname verification.</p>
<p>This module used to be bundled with the libwww-perl, but it was unbundled in v6.02 in order to be able to declare its dependencies properly for the CPAN tool-chain. Applications that need https support can just declare their dependency on LWP::Protocol::https and will no longer need to know what underlying modules to install.</p> <h2>SEE ALSO</h2>
<p>IO::Socket::SSL, Crypt::SSLeay, Mozilla::CA</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 1997-2011 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
