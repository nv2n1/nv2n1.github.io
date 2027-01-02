---
title: "HTTP::Headers::ActionPack::MediaTypeList(3)"
name: "http-headers-actionpack-mediatypelist"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-mediatypelist/"
description: "HTTP::Headers::ActionPack::MediaTypeList – A Priority List customized for Media Types"
---

<p>HTTP::Headers::ActionPack::MediaTypeList – A Priority List customized for Media Types</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::MediaTypeList;
  # normal constructor
  my $list = HTTP::Headers::ActionPack::MediaTypeList-&gt;new(
      HTTP::Headers::ActionPack::MediaType-&gt;new('audio/*', q =&gt; 0.2 ),
      HTTP::Headers::ActionPack::MediaType-&gt;new('audio/basic', q =&gt; 1.0 )
  );
  # you can also specify the 'q'
  # rating independent of the
  # media type definition
  my $list = HTTP::Headers::ActionPack::MediaTypeList-&gt;new(
      [ 0.2 =&gt; HTTP::Headers::ActionPack::MediaType-&gt;new('audio/*', q =&gt; 0.2 )     ],
      [ 1.0 =&gt; HTTP::Headers::ActionPack::MediaType-&gt;new('audio/basic' ) ]
  );
  # or from a string
  my $list = HTTP::Headers::ActionPack::MediaTypeList-&gt;new_from_string(
      'audio/*; q=0.2, audio/basic'
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of the HTTP::Headers::ActionPack::PriorityList class with some specific media-type features. It is the default object used to parse most of the &quot;Accept&quot; header since they will often contain more then one media type.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;iterable&quot;</dt> 
<dd>This returns the same data type as the parent (two element ARRAY ref with quality and choice), but the choice element will be a HTTP::Headers::ActionPack::MediaType object. This is also sorted in a very specific manner in order to align with RFC-2616 Sec14.  <pre>  Media ranges can be overridden by more specific
  media ranges or specific media types. If more
  than one media range applies to a given type,
  the most specific reference has precedence.
    </pre> </dd> 
<dt>&quot;canonicalize_choice&quot;</dt> 
<dd>If this is passed a string, it returns a new HTTP::Headers::ActionPack::MediaType object from that string. If it receives an object it simply returns that object as is.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
