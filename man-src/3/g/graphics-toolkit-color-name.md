---
title: "Graphics::Toolkit::Color::Name(3)"
name: "graphics-toolkit-color-name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-toolkit-color-name/"
description: "Graphics::Toolkit::Color::Name – translate color names to values and vice versa"
---

<p>Graphics::Toolkit::Color::Name – translate color names to values and vice versa</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graphics::Toolkit::Color::Name;
    my @names = Graphics::Toolkit::Color::Name::all('HTML', 'default');
    my $values = Graphics::Toolkit::Color::Name::get_values('green');
    my $values = Graphics::Toolkit::Color::Name::get_values('green', [qw/SVG X/]);
    my $name = Graphics::Toolkit::Color::Name::from_values([0, 128, 0]);
    my $name = Graphics::Toolkit::Color::Name::from_values([0, 128, 0], 'HTML');
    my ($name, $distance) = Graphics::Toolkit::Color::Name::closest_from_values(
                                [0, 128, 0], [qw/CSS Pantone/], 'all');
    Graphics::Toolkit::Color::Name::add_scheme( $scheme, 'custom' );</code></pre><h2>DESCRIPTION</h2>
<p>This module autoloads and holds a set of color schemes, where color names with associated RGB values are stored (color name spaces). There is a default scheme and additional ones, fed Graphics::ColorNames::* Modules. which have to be installed separately. For your convenance I created Bundle::Graphics::ColorNames to install them all at once, which all also frees you from the search which module provides which space (some provide several).</p>
<p>This module also provides methods that search in those schemes. Wherever a method accepts a color scheme name, it will default to the default name space, but also accepts an ARRAY with several scheme names.</p> <h2>SCHEMES</h2>
<p>Acceptable scheme names are currently: <i>Crayola</i>, <i>CSS</i>, <i>EmergyC</i>, <i>GrayScale</i>, <i>HTML</i>, <i>IE</i>, <i>Mozilla</i>, <i>Netscape</i>, <i>Pantone</i>, <i>PantoneReport</i>, <i>SVG</i>, <i>VACCC</i>, <i>Werner</i>, <i>Windows</i>, <i>WWW</i> or <i>X</i> (X11).</p> <h2>ROUTINES</h2> <h3>all</h3>
<p>Returns a list of color names constants of the default schema. All arguments are interpreted as scheme names. If provided, the method hows only the names from these schemes.</p> <h3>get_values</h3>
<p>.. accepts two arguments. The first one is required and is a color name. The result will be the RGB value tuple (ARRAY) of this color.</p>
<p>Optionally you may provide a second argument, which is a color scheme name - if none is provided, the default scheme is used. Please note this is the only routine in this lib where you can provide only one scheme.</p> <h3>from_values</h3>
<p>This method works the other way around as the previous one. It takes am RGB value tuple and returns a color name if possible. If no stored color has the exact same values, an empty string is the result.</p>
<p>The search is limited to the default color scheme, unless a name of another scheme or several of them in an ARRAY are provided as second argument.</p>
<p>If the provided values belong to several color names only the first one is returned, which is in many cases the most popular. If you provide the third positional argument with a positive pseudo boolean, you will get all found color names.</p> <h3>closest_from_values</h3>
<p>this method gets the same parameter and works almost the same way, as the previous method. The big difference: the search is not for an exact match but the closest one (Euclidean distance). This way you are guaranteed to get one or several names in return. These names have to be delivered inside a ARRAY ref, because there is a second return value, the distance between the provided values and the found color</p> <h2>SEE ALSO</h2>
<p>Color::Library</p>
<p>Graphics::ColorNamesLite::All</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2025 Herbert Breunung.</p>
<p>This program is free software; you can redistribute it and/or modify it under same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Herbert Breunung, &lt;lichtkind@cpan.org&gt;</p>
