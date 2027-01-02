---
title: "HTTP::Headers::ActionPack::AuthenticationInfo(3)"
name: "http-headers-actionpack-authenticationinfo"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-authenticationinfo/"
description: "HTTP::Headers::ActionPack::AuthenticationInfo – The Authentication-Info Header"
---

<p>HTTP::Headers::ActionPack::AuthenticationInfo – The Authentication-Info Header</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::AuthenticationInfo;
  # create from string
  my $auth_info = HTTP::Headers::ActionPack::AuthenticationInfo-&gt;new_from_string(
      'qop=auth-int, rspauth="6629fae49393a05397450978507c4ef1", cnonce="0a4f113b", nc=00000001'
  );
  # create from parameters
  my $auth_info = HTTP::Headers::ActionPack::AuthenticationInfo-&gt;new(
      qop     =&gt; 'auth-int',
      rspauth =&gt; "6629fae49393a05397450978507c4ef1",
      cnonce  =&gt; "0a4f113b",
      nc      =&gt; '00000001'
  );</code></pre><h2>DESCRIPTION</h2>
<p>This class represents the Authentication-Info header, it is a pretty parameter based header and so inherits from HTTP::Headers::ActionPack::Core::BaseHeaderWithParams to handle all the parameters.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( %params )&quot;</dt> 
 
<dt>&quot;new_from_string ( $header_string )&quot;</dt> 
 
<dt>&quot;as_string&quot;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
