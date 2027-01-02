---
title: "Tickit::Widget::ScrollBox::Extent(3)"
name: "tickit-widget-scrollbox-extent"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-scrollbox-extent/"
description: "\"Tickit::Widget::ScrollBox::Extent\" – represents the range of scrolling extent"
---

<p>&quot;Tickit::Widget::ScrollBox::Extent&quot; – represents the range of scrolling extent</p> <h2>DESCRIPTION</h2>
<p>This small utility object stores the effective scrolling range for a Tickit::Widget::ScrollBox. They are not constructed directly, but instead returned by the &quot;hextent&quot; and &quot;vextent&quot; methods of the associated ScrollBox.</p> <h2>ACCESSORS</h2> <h3>viewport</h3>
<pre>   $viewport = $extent-&gt;viewport
</pre>
<p>Returns the size of the viewable portion of the scrollable area (the &quot;viewport&quot;).</p> <h3>total</h3>
<pre>   $total = $extent-&gt;total
</pre>
<p>Returns the total size of the scrollable area; which is always at least the size of the viewport.</p> <h3>set_total</h3>
<pre>   $extent-&gt;set_total( $total )
</pre>
<p>Sets the total size of the scrollable area. This method should only be used by the child widget, when it is performing smart scrolling.</p> <h3>limit</h3>
<pre>   $limit = $extent-&gt;limit
</pre>
<p>Returns the limit of the offset; the largest value the start offset may be. This is simply &quot;$total - $viewport&quot;, with a limit applied so that it returns zero rather than a negative value, in the case that the viewport is larger than the total.</p> <h3>start</h3>
<pre>   $start = $extent-&gt;start
</pre>
<p>Returns the start position offset of the viewport within the total area. This is always at least zero, and no greater than the limit.</p> <h2>METHODS</h2> <h3>scroll</h3>
<pre>   $extent-&gt;scroll( $delta )
</pre>
<p>Requests to move the start by the amount given. This will be clipped if it moves outside the allowed range.</p> <h3>scroll_to</h3>
<pre>   $extent-&gt;scroll_to( $new_start )
</pre>
<p>Requests to move the start to that given. This will be clipped if it is outside the allowed range.</p> <h3>scrollbar_geom</h3>
<pre>   ( $bar_top, $mark_top, $mark_bottom, $bar_bottom ) = $extent-&gt;scrollbar_geom( $top, $length )
</pre>
<p>Calculates the start and end positions of a scrollbar and the mark within it to represent the position of the extent. Returns four integer indexes within $length.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
