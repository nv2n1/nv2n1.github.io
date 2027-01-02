---
title: "HTTP::Headers::ActionPack::Core::BaseHeaderWithParams(3)"
name: "http-headers-actionpack-core-baseheaderwithparams"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-core-baseheaderwithparams/"
description: "HTTP::Headers::ActionPack::Core::BaseHeaderWithParams – A Base header type with parameters"
---

<p>HTTP::Headers::ActionPack::Core::BaseHeaderWithParams – A Base header type with parameters</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::Core::BaseHeaderWithParams;</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class for header values which contain a parameter list. There are no real user serviceable parts in here.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;params&quot;</dt> 
<dd>Accessor for the unordered hash-ref of parameters.</dd> 
<dt>&quot;add_param( $key, $value )&quot;</dt> 
<dd>Add in a parameter, it will be placed at end very end of the parameter order.</dd> 
<dt>remove_param( $key )</dt> 
<dd>Remove a parameter from the link.</dd> 
<dt>&quot;params_are_empty&quot;</dt> 
<dd>Returns false if there are no parameters on the invocant.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
