---
title: "HTTP::Headers::ActionPack::Core::BaseAuthHeader(3)"
name: "http-headers-actionpack-core-baseauthheader"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-core-baseauthheader/"
description: "HTTP::Headers::ActionPack::Core::BaseAuthHeader – The base Auth Header"
---

<p>HTTP::Headers::ActionPack::Core::BaseAuthHeader – The base Auth Header</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::Core::BaseAuthHeader;</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class for Auth-style headers; it inherits from HTTP::Headers::ActionPack::Core::BaseHeaderWithParams.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( %params )&quot;</dt> 
 
<dt>&quot;new_from_string ( $header_string )&quot;</dt> 
 
<dt>&quot;auth_type&quot;</dt> 
 
<dt>&quot;as_string&quot;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
