---
title: "Color::Palette(3)"
name: "color-palette"
section: "3"
letter: "c"
url: "/docs/linux/man/3-color-palette/"
description: "Color::Palette – a set of named colors"
---

<p>Color::Palette – a set of named colors</p> <h2>VERSION</h2>
<p>version 0.100004</p> <h2>DESCRIPTION</h2>
<p>The libraries in the Color-Palette distribution are meant to make it easy to build sets of named colors, and to write applications that can define and validate the color names they required.</p>
<p>For example, a color palette might contain the following data:</p>

<pre>  highlights =&gt; #f0f000
  background =&gt; #333
  sidebarBackground =&gt; #88d
  sidebarText       =&gt; 'highlights'
  sidebarBoder      =&gt; 'sidebarText'
</pre>
<p>Colors can be defined by a color specifier (a Graphics::Color object, a CSS-style hex triple, or an arrayref of RGB values) or by a name of another color that appears in the palette. If colors are defined in terms of another color that doesn't exist, an exception will be raised.</p>
<p>Applications that wish to use color palettes can provide schemas that define the names they expect to be present in a palette. These schemas are Color::Palette::Schema objects.</p>
<p>A palette can be checked against a schema with the schema's &quot;check&quot; method, or may be reduced to the minimal set of colors needed to satisfy the schema with the palette's &quot;optimized_for&quot; method.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>colors</h3>
<p>This attribute is a hashref. Keys are color names and values are either Color objects or names of other colors. To get at the color object for a name consult the &quot;color&quot; method.</p> <h2>METHODS</h2> <h3>color</h3>
<pre>  my $color_obj = $palette-&gt;color('extremeHighlight');
</pre>
<p>This method will return the Color object to be used for the given name.</p> <h3>color_names</h3>
<pre>  my @names = $palette-&gt;color_names;
</pre>
<p>This method returns a list of all color names the object knows about.</p> <h3>as_css_hash</h3>
<pre>  my $triple_for = $palette-&gt;as_css_hash
</pre>
<p>This method returns a hashref. Every color name known to the palette has an entry, and the value is the CSS-safe hex string for the resolved color. For example, the output for the color scheme in the &quot;DESCRIPTION&quot; section would be:</p>

<pre>  {
    highlights =&gt; '#f0f000',
    background =&gt; '#333333',
    sidebarBackground =&gt; #8888dd',
    sidebarText       =&gt; #f0f000',
    sidebarBoder      =&gt; #f0f000',
  }
</pre> <h3>as_strict_css_hash</h3>
<pre>  my $hashref = $palette-&gt;as_strict_css_hash;
</pre>
<p>This method behaves just like &quot;as_css_hash&quot;, but the returned hashref is tied so that trying to read values for keys that do not exist is fatal. The hash may also become read-only in the future.</p> <h3>optimized_for</h3>
<pre>  my $optimized_palette = $palette-&gt;optimized_for($schema);
</pre>
<p>This method returns a new palette containing only the colors needed to fulfill the requirements of the given schema. This is useful for reducing a large palette to the small set that must be embedded in a document.</p>
<p>&quot;optimize_for&quot; redispatches to this method for historical reasons.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
