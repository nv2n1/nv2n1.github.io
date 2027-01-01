---
title: "GooCanvas2(3)"
name: "goocanvas2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-goocanvas2/"
description: "GooCanvas2 – Perl binding for GooCanvas2 widget using Glib::Object::Introspection"
---

<p>GooCanvas2 – Perl binding for GooCanvas2 widget using Glib::Object::Introspection</p> <h2>SYNOPSIS</h2>
<pre><code>        #!/usr/bin/perl -w
        use strict;
        use warnings;
        use Gtk3 -init;
        use GooCanvas2;
        
        my $window = Gtk3::Window-&gt;new();
        $window-&gt;set_default_size(640, 600);
        $window-&gt;signal_connect('destroy' =&gt; sub {Gtk3-&gt;main_quit()});
        my $scrolled_win = Gtk3::ScrolledWindow-&gt;new();
        $scrolled_win-&gt;set_shadow_type('in');
        my $canvas = GooCanvas2::Canvas-&gt;new();
        $canvas-&gt;set_size_request(600,450);
        $canvas-&gt;set_bounds(0,0,1000,1000);
        $scrolled_win-&gt;add($canvas);
        my $root = $canvas-&gt;get_root_item();
        # Add a few simple items
        my $rect_item = GooCanvas2::CanvasRect-&gt;new('parent' =&gt; $root,
                                                'x' =&gt; 100,
                                                'y' =&gt; 100,
                                                'width' =&gt; 300,
                                                'height' =&gt; 300,
                                                'line_width' =&gt; 10.0,
                                                'radius-x' =&gt; 20.0,
                                                'radius-y' =&gt; 10.0,
                                                'stroke-color' =&gt; 'yellow',
                                                'fill-color' =&gt; 'red');
        my $text_item = GooCanvas2::CanvasText-&gt;new('parent' =&gt; $root,
                                                'text' =&gt; 'Hello World',
                                                'x' =&gt; 300, 'y' =&gt; 300, 
                                                'width' =&gt; -1,
                                                'anchor' =&gt; 'center',
                                                'font' =&gt; 'Sans 24');
        $text_item-&gt;rotate(45, 300, 300);
        # Connect a signal handler for the rectangle item.
        $rect_item-&gt;signal_connect('button_press_event' =&gt; \&amp;on_rect_button_press);
        $window-&gt;add($scrolled_win);
        $window-&gt;show_all;
        # Pass control to the Gtk3 main event loop
        Gtk3-&gt;main();
        # This handles button presses in item views. 
        #We simply output a message to the console
        sub on_rect_button_press {
                my ($item, $target, $event) = @_;
                print "rect item received button press event \n";
                return 1;
        }</code></pre><h2>INSTALLATION</h2>
<p>You need to install the typelib file for GooCanvas-2.0. For example on Debian/Ubuntu it should be necessary to install the following package:</p>

<pre>        sudo apt-get install gir1.2-goocanvas-2.0
</pre>
<p>On Mageia for example you have to install:</p>

<pre>        urpmi lib64goocanvas-gir2.0
</pre> <h2>DESCRIPTION</h2>
<p>GooCanvas2 is a new canvas widget for use with Gtk3 that uses the Cairo 2d library for drawing. This is a simple and basic implementation of this wonderful Canvas widget.</p>
<p>For more information see &lt;https://wiki.gnome.org/action/show/Projects/GooCanvas&gt;</p>
<p>For instructions, how to use GooCanvas2, please study the API reference at &lt;https://developer.gnome.org/goocanvas/unstable/&gt; for now. A perl-specific documentation will perhaps come in later versions. But applying the C documentation should be no problem.</p> <h3>OBJECTS, ITEMS, MODELS</h3>
<p>The GooCanvas2 module provides the following objects, items and models. For more details see &lt;https://wiki.gnome.org/action/show/Projects/GooCanvas&gt;.</p>
<p><i>Core Objects</i></p>
<ul> <li>GooCanvas2::Canvas - the main canvas widget</li> <li>GooCanvas2::CanvasItem - the interface for canvas items</li> <li>GooCanvas2::CanvasItemModel - the interface for canvas item models.</li> <li>GooCanvas2::CanvasItemSimple - the base class for the standard canvas items.</li> <li>GooCanvas2::CanvasItemModelSimple - the base class for the standard canvas item models.</li> <li>GooCanvas2::CanvasStyle - support for cascading style properties for canvas items.</li>
</ul>
<p><i>Standard Canvas Items</i></p>
<ul> <li>GooCanvas2::CanvasGroup - a group of items.</li> <li>GooCanvas2::CanvasEllipse - an ellipse item.</li> <li>GooCanvas2::CanvasGrid - a grid item.</li> <li>GooCanvas2::CanvasImage - an image item.</li> <li>GooCanvas2::CanvasPath - a path item (a series of lines and curves).</li> <li>GooCanvas2::CanvasPolyline - a polyline item (a series of lines with optional arrows).</li> <li>GooCanvas2::CanvasRect - a rectangle item.</li> <li>GooCanvas2::CanvasText - a text item.</li> <li>GooCanvas2::CanvasWidget - an embedded widget item.</li> <li>GooCanvas2::CanvasTable - a table container to layout items.</li>
</ul>
<p><i>Standard Canvas Item Models</i></p>
<ul> <li>GooCanvas2::CanvasGroupModel - a model for a group of items.</li> <li>GooCanvas2::CanvasEllipseModel - a model for ellipse items.</li> <li>GooCanvas2::CanvasGridModel - a model for grid items.</li> <li>GooCanvas2::CanvasImageModel - a model for image items.</li> <li>GooCanvas2::CanvasPathModel - a model for path items (a series of lines and curves).</li> <li>GooCanvas2::CanvasPolylineModel - a model for polyline items (a series of lines with optional arrows).</li> <li>GooCanvas2::CanvasRectModel - a model for rectangle items.</li> <li>GooCanvas2::CanvasTextModel - a model for text items.</li> <li>GooCanvas2::CanvasTableModel - a model for a table container to layout items.</li>
</ul> <h3>Development status and informations</h3>
<p><i>Customizations and overrides</i></p>
<p>In order to make things more Perlish, GooCanvas2 customizes the API generated by Glib::Object::Introspection in a few spots:</p>
<dl> 
<dt>•</dt> 
<dd>The array ref normally returned by the following functions is flattened into a list:</dd>
</dl> <dl> 
<dt>GooCanvas2::Canvas::get_items_at</dt> 
 
<dt>GooCanvas2::Canvas::get_items_in_area</dt> 
 
<dt>GooCanvas2::CanvasItem::get_items_at</dt> 
 
<dt>GooCanvas2::CanvasItem::class_list_child_properties</dt> 
 
<dt>GooCanvas2::CanvasItemModell::class_list_child_properties</dt> 

</dl>  <h2>SEE ALSO</h2>
<ul> <li>GooCanvas Homepage at &lt;https://wiki.gnome.org/action/show/Projects/GooCanvas&gt;</li> <li>GooCanvas2 API Reference &lt;https://developer.gnome.org/goocanvas/unstable/&gt;</li> <li>Gtk3</li> <li>Glib::Object::Introspection</li>
</ul> <h2>AUTHOR</h2>
<p>Maximilian Lika, &lt;Maximilian-Lika@gmx.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2017 by Maximilian Lika</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.22.3 or, at your option, any later version of Perl 5 you may have available.</p>
