---
title: "HTTP::Headers::ActionPack::WWWAuthenticate(3)"
name: "http-headers-actionpack-wwwauthenticate"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-wwwauthenticate/"
description: "HTTP::Headers::ActionPack::WWWAuthenticate – The WWW-Authenticate Header"
---

<p>HTTP::Headers::ActionPack::WWWAuthenticate – The WWW-Authenticate Header</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::WWWAuthenticate;
  # create from string
  my $www_authen = HTTP::Headers::ActionPack::WWWAuthenticate-&gt;new_from_string(
      'Basic realm="WallyWorld"'
  );
  # create using parameters
  my $www_authen = HTTP::Headers::ActionPack::WWWAuthenticate-&gt;new(
      'Basic' =&gt; (
          realm =&gt; 'WallyWorld'
      )
  );
  # create from string
  my $www_authen = HTTP::Headers::ActionPack::WWWAuthenticate-&gt;new_from_string(
      q{Digest
          realm="testrealm@host.com",
          qop="auth,auth-int",
          nonce="dcd98b7102dd2f0e8b11d0f600bfb0c093",
          opaque="5ccc069c403ebaf9f0171e9517f40e41"'}
  );
  # create using parameters
  my $www_authen = HTTP::Headers::ActionPack::WWWAuthenticate-&gt;new(
      'Digest' =&gt; (
          realm  =&gt; 'testrealm@host.com',
          qop    =&gt; "auth,auth-int",
          nonce  =&gt; "dcd98b7102dd2f0e8b11d0f600bfb0c093",
          opaque =&gt; "5ccc069c403ebaf9f0171e9517f40e41"
      )
  );</code></pre><h2>DESCRIPTION</h2>
<p>This class represents the WWW-Authenticate header and all it's variations, it is based on the HTTP::Headers::ActionPack::Core::BaseAuthHeader class.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( %params )&quot;</dt> 
 
<dt>&quot;new_from_string ( $header_string )&quot;</dt> 
 
<dt>&quot;realm&quot;</dt> 
 
<dt>&quot;as_string&quot;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
