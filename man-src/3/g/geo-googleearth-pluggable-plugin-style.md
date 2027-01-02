---
title: "Geo::GoogleEarth::Pluggable::Plugin::Style(3)"
name: "geo-googleearth-pluggable-plugin-style"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable-plugin-style/"
description: "Geo::GoogleEarth::Pluggable::Plugin::Style – Geo::GoogleEarth::Pluggable Style Plugin Methods"
---

<p>Geo::GoogleEarth::Pluggable::Plugin::Style – Geo::GoogleEarth::Pluggable Style Plugin Methods</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::GoogleEarth::Pluggable;
  my $document=Geo::GoogleEarth::Pluggable-&gt;new;     #ISA L&lt;Geo::GoogleEarth::Pluggable&gt;
  my $style=$document-&gt;IconStyle(color=&gt;{red=&gt;255}); #ISA L&lt;Geo::GoogleEarth::Pluggable::Style&gt;
  my $point=$document-&gt;Point(style=&gt;$style);         #ISA L&lt;Geo::GoogleEarth::Pluggable::Contrib::Point&gt;
  print $document-&gt;render;</code></pre><h2>METHODS</h2>
<p>Methods in this package are AUTOLOADed into the Geo::GoogleEarth::Pluggable::Folder namespace at runtime.</p> <h3>Style</h3>
<p>Constructs a new Style object and appends it to the document object. Returns the Style object reference.</p>

<pre>  my $style=$folder-&gt;Style(
                           id =&gt; $id, #default is good
                           IconStyle  =&gt; {},
                           LineStyle  =&gt; {},
                           PolyStyle  =&gt; {},
                           LabelStyle =&gt; {},
                           ListStyle  =&gt; {},
                          );
  my $style=$folder-&gt;Style(
                           IconStyle  =&gt; $style1, #extracts IconStyle from $style1
                           LineStyle  =&gt; $style2, #extracts LineStyle from $style2
                           PolyStyle  =&gt; $style3, #extracts PolyStyle from $style3
                          );
</pre> <h3>StyleMap</h3>
<p>Constructs a new StyleMap object and appends it to the document object. Returns the StyleMap object reference.</p>

<pre>  my $stylemap=$document-&gt;StyleMap(
                            normal    =&gt; $style1,
                            highlight =&gt; $style2,
                          );
</pre> <h3>IconStyle</h3>
<pre>  my $style=$folder-&gt;IconStyle(
                               color =&gt; $color,
                               scale =&gt; $scale,
                               href  =&gt; $url,
                              );
</pre> <h3>LineStyle</h3>
<pre>  my $color={red=&gt;255, green=&gt;255, blue=&gt;255, alpha=&gt;255};
  my $style=$folder-&gt;LineStyle(color=&gt;$color);
</pre> <h3>PolyStyle</h3>
<pre>  my $color={red=&gt;255, green=&gt;255, blue=&gt;255, alpha=&gt;255};
  my $style=$folder-&gt;PolyStyle(color=&gt;$color);
</pre> <h3>LabelStyle</h3>
<pre>  my $style=$folder-&gt;LabelStyle(
                                color =&gt; $color,
                                scale =&gt; $scale,
                               );
</pre> <h3>ListStyle</h3>
<pre>  my $style=$folder-&gt;ListStyle(
                               href =&gt; $url,
                              );
</pre> <h2>TODO</h2>
<p>Need to determine what methods should be in the Folder package and what should be on the Plugin/Style package and why.</p> <h2>BUGS</h2>
<p>Please log on RT and send to the geo-perl email list.</p> <h2>LIMITATIONS</h2>
<p>This will construct 100 identical style objects</p>

<pre>  foreach (1 .. 100) {
    $document-&gt;Point(style=&gt;$document-&gt;IconStyle(color=&gt;{red=&gt;255}));
  }
</pre>
<p>Do this instead</p>

<pre>  my $style=$document-&gt;IconStyle(color=&gt;{red=&gt;255});
  foreach (1 .. 100) {
    $document-&gt;Point(style=&gt;$style);
  }
</pre> <h2>SUPPORT</h2>
<p>Try geo-perl email list.</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis (mrdvt92)
  CPAN ID: MRDVT
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Geo::GoogleEarth::Pluggable creates a GoogleEarth Document.</p>
