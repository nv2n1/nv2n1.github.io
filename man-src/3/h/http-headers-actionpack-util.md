---
title: "HTTP::Headers::ActionPack::Util(3)"
name: "http-headers-actionpack-util"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-util/"
description: "HTTP::Headers::ActionPack::Util – General Utility module"
---

<p>HTTP::Headers::ActionPack::Util – General Utility module</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::Util;</code></pre><h2>DESCRIPTION</h2>
<p>This is just a basic utility module used internally by HTTP::Headers::ActionPack. There are no real user serviceable parts in here.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;str2time&quot;</dt> 
<dd>This is imported from HTTP::Date and passed on here for export.</dd> 
<dt>&quot;split_header_words ( $header )&quot;</dt> 
<dd>This will split up a header, respecting all the quoted strings and such, and return the subject, followed by an array of parameter pairs. <p>The parameters are returned as an array so that ordering can be preserved.</p> </dd> 
<dt>&quot;join_header_words ( $subject, @params )&quot;</dt> 
<dd>This will canonicalize the header such that it will add a space between each semicolon and quote and escape all headers values appropriately.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
