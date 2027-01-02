---
title: "Graphics::Toolkit::Color::Name::Scheme(3)"
name: "graphics-toolkit-color-name-scheme"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-toolkit-color-name-scheme/"
description: "Graphics::Toolkit::Color::Name::Scheme – a name space for color names"
---

<p>Graphics::Toolkit::Color::Name::Scheme – a name space for color names</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graphics::Toolkit::Color::Name::Scheme;
    my $scheme = Graphics::Toolkit::Color::Name::Scheme-&gt;new();
    $scheme-&gt;add_color( $_-&gt;{'name'}, $_-&gt;{'rgb_values'} ) for @colors;
    say for $scheme-&gt;all_names();
    my $values = $scheme-&gt;values_from_name( 'blue' );          # tuple = 3 element ARRAY
    my $names = $scheme-&gt;names_from_values( $values );         # tuple -&gt; ARRAY of names
    my ($names, $distance) = $scheme-&gt;closest_name( $values ); # tuple -&gt; \@names, $distance</code></pre><h2>DESCRIPTION</h2>
<p>This module is mainly for internal usage to model name spaces for HTML, SVG, Pantone ... colors. You may Use it to create your own set color names or to give color name constante slightly different values.</p> <h2>ROUTINES</h2> <h3>new</h3>
<p>Needs no arguments.</p> <h3>sub add_color</h3>
<p>takes two positional arguments, a color name a n ARRAY with three RGB values in range of 0 .. 255.</p> <h3>all_names</h3>
<p>List of all names held by the scheme.</p> <h3>is_name_taken</h3>
<p>Pseudo boolean tells you if given name is already held.</p> <h3>values_from_name</h3>
<p>Returns the value tuple associated with the name.</p> <h3>names_from_values</h3>
<p>Returns ARRAY ref with all names associated with these RGB values or an empty string if none.</p> <h3>closest_names</h3>
<p>Returns ARRAY ref with all names associated with RGB values from this scheme that are the closest. Second return value is the distance between these closest names and the given value tuple (irst and only parameter).</p> <h2>SEE ALSO</h2>
<p>Color::Library</p>
<p>Graphics::ColorNamesLite::All</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2025 Herbert Breunung.</p>
<p>This program is free software; you can redistribute it and/or modify it under same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Herbert Breunung, &lt;lichtkind@cpan.org&gt;</p>
