---
title: "HTTP::Headers::ActionPack::PriorityList(3)"
name: "http-headers-actionpack-prioritylist"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-prioritylist/"
description: "HTTP::Headers::ActionPack::PriorityList – A Priority List"
---

<p>HTTP::Headers::ActionPack::PriorityList – A Priority List</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::PriorityList;
  # simple constructor
  my $plist = HTTP::Headers::ActionPack::PriorityList-&gt;new(
      [ 1.0 =&gt; 'foo' ],
      [ 0.5 =&gt; 'bar' ],
      [ 0.2 =&gt; 'baz' ],
  );
  # from headers
  my $plist = HTTP::Headers::ActionPack::PriorityList-&gt;new_from_string(
      'foo; q=1.0, bar; q=0.5, baz; q=0.2'
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple priority list implementation, this is used to handle the Accept-* headers as they typically will contain values along with a &quot;q&quot; value to indicate quality.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
 
<dt>&quot;new_from_string ( $header_string )&quot;</dt> 
<dd>This accepts a HTTP header string which get parsed and loaded accordingly.</dd> 
<dt>&quot;index&quot;</dt> 
 
<dt>&quot;items&quot;</dt> 
 
<dt>&quot;add ( $quality, $choice )&quot;</dt> 
<dd>Add in a new $choice with a given $quality.</dd> 
<dt>&quot;get ( $quality )&quot;</dt> 
<dd>Given a certain $quality, it returns the various choices available.</dd> 
<dt>&quot;priority_of ( $choice )&quot;</dt> 
<dd>Given a certain $choice this returns the associated quality of it.</dd> 
<dt>&quot;iterable&quot;</dt> 
<dd>This returns a list of two item ARRAY refs with the quality as the first item and the associated choice as the second item. These are sorted accordingly. <p>When two items have the same priority, they are returned in the order that they were found in the header.</p> </dd> 
<dt>&quot;canonicalize_choice&quot;</dt> 
<dd>By default, this does nothing. It exists so that subclasses can override it.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
