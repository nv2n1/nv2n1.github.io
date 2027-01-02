---
title: "Color::Library(3)"
name: "color-library"
section: "3"
letter: "c"
url: "/docs/linux/man/3-color-library/"
description: "Color::Library – An easy-to-use and comprehensive named-color library"
---

<p>Color::Library – An easy-to-use and comprehensive named-color library</p> <h2>VERSION</h2>
<p>version 0.021</p> <h2>SYNOPSIS</h2>
<pre><code>    use Color::Library;
    # Search for a sea blue color 
    my $seablue = Color::Library-&gt;color("seablue");
    # Search for a grey73 in the 'svg' and 'x11' dictionaries only
    my $grey73 = Color::Library-&gt;colour([qw/svg x11/] =&gt; "grey73");
    # Find a bunch of colors at the same time
    my ($red, $green, $blue) = Color::Library-&gt;colors(qw/red green blue/);
    # Fetch the named color "aliceblue" from the SVG dictionary
    my $color = Color::Library-&gt;SVG-&gt;color("aliceblue");
    # Prints out "aliceblue is #ff08ff"
    print $color-&gt;name, "is ", $color, "\n";
    # Get a list of names in the svg dictionary
    my @names = Color::Library-&gt;SVG-&gt;names;
    # Get a list of colors in the x11 dictionary
    my @colors = Color::Library-&gt;dictionary('x11')-&gt;colors;</code></pre><h2>DESCRIPTION</h2>
<p>Color::Library is an easy-to-use and comprehensive named-color dictionary. Currently provides coverage for www (svg, html, css) colors, x11 colors, and more.</p> <h2>DICTIONARIES</h2>
<p>The following dictionaries are available in this distribution:</p>

<pre>    Color::Library::Dictionary::SVG - Colors from the SVG specification
    Color::Library::Dictionary::X11 - Colors for the X11 Window System (rgb.txt)
    Color::Library::Dictionary::HTML - Colors from the HTML 4.0 specification
    Color::Library::Dictionary::IE - Colors recognized by Internet Explorer
    Color::Library::Dictionary::Mozilla - Colors recognized by Mozilla (ColorNames.txt)
    Color::Library::Dictionary::Netscape - Colors recognized by Netscape
    Color::Library::Dictionary::Windows - Colors from the Windows system palette
    Color::Library::Dictionary::VACCC - VisiBone Anglo-Centric Color Code
    Color::Library::Dictionary::NBS_ISCC - Centroids of the NBS/ISCC catalog
    Color::Library::Dictionary::NBS_ISCC::A - Dye Colors
    Color::Library::Dictionary::NBS_ISCC::B - Colour Terminology in Biology
    Color::Library::Dictionary::NBS_ISCC::F - Colors; (for) Ready-Mixed Paints
    Color::Library::Dictionary::NBS_ISCC::H - Horticultural Colour Charts
    Color::Library::Dictionary::NBS_ISCC::M - Dictionary of Color
    Color::Library::Dictionary::NBS_ISCC::P - Plochere Color System
    Color::Library::Dictionary::NBS_ISCC::R - Color Standards and Color Nomenclature
    Color::Library::Dictionary::NBS_ISCC::RC - Rock-Color Chart
    Color::Library::Dictionary::NBS_ISCC::S - Postage-Stamp Color Names
    Color::Library::Dictionary::NBS_ISCC::SC - Soil Color Charts
    Color::Library::Dictionary::NBS_ISCC::TC - Standard Color Card of America
</pre>
<p>You can see a list of colors in any of these by reading their perldoc. For example:</p>

<pre>    perldoc Color::Library::Dictionary::VACCC
</pre>
<p>If you have any suggestions for more color dictionaries to integrate, contact me.</p> <h2>METHODS</h2>
<dl> 
<dt>$dictionary = Color::Library-&gt;dictionary( &lt;dictionary_id&gt; )</dt> 
<dd>Returns a Color::Library::Dictionary object corresponding to &lt;dictionary_id&gt;</dd> 
<dt>@dictionaries = Color::Library-&gt;dictionaries</dt> 
 
<dt>@dictionaries = Color::Library-&gt;dictionaries( &lt;dictionary_id&gt;, &lt;dictionary_id&gt;, ... )</dt> 
 
<dt>$dictionaries = Color::Library-&gt;dictionaries( &lt;dictionary_id&gt;, &lt;dictionary_id&gt;, ... )</dt> 
<dd>In list context, returns a list of Color::Library::Dictionary objects (for each &lt;dictionary_id&gt; passed in <p>In scalar context, returns a hash of Color::Library::Dictionary objects mapping a dictionary id to a dictionary</p> <p>When called without arguments, the method will return all dictionaries</p> </dd> 
<dt>$color = Color::Library-&gt;color( &lt;query&gt; )</dt> 
<dd>Returns a Color::Library::Color object found via &lt;query&gt; <p>A query can be any of the following:</p> </dd>
</dl> <dl> 
<dt>color name</dt> 
<dd>A color name is like &quot;blue&quot; or &quot;bleached-almond&quot;</dd> 
<dt>color title</dt> 
<dd>A color title is like &quot;Dark Green-Teal&quot;</dd> 
<dt>color id</dt> 
<dd>A color id is in the form of &lt;dictionary_id&gt;:&lt;color_name&gt;, for example: &quot;x11:azure1&quot;</dd>
</dl> 
<dl> 
<dt>color( &lt;query&gt;, &lt;query&gt;, ... )</dt> 
<dd>In list context, returns a list of Color::Library::Color objects corresponding to each &lt;query&gt; <p>In scalar context, just returns the first &lt;query&gt;</p> </dd> 
<dt>color( &lt;dictionaries&gt;, &lt;query&gt;, ... )</dt> 
<dd>If an array reference is passed as the first argument, then this indicates that the array is a list of dictionary ids to search through (in order):  <pre>    # Search in the svg and x11 dictionaries for a match
    my $blue = Color::Library-&gt;color([qw/svg x11/], &quot;blue&quot;);
    
    # Will not find &quot;aquamarine1&quot; in the svg dictionary, so it will try the x11 dictionary
    my $aquamarine1 = Color::Library-&gt;color([qw/svg x11/], &quot;aquamarine1&quot;);
    </pre> </dd> 
<dt>$color = Color::Library-&gt;colors</dt> 
 
<dt>$color = Color::Library-&gt;colour</dt> 
 
<dt>$color = Color::Library-&gt;colours</dt> 
<dd>All are aliases for the above color method</dd>
</dl> <h2>ABOUT</h2>
<p>This package was inspired by Graphics::ColorNames, and covers much of the same ground. However, I found the Graphics::ColorNames interface difficult to use. I also wanted to list colors directly in the perldoc, which this package does.</p> <h2>SEE ALSO</h2>
<p>Graphics::ColorNames</p> <h2>AUTHOR</h2>
<p>Robert Krimen &lt;robertkrimen@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Robert Krimen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
