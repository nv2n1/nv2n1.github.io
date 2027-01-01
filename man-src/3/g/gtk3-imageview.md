---
title: "Gtk3::ImageView(3)"
name: "gtk3-imageview"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gtk3-imageview/"
description: "Gtk3::ImageView – Image viewer widget for Gtk3"
---

<p>Gtk3::ImageView – Image viewer widget for Gtk3</p> <h2>VERSION</h2>
<p>9</p> <h2>SYNOPSIS</h2>
<pre><code> use Gtk3::ImageView;
 Gtk3-&gt;init;
 $window = Gtk3::Window-&gt;new();
 $view = Gtk3::ImageView-&gt;new;
 $view-&gt;set_pixbuf($pixbuf, TRUE);
 $window-&gt;add($view);
 $window-&gt;show_all;</code></pre><h2>DESCRIPTION</h2>
<p>The Gtk3::ImageView widget allows the user to zoom, pan and select the specified image and provides hooks to allow additional tools, e.g. painter, to be created and used.</p>
<p>Gtk3::ImageView is a Gtk3 port of Gtk2::ImageView.</p>
<p>To discuss Gtk3::ImageView or gtk3-perl, ask questions and flame/praise the authors, join gtk-perl-list@gnome.org at lists.gnome.org.</p> <h2>SUBROUTINES/METHODS</h2> <h3>$view-&gt;set_pixbuf( $pixbuf, $zoom_to_fit )</h3>
<p>Defines the image to view. The optional zoom_to_fit parameter specifies whether to zoom to fit the image or not.</p> <h3>$view-&gt;get_pixbuf</h3>
<p>Returns the image currently being viewed.</p> <h3>$view-&gt;get_pixbuf_size</h3>
<p>Returns a hash of containing the size of the current image in width and height keys.</p> <h3>$view-&gt;set_zoom($zoom)</h3>
<p>Specifies the zoom level.</p> <h3>$view-&gt;get_zoom</h3>
<p>Returns the current zoom level.</p> <h3>$view-&gt;set_zoom_to_fit($zoom_to_fit, $limit)</h3>
<p>Specifies whether to zoom to fit or not. If limit is defined, such automatic zoom will not zoom more than it. If the limit is undefined, the previously set limit is used, initially it's unlimited.</p> <h3>$view-&gt;zoom_to_box( $box, $additional_factor )</h3>
<p>Specifies a box to zoom to, including an additional zoom factor</p> <h3>$view-&gt;zoom_to_selection($context_factor)</h3>
<p>Zooms to the current selection, plus an addition zoom factor. Shortcut for</p>

<pre> $view-&gt;zoom_to_box( $view-&gt;get_selection, $context_factor );
</pre> <h3>$view-&gt;get_zoom_to_fit</h3>
<p>Returns whether the view is currently zoom to fit or not.</p> <h3>$view-&gt;zoom_in</h3>
<p>Increases the current zoom by &quot;zoom-step&quot; times (defaults to 2).</p> <h3>$view-&gt;zoom_out</h3>
<p>Decreases the current zoom by &quot;zoom-step&quot; times (defaults to 2).</p> <h3>$view-&gt;zoom_to_fit</h3>
<p>Shortcut for</p>

<pre> $view-&gt;set_zoom_to_fit(TRUE);
</pre> <h3>$view-&gt;set_fitting( $value )</h3>
<p>Shortcut for</p>

<pre> $view-&gt;set_zoom_to_fit($value, 1);
</pre>
<p>which means that it won't stretch a small image to a large window. Provided (despite the ambiguous name) for compatibility with Gtk2::ImageView.</p> <h3>$view-&gt;set_offset( $x, $y )</h3>
<p>Set the current view offset (i.e. pan position).</p> <h3>$view-&gt;set_offset</h3>
<p>Returns the current view offset (i.e. pan position).</p> <h3>$view-&gt;get_viewport</h3>
<p>Returns a hash containing the position and size of the current viewport.</p> <h3>$view-&gt;set_tool</h3>
<p>Set the current tool (i.e. mode) - an object of a subclass of &quot;Gtk3::ImageView::Tool&quot;.</p>
<p>Here are some known subclasses of it:</p>
<ul> <li>&quot;Gtk3::ImageView::Tool::Dragger&quot; allows the image to be dragged when zoomed.</li> <li>&quot;Gtk3::ImageView::Tool::Selector&quot; allows the user to select a rectangular area of the image.</li> <li>&quot;Gtk3::ImageView::Tool::SelectorDragger&quot; selects or drags with different mouse buttons.</li>
</ul>
<p>Don't rely too much on how Tool currently interacts with ImageView.</p> <h3>$view-&gt;get_tool</h3>
<p>Returns the current tool (i.e. mode).</p> <h3>$view-&gt;set_selection($selection)</h3>
<p>Set the current selection as a hash of position and size.</p> <h3>$view-&gt;get_selection</h3>
<p>Returns the current selection as a hash of position and size.</p> <h3>$view-&gt;set_resolution_ratio($ratio)</h3>
<p>Set the ratio of the resolutions in the x and y directions, allowing images with non-square pixels to be correctly displayed.</p> <h3>$view-&gt;get_resolution_ratio</h3>
<p>Returns the current resolution ratio.</p> <h3>$view-&gt;set_interpolation</h3>
<p>The interpolation method to use, from &quot;cairo_filter_t&quot; &lt;https://www.cairographics.org/manual/cairo-cairo-pattern-t.html#cairo-filter-t&gt; type. Possible values are lowercase strings like &quot;nearest&quot;. To use different interpolation depending on zoom, set it in the &quot;zoom-changed&quot; signal.</p> <h3>$view-&gt;get_interpolation</h3>
<p>Returns the current interpolation method.</p>    <h2>INCOMPATIBILITIES</h2> <h3>Porting from Gtk2::ImageView</h3>
<ul> <li>set_from_pixbuf() was renamed to set_pixbuf() and now its second argument means zoom_to_fit() instead of set_fitting().</li> <li>set_fitting(TRUE) used to be the default, now you need to call it explicitly if you want that behavior. However, once it's called, new calls to set_from_pixbuf() won't reset it, see set_zoom_to_fit() for more details..</li> <li>Drag and drop now can be triggered by subscribing to &quot;dnd-start&quot; signal, and calling &quot;$view-&gt;drag_begin_with_coordinates()&quot; from the handler. drag_source_set() won't work.</li> <li>&quot;Gtk2::ImageView::ScrollWin&quot; replacement is not yet implemented.</li> <li>set_transp() is now available through CSS &lt;https://developer.gnome.org/gtk3/stable/chap-css-overview.html&gt; instead, e.g. via  <pre> .imageview.transparent {
     background-image: url('checkers.svg');
 }
    </pre> </li> <li>set_interpolation() now accepts &quot;cairo_filter_t&quot; &lt;https://www.cairographics.org/manual/cairo-cairo-pattern-t.html#cairo-filter-t&gt; instead of &quot;GdkInterpType&quot; &lt;https://developer.gnome.org/gdk-pixbuf/stable/gdk-pixbuf-Scaling.html#GdkInterpType&gt;.</li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<p>This should be rewritten on C, and Perl bindings should be provided via Glib Object Introspection.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ratcliffe, &lt;jffry@posteo.net&gt;</p>
<p>Alexey Sokolov &lt;sokolov@google.com&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2018--2020 by Jeffrey Ratcliffe</p>
<p>Copyright (C) 2020 by Google LLC</p>
<p>Modelled after the GtkImageView C widget by Björn Lindqvist &lt;bjourne@gmail.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
