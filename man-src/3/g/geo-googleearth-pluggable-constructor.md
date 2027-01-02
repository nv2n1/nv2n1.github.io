---
title: "Geo::GoogleEarth::Pluggable::Constructor(3)"
name: "geo-googleearth-pluggable-constructor"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable-constructor/"
description: "Geo::GoogleEarth::Pluggable::Constructor – Geo::GoogleEarth::Pluggable Constructor package"
---

<p>Geo::GoogleEarth::Pluggable::Constructor – Geo::GoogleEarth::Pluggable Constructor package</p> <h2>SYNOPSIS</h2>
<pre><code>  use base qw{Geo::GoogleEarth::Pluggable::Constructor};</code></pre><h2>DESCRIPTION</h2>
<p>The is the constructor for all Geo::GoogleEarth::Pluggable packages.</p>  <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  my $document = Geo::GoogleEarth::Pluggable-&gt;new(key1=&gt;value1,
                                                  key2=&gt;[value=&gt;{opt1=&gt;val1}],
                                                  key3=&gt;{value=&gt;{opt2=&gt;val2}});
</pre> <h2>METHODS</h2> <h3>document</h3>
<p>Always returns the document object. Every object should know what document it is in.</p> <h2>BUGS</h2>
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
