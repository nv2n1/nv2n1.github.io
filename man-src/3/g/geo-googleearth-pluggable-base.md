---
title: "Geo::GoogleEarth::Pluggable::Base(3)"
name: "geo-googleearth-pluggable-base"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable-base/"
description: "Geo::GoogleEarth::Pluggable::Base – Geo::GoogleEarth::Pluggable Base package"
---

<p>Geo::GoogleEarth::Pluggable::Base – Geo::GoogleEarth::Pluggable Base package</p> <h2>SYNOPSIS</h2>
<pre><code>  use base qw{Geo::GoogleEarth::Pluggable::Base};</code></pre><h2>DESCRIPTION</h2>
<p>The is the base of all Geo::GoogleEarth::Pluggable packages.</p>  <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  my $document = Geo::GoogleEarth::Pluggable-&gt;new(key1=&gt;value1,
                                                  key2=&gt;[value=&gt;{opt1=&gt;val1}],
                                                  key3=&gt;{value=&gt;{opt2=&gt;val2}});
</pre> <h2>METHODS</h2> <h3>name</h3>
<p>Sets or returns the name property.</p>

<pre>  my $name=$folder-&gt;name;
  $placemark-&gt;name(&quot;New Name&quot;);
  $document-&gt;name(&quot;New Name&quot;);
</pre> <h3>description</h3>
<p>Sets or returns the description property.</p>

<pre>  my $description=$folder-&gt;description;
  $placemark-&gt;description(&quot;New Description&quot;);
  $document-&gt;description(&quot;New Description&quot;);
</pre> <h3>Snippet</h3>
<p>Returns the Snippet used in the Snippet XML element or a Placemark. The default Snippet from Google Earth is to use the first line of the description however this package defaults to a zero line Snippet.</p>
<p>Snippet is rendered with maxLines as the length of the array ref and the content joined with new lines.</p>
<p>Typical use</p>

<pre>  $document-&gt;Point(Snippet=&gt;&quot;Line 1&quot;);
  $document-&gt;Point(Snippet=&gt;[&quot;Line 1&quot;, &quot;Line 2&quot;]);
</pre>
<p>Extended used</p>

<pre>  my $snippet=$placemark-&gt;Snippet;                     #[] always array reference
  $placemark-&gt;Snippet([]);                             #default
  $placemark-&gt;Snippet([&quot;line 1&quot;, &quot;line 2&quot;, &quot;line 3&quot;]); 
  $placemark-&gt;Snippet(&quot;My Snippet Text&quot;);              #folded into array reference.
  $placemark-&gt;Snippet(&quot;line 1&quot;, &quot;line 2&quot;, &quot;line 3&quot;);   #folded into array reference
</pre> <h3>lookat</h3>
<p>Sets or returns a Geo::GoogleEarth::Pluggable::LookAt object</p> <h2>BUGS</h2>
<p>Please log on RT and send to the geo-perl email list.</p> <h2>SUPPORT</h2>
<p>DavisNetworks.com supports all Perl applications including this package.</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis (mrdvt92)
  CPAN ID: MRDVT
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Geo::GoogleEarth::Pluggable creates a GoogleEarth Document.</p>
