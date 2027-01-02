---
title: "HTTP::Headers::ActionPack::MediaType(3)"
name: "http-headers-actionpack-mediatype"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-mediatype/"
description: "HTTP::Headers::ActionPack::MediaType – A Media Type"
---

<p>HTTP::Headers::ActionPack::MediaType – A Media Type</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::MediaType;
  # normal constructor
  my $mt = HTTP::Headers::ActionPack::MediaType-&gt;new(
      'application/xml' =&gt; (
          'q'       =&gt; 0.5,
          'charset' =&gt; 'UTF-8'
      )
  );
  # construct from string
  my $mt = HTTP::Headers::ActionPack::MediaType-&gt;new_from_string(
      'application/xml; q=0.5; charset=UTF-8'
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is an object which represents an HTTP media type definition. This is most often found as a member of a HTTP::Headers::ActionPack::MediaTypeList object.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;type&quot;</dt> 
<dd>Accessor for the type.</dd> 
<dt>&quot;major&quot;</dt> 
<dd>The major portion of the media type name.</dd> 
<dt>&quot;minor&quot;</dt> 
<dd>The minor portion of the media type name.</dd> 
<dt>&quot;matches_all&quot;</dt> 
<dd>A media type matched all if the type is &quot;*/*&quot; and if it has no parameters.</dd> 
<dt>&quot;equals ( $media_type | $media_type_string )&quot;</dt> 
<dd>This will attempt to determine if the $media_type is exactly the same as itself. If given a $media_type_string it will parse it into an object. <p>In order for two type to be equal, the types must match exactly and the parameters much match exactly.</p> </dd> 
<dt>&quot;exact_match ( $media_type | $media_type_string )&quot;</dt> 
<dd>This will attempt to determine if the $media_type is a match with itself using the &quot;type_matches&quot; method below. If given a $media_type_string it will parse it into an object. <p>In order for an exact match to occur it the types must be compatible and the parameters much match exactly.</p> </dd> 
<dt>&quot;match ( $media_type | $media_type_string )&quot;</dt> 
<dd>This will attempt to determine if the $media_type is a match with itself using the &quot;type_matches&quot; method and &quot;params_match&quot; method below. If given a $media_type_string it will parse it into an object. <p>In order for an exact match to occur it the types must be compatible and the parameters must be a subset.</p> </dd> 
<dt>&quot;type_matches ( $media_type | $media_type_string )&quot;</dt> 
<dd>This will determine type compatibility, properly handling the &quot;*&quot; types and major and minor elements of the type.</dd> 
<dt>&quot;params_match ( $parameters )&quot;</dt> 
<dd>This determines if the $parameters are a subset of the invocants parameters.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
