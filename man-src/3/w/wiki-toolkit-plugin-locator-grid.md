---
title: "Wiki::Toolkit::Plugin::Locator::Grid(3)"
name: "wiki-toolkit-plugin-locator-grid"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-plugin-locator-grid/"
description: "Wiki::Toolkit::Plugin::Locator::Grid – A Wiki::Toolkit plugin to manage co-ordinate data."
---

<p>Wiki::Toolkit::Plugin::Locator::Grid – A Wiki::Toolkit plugin to manage co-ordinate data.</p> <h2>DESCRIPTION</h2>
<p>Access to and calculations using co-ordinate metadata supplied to a Wiki::Toolkit wiki when writing a node.</p>
<p><b>Note:</b> This is <i>read-only</i> access. If you want to write to a node's metadata, you need to do it using the &quot;write_node&quot; method of Wiki::Toolkit.</p>
<p>We assume that the points are located on a flat, square grid with unit squares of side 1 metre.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Wiki::Toolkit;
  use Wiki::Toolkit::Plugin::Locator::Grid;
  my $wiki = Wiki::Toolkit-&gt;new( ... );
  my $locator = Wiki::Toolkit::Plugin::Locator::Grid-&gt;new;
  $wiki-&gt;register_plugin( plugin =&gt; $locator );
  $wiki-&gt;write_node( "Jerusalem Tavern", "A good pub", $checksum,
                     { x =&gt; 531674, y =&gt; 181950 } ) or die "argh";
  # Just retrieve the co-ordinates.
  my ( $x, $y ) = $locator-&gt;coordinates( node =&gt; "Jerusalem Tavern" );
  # Find the straight-line distance between two nodes, in metres.
  my $distance = $locator-&gt;distance( from_node =&gt; "Jerusalem Tavern",
                                     to_node   =&gt; "Calthorpe Arms" );
  # Find all the things within 200 metres of a given place.
  my @others = $locator-&gt;find_within_distance( node   =&gt; "Albion",
                                               metres =&gt; 200 );
  # Maybe our wiki calls the x and y co-ordinates something else.
  my $locator = Wiki::Toolkit::Plugin::Locator::Grid-&gt;new(
                                                       x =&gt; "os_x",
                                                       y =&gt; "os_y",
                                                     );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  # By default we assume that x and y co-ordinates are stored in
  # metadata called &quot;x&quot; and &quot;y&quot;.
  my $locator = Wiki::Toolkit::Plugin::Locator::Grid-&gt;new;
  # But maybe our wiki calls the x and y co-ordinates something else.
  my $locator = Wiki::Toolkit::Plugin::Locator::Grid-&gt;new(
                                                       x =&gt; &quot;os_x&quot;,
                                                       y =&gt; &quot;os_y&quot;,
                                                     );
    </pre> </dd> 
<dt><b>x_field</b></dt> 
<dd> <pre>  my $x_field = $locator-&gt;x_field;
    </pre> <p>An accessor, returns the name of the metadata field used to store the x-coordinate.</p> </dd> 
<dt><b>y_field</b></dt> 
<dd> <pre>  my $y_field = $locator-&gt;y_field;
    </pre> <p>An accessor, returns the name of the metadata field used to store the y-coordinate.</p> </dd> 
<dt><b>coordinates</b></dt> 
<dd> <pre>  my ($x, $y) = $locator-&gt;coordinates( node =&gt; &quot;Jerusalem Tavern&quot; );
    </pre> <p>Returns the x and y co-ordinates stored as metadata last time the node was written.</p> </dd> 
<dt><b>distance</b></dt> 
<dd> <pre>  # Find the straight-line distance between two nodes, in metres.
  my $distance = $locator-&gt;distance( from_node =&gt; &quot;Jerusalem Tavern&quot;,
                                     to_node   =&gt; &quot;Calthorpe Arms&quot; );
  # Or in kilometres, and between a node and a point.
  my $distance = $locator-&gt;distance( from_x  =&gt; 531467,
                                     from_y  =&gt; 183246,
                                     to_node =&gt; &quot;Duke of Cambridge&quot;,
                                     unit    =&gt; &quot;kilometres&quot; );
    </pre> <p>Defaults to metres if &quot;unit&quot; is not supplied or is not recognised. Recognised units at the moment: &quot;metres&quot;, &quot;kilometres&quot;.</p> <p>Returns &quot;undef&quot; if one of the endpoints does not exist, or does not have both co-ordinates defined. The &quot;node&quot; specification of an endpoint overrides the x/y co-ords if both specified (but don't do that).</p> <p><b>Note:</b> Works to the nearest metre. Well, actually, calls &quot;int&quot; and rounds down, but if anyone cares about that they can send a patch.</p> </dd> 
<dt><b>find_within_distance</b></dt> 
<dd> <pre>  # Find all the things within 200 metres of a given place.
  my @others = $locator-&gt;find_within_distance( node   =&gt; &quot;Albion&quot;,
                                               metres =&gt; 200 );
  # Or within 200 metres of a given location.
  my @things = $locator-&gt;find_within_distance( x      =&gt; 530774,
                                               y      =&gt; 182260,
                                               metres =&gt; 200 );
    </pre> <p>Units currently understood: &quot;metres&quot;, &quot;kilometres&quot;. If both &quot;node&quot; and &quot;x&quot;/&quot;y&quot; are supplied then &quot;node&quot; takes precedence. Croaks if insufficient start point data supplied.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Wiki::Toolkit</li> <li>OpenGuides - an application that uses this plugin.</li>
</ul> <h2>AUTHOR</h2>
<p>Kake Pugh (kake@earth.li). The Wiki::Toolkit team (http://www.wiki-toolkit.org/)</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2004 Kake L Pugh.  All Rights Reserved.
     Copyright (C) 2006 the Wiki::Toolkit Team. All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CREDITS</h2>
<p>This module is based heavily on (and is the replacement for) Wiki::Toolkit::Plugin::Locator::UK.</p>
<p>The following thanks are due to people who helped with Wiki::Toolkit::Plugin::Locator::UK: Nicholas Clark found a very silly bug in a pre-release version, oops :) Stephen White got me thinking in the right way to implement &quot;find_within_distance&quot;. Marcel Gruenauer helped me make &quot;find_within_distance&quot; work properly with postgres.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 269:</dt> 
<dd>You forgot a '=back' before '=head1'</dd>
</dl>
