---
title: "HTTP::Headers::ActionPack::Authorization::Digest(3)"
name: "http-headers-actionpack-authorization-digest"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-authorization-digest/"
description: "HTTP::Headers::ActionPack::Authorization::Digest – The Digest Authorization Header"
---

<p>HTTP::Headers::ActionPack::Authorization::Digest – The Digest Authorization Header</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::Authorization::Digest;
  # create from string
  my $auth = HTTP::Headers::ActionPack::Authorization::Digest-&gt;new_from_string(
      q{Digest
        username="jon.dough@mobile.biz",
        realm="RoamingUsers@mobile.biz",
        nonce="CjPk9mRqNuT25eRkajM09uTl9nM09uTl9nMz5OX25PZz==",
        uri="sip:home.mobile.biz",
        qop=auth-int,
        nc=00000001,
        cnonce="0a4f113b",
        response="6629fae49393a05397450978507c4ef1",
        opaque="5ccc069c403ebaf9f0171e9517f40e41"}
  );
  # create from parameters
  my $auth = HTTP::Headers::ActionPack::Authorization::Digest-&gt;new(
      'Digest' =&gt; (
          username =&gt; 'jon.dough@mobile.biz',
          realm    =&gt; 'RoamingUsers@mobile.biz',
          nonce    =&gt; "CjPk9mRqNuT25eRkajM09uTl9nM09uTl9nMz5OX25PZz==",
          uri      =&gt; "sip:home.mobile.biz",
          qop      =&gt; 'auth-int',
          nc       =&gt; '00000001',
          cnonce   =&gt; "0a4f113b",
          response =&gt; "6629fae49393a05397450978507c4ef1",
          opaque   =&gt; "5ccc069c403ebaf9f0171e9517f40e41"
      )
  );</code></pre><h2>DESCRIPTION</h2>
<p>This class represents the Authorization header with the specific focus on the 'Basic' type. It is just a simple subclass of HTTP::Headers::ActionPack::Core::BaseAuthHeader</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( %params )&quot;</dt> 
 
<dt>&quot;new_from_string ( $header_string )&quot;</dt> 
 
<dt>&quot;username&quot;</dt> 
 
<dt>&quot;realm&quot;</dt> 
 
<dt>&quot;as_string&quot;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
