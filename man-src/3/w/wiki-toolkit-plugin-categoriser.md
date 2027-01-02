---
title: "Wiki::Toolkit::Plugin::Categoriser(3)"
name: "wiki-toolkit-plugin-categoriser"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-plugin-categoriser/"
description: "Wiki::Toolkit::Plugin::Categoriser – Category management for Wiki::Toolkit."
---

<p>Wiki::Toolkit::Plugin::Categoriser – Category management for Wiki::Toolkit.</p> <h2>DESCRIPTION</h2>
<p>Uses node metadata to build a model of how nodes are related to each other in terms of categories.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Wiki::Toolkit;
  use Wiki::Toolkit::Plugin::Categoriser;
  my $wiki = Wiki::Toolkit-&gt;new( ... );
  $wiki-&gt;write_node( "Red Lion", "nice beer", $checksum,
                     { category =&gt; [ "Pubs", "Pub Food" ] }
                   ) or die "Can't write node";
  $wiki-&gt;write_node( "Holborn Station", "busy at peak times", $checksum,
                     { category =&gt; "Tube Station" }
                   ) or die "Can't write node";
  my $categoriser = Wiki::Toolkit::Plugin::Categoriser-&gt;new;
  $wiki-&gt;register_plugin( plugin =&gt; $categoriser );
  my $isa_pub = $categoriser-&gt;in_category( category =&gt; "Pubs",
                                           node     =&gt; "Red Lion" );
  my @categories = $categoriser-&gt;categories( node =&gt; "Holborn Station" );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $categoriser = Wiki::Toolkit::Plugin::Categoriser-&gt;new;
  $wiki-&gt;register_plugin( plugin =&gt; $categoriser );
    </pre> </dd> 
<dt><b>in_category</b></dt> 
<dd> <pre>  my $isa_pub = $categoriser-&gt;in_category( category =&gt; &quot;Pubs&quot;,
                                           node     =&gt; &quot;Red Lion&quot; );
    </pre> <p>Returns true if the node is in the category, and false otherwise. Note that this is <b>case-insensitive</b>, so &quot;Pubs&quot; is the same category as &quot;pubs&quot;. I might do something to make it plural-insensitive at some point too.</p> </dd> 
<dt><b>subcategories</b></dt> 
<dd> <pre>  $wiki-&gt;write_node( &quot;Category Pub Food&quot;, &quot;mmm food&quot;, $checksum,
                     { category =&gt; [ &quot;Pubs&quot;, &quot;Food&quot;, &quot;Category&quot; ] }
                   ) or die &quot;Can't write node&quot;;
  my @subcats = $categoriser-&gt;subcategories( category =&gt; &quot;Pubs&quot; );
  # will return ( &quot;Pub Food&quot; )
  # Or if you prefer CamelCase node names:
  $wiki-&gt;write_node( &quot;CategoryPubFood&quot;, &quot;mmm food&quot;, $checksum,
                     { category =&gt; [ &quot;Pubs&quot;, &quot;Food&quot;, &quot;Category&quot; ] }
                   ) or die &quot;Can't write node&quot;;
  my @subcats = $categoriser-&gt;subcategories( category =&gt; &quot;Pubs&quot; );
  # will return ( &quot;PubFood&quot; )
    </pre> <p>To add a subcategory &quot;Foo&quot; to a given category &quot;Bar&quot;, write a node called any one of &quot;Foo&quot;, &quot;Category Foo&quot;, or &quot;CategoryFoo&quot; with metadata indicating that it's in categories &quot;Bar&quot; and &quot;Category&quot;.</p> <p>Yes, this pays specific attention to the Wiki convention of defining categories by prefacing the category name with &quot;Category&quot; and creating a node by that name. If different behaviour is required we should probably implement it using an optional argument in the constructor.</p> </dd> 
<dt><b>categories</b></dt> 
<dd> <pre>  my @cats = $categoriser-&gt;categories( node =&gt; &quot;Holborn Station&quot; );
    </pre> <p>Returns an array of category names in no particular order.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Wiki::Toolkit</li> <li>Wiki::Toolkit::Plugin</li>
</ul> <h2>AUTHOR</h2>
<p>Kake Pugh (kake@earth.li). The Wiki::Toolkit team (http://www.wiki-toolkit.org/)</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2003-4 Kake Pugh.  All Rights Reserved.
     Copyright (C) 2006-2009 the Wiki::Toolkit team. All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
