---
title: "Geo::GoogleEarth::Pluggable::StyleMap(3)"
name: "geo-googleearth-pluggable-stylemap"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable-stylemap/"
description: "Geo::GoogleEarth::Pluggable::StyleMap – Geo::GoogleEarth::Pluggable StyleMap Object"
---

<p>Geo::GoogleEarth::Pluggable::StyleMap – Geo::GoogleEarth::Pluggable StyleMap Object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::GoogleEarth::Pluggable;
  my $document=Geo::GoogleEarth::Pluggable-&gt;new;
  my $style=$document-&gt;StyleMap(%data);
  print $document-&gt;render;</code></pre><h2>DESCRIPTION</h2>
<p>Geo::GoogleEarth::Pluggable::StyleMap is a Geo::GoogleEarth::Pluggable::Base with a few other methods.</p> <h2>USAGE</h2>
<pre>  my $style=$document-&gt;StyleMap(
                                normal    =&gt; $style1,
                                highlight =&gt; $style2,
                               );
</pre> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  my $style=$document-&gt;StyleMap;
</pre> <h2>METHODS</h2> <h3>type</h3>
<p>Returns the object type.</p>

<pre>  my $type=$style-&gt;type;
</pre> <h3>node</h3>
<p>Generates XML that looks like this.</p>

<pre>  &lt;StyleMap id=&quot;StyleMap-perl-69&quot;&gt;
    &lt;Pair&gt;
      &lt;key&gt;normal&lt;/key&gt;
      &lt;styleUrl&gt;#Style-perl-19&lt;/styleUrl&gt;
    &lt;/Pair&gt;
    &lt;Pair&gt;
      &lt;key&gt;highlight&lt;/key&gt;
      &lt;styleUrl&gt;#Style-perl-11&lt;/styleUrl&gt;
    &lt;/Pair&gt;
  &lt;/StyleMap&gt;
</pre> <h2>BUGS</h2>
<p>Please log on RT and send to the geo-perl email list.</p> <h2>SUPPORT</h2>
<p>Try geo-perl email list.</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis (mrdvt92)
  CPAN ID: MRDVT
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Geo::GoogleEarth::Pluggable, XML::LibXML::LazyBuilder, Scalar::Util</p>
