---
title: "Graphics::Primitive::Driver::Cairo(3)"
name: "graphics-primitive-driver-cairo"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-driver-cairo/"
description: "Graphics::Primitive::Driver::Cairo – Cairo backend for Graphics::Primitive"
---

<p>Graphics::Primitive::Driver::Cairo – Cairo backend for Graphics::Primitive</p> <h2>VERSION</h2>
<p>version 0.47</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graphics::Primitive::Component;
    use Graphics::Primitive::Driver::Cairo;
    my $driver = Graphics::Primitive::Driver::Cairo-&gt;new;
    my $container = Graphics::Primitive::Container-&gt;new(
        width =&gt; 800,
        height =&gt; 600
    );
    my $black = Graphics::Primitive::Color-&gt;new(red =&gt; 0, green =&gt; 0, blue =&gt; 0);
    $container-&gt;border-&gt;width(1);
    $container-&gt;border-&gt;color($black);
    $container-&gt;padding(
        Graphics::Primitive::Insets-&gt;new(top =&gt; 5, bottom =&gt; 5, left =&gt; 5, right =&gt; 5)
    );
    my $comp = Graphics::Primitive::Component-&gt;new;
    $comp-&gt;background_color($black);
    $container-&gt;add_component($comp, 'c');
    my $lm = Layout::Manager::Compass-&gt;new;
    $lm-&gt;do_layout($container);
    my $driver = Graphics::Primitive::Driver::Cairo-&gt;new(
        format =&gt; 'PDF'
    );
    $driver-&gt;draw($container);
    $driver-&gt;write('/Users/gphat/foo.pdf');</code></pre><h2>DESCRIPTION</h2>
<p>This module draws Graphics::Primitive objects using Cairo.</p> <h2>IMPLEMENTATION DETAILS</h2>
<dl> 
<dt><b>Borders</b></dt> 
<dd>Borders are drawn clockwise starting with the top one. Since cairo can't do line-joins on different colored lines, each border overlaps those before it. This is not the way I'd like it to work, but i'm opting to fix this later. Consider yourself warned.</dd>
</dl> <h2>ATTRIBUTES</h2> <h3>antialias_mode</h3>
<p>Set/Get the antialias mode of this driver. Options are default, none, gray and subpixel.</p> <h3>cairo</h3>
<p>This driver's Cairo::Context object</p> <h3>format</h3>
<p>Get the format for this driver.</p> <h3>surface</h3>
<p>Get/Set the surface on which this driver is operating.</p> <h2>METHODS</h2> <h3>data</h3>
<p>Get the data in a scalar for this driver.</p> <h3>write ($file)</h3>
<p>Write this driver's data to the specified file.</p> <h3>get_text_bounding_box ($font, $text, $angle)</h3>
<p>Returns two Rectangles that encloses the supplied text. The origin's x and y maybe negative, meaning that the glyphs in the text extending left of x or above y.</p>
<p>The first rectangle is the bounding box required for a container that wants to contain the text. The second box is only useful if an optional angle is provided. This second rectangle is the bounding box of the un-rotated text that allows for a controlled rotation. If no angle is supplied then the two rectangles are actually the same object.</p>
<p>If the optional angle is supplied the text will be rotated by the supplied amount in radians.</p> <h3>get_textbox_layout ($tb)</h3>
<p>Returns a Graphics::Primitive::Driver::TextLayout for the supplied textbox.</p> <h3>reset</h3>
<p>Reset the driver.</p> <h3>draw</h3>
<p>Draws the specified component. Container's components are drawn recursively.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Danny Luna</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cold Hard Code, LLC.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
