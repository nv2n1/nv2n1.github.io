---
title: "HTTP::Headers::ActionPack::Authorization::Basic(3)"
name: "http-headers-actionpack-authorization-basic"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-authorization-basic/"
description: "HTTP::Headers::ActionPack::Authorization::Basic – The Basic Authorization Header"
---

<p>HTTP::Headers::ActionPack::Authorization::Basic – The Basic Authorization Header</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::Authorization::Basic;
  # create from string
  my $auth = HTTP::Headers::ActionPack::Authorization::Basic-&gt;new_from_string(
      'Basic QWxhZGRpbjpvcGVuIHNlc2FtZQ=='
  );
  # create from parameters
  my $auth = HTTP::Headers::ActionPack::Authorization::Basic-&gt;new(
      'Basic' =&gt; {
          username =&gt; 'Aladdin',
          password =&gt; 'open sesame'
      }
  );
  my $auth = HTTP::Headers::ActionPack::Authorization::Basic-&gt;new(
      'Basic' =&gt; [ 'Aladdin', 'open sesame' ]
  );
  my $auth = HTTP::Headers::ActionPack::Authorization::Basic-&gt;new(
      'Basic' =&gt; 'QWxhZGRpbjpvcGVuIHNlc2FtZQ=='
  );</code></pre><h2>DESCRIPTION</h2>
<p>This class represents the Authorization header with the specific focus on the 'Basic' type.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( $type, $credentials )&quot;</dt> 
<dd>The $credentials argument can either be a Base64 encoded string (as would be passed in via the header), a HASH ref with username and password keys, or a two element ARRAY ref where the first element is the username and the second the password.</dd> 
<dt>&quot;new_from_string ( $header_string )&quot;</dt> 
 
<dt>&quot;auth_type&quot;</dt> 
 
<dt>&quot;username&quot;</dt> 
 
<dt>&quot;password&quot;</dt> 
 
<dt>&quot;as_string&quot;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
