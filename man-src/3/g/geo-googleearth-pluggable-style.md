---
title: "Geo::GoogleEarth::Pluggable::Style(3)"
name: "geo-googleearth-pluggable-style"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable-style/"
description: "Geo::GoogleEarth::Pluggable::Style – Geo::GoogleEarth::Pluggable Style Object"
---

<p>Geo::GoogleEarth::Pluggable::Style – Geo::GoogleEarth::Pluggable Style Object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::GoogleEarth::Pluggable;
  my $document=Geo::GoogleEarth::Pluggable-&gt;new();
  my $style=$document-&gt;Style();</code></pre><h2>DESCRIPTION</h2>
<p>Geo::GoogleEarth::Pluggable::Style is a Geo::GoogleEarth::Pluggable::Base with a few other methods.</p> <h2>USAGE</h2>
<pre>  my $style=$document-&gt;Style(id=&gt;&quot;Style_Internal_HREF&quot;,
                             iconHref=&gt;&quot;http://.../path/image.png&quot;);
</pre> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  my $style=$document-&gt;Style(id=&gt;&quot;Style_Internal_HREF&quot;,
                             iconHref=&gt;&quot;http://.../path/image.png&quot;);
</pre> <h2>METHODS</h2> <h3>type</h3>
<p>Returns the object type.</p>

<pre>  my $type=$style-&gt;type;
</pre> <h3>node</h3> <h3>color</h3>
<p>Returns a color code for use in the XML structure given many different inputs.</p>

<pre>  my $color=$style-&gt;color(&quot;FFFFFFFF&quot;); #AABBGGRR in hex
  my $color=$style-&gt;color({color=&quot;FFFFFFFF&quot;});
  my $color=$style-&gt;color({red=&gt;255, green=&gt;255, blue=&gt;255, alpha=&gt;255});
  my $color=$style-&gt;color({rgb=&gt;[255,255,255], alpha=&gt;255});
  my $color=$style-&gt;color({abgr=&gt;[255,255,255,255]});
 #my $color=$style-&gt;color({name=&gt;&quot;blue&quot;, alpha=&gt;255});  #TODO with ColorNames
</pre>
<p>Note: alpha can be 0-255 or &quot;0%&quot;-&quot;100%&quot;</p> <h2>BUGS</h2>
<p>Please log on RT and send to the geo-perl email list.</p> <h2>SUPPORT</h2>
<p>Try geo-perl email list.</p> <h2>AUTHOR</h2>
<pre>    Michael R. Davis (mrdvt92)
    CPAN ID: MRDVT
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>        The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Geo::GoogleEarth::Pluggable creates a GoogleEarth Document.</p>
