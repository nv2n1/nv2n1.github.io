---
title: "HTTP::Headers::ActionPack::Core::BaseHeaderList(3)"
name: "http-headers-actionpack-core-baseheaderlist"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-core-baseheaderlist/"
description: "HTTP::Headers::ActionPack::Core::BaseHeaderList – A Base Header List"
---

<p>HTTP::Headers::ActionPack::Core::BaseHeaderList – A Base Header List</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::Core::BaseHeaderList;</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class for header lists. There are no real user serviceable parts in here.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new_from_string ( $header_string )&quot;</dt> 
<dd>This accepts a HTTP header string which get parsed and loaded accordingly.</dd> 
<dt>&quot;as_string&quot;</dt> 

</dl> <h2>ABSTRACT METHODS</h2>
<dl> 
<dt>&quot;add&quot;</dt> 
 
<dt>&quot;add_header_value&quot;</dt> 
 
<dt>&quot;iterable&quot;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
