---
title: "Tickit::Widget::ScrollBox(3)"
name: "tickit-widget-scrollbox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-scrollbox/"
description: "\"Tickit::Widget::ScrollBox\" – allow a single child widget to be scrolled"
---

<p>&quot;Tickit::Widget::ScrollBox&quot; – allow a single child widget to be scrolled</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::ScrollBox;
   use Tickit::Widget::Static;
   my $scrollbox = Tickit::Widget::ScrollBox-&gt;new
      -&gt;set_child( Tickit::Widget::Static-&gt;new(
         text =&gt; join( "\n", map { "The content for line $_" } 1 .. 100 ),
      ) );
   Tickit-&gt;new( root =&gt; $scrollbox )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This container widget draws a scrollbar beside a single child widget and allows a portion of it to be displayed by scrolling.</p> <h2>STYLE</h2>
<p>Th following style pen prefixes are used:</p>
<dl> 
<dt>scrollbar =&gt; PEN</dt> 
<dd>The pen used to render the background of the scroll bar</dd> 
<dt>scrollmark =&gt; PEN</dt> 
<dd>The pen used to render the active scroll position in the scroll bar</dd> 
<dt>arrow =&gt; PEN</dt> 
<dd>The pen used to render the scrolling arrow buttons</dd>
</dl>
<p>The following style keys are used:</p>
<dl> 
<dt>arrow_up =&gt; STRING</dt> 
 
<dt>arrow_down =&gt; STRING</dt> 
 
<dt>arrow_left =&gt; STRING</dt> 
 
<dt>arrow_right =&gt; STRING</dt> 
<dd>Each should be a single character to use for the scroll arrow buttons.</dd>
</dl>
<p>The following style actions are used:</p>
<dl> 
<dt>up_1 (&lt;Up&gt;)</dt> 
 
<dt>down_1 (&lt;Down&gt;)</dt> 
 
<dt>left_1 (&lt;Left&gt;)</dt> 
 
<dt>right_1 (&lt;Right&gt;)</dt> 
<dd>Scroll by 1 line</dd> 
<dt>up_half (&lt;PageUp&gt;)</dt> 
 
<dt>down_half (&lt;PageDown&gt;)</dt> 
 
<dt>left_half (&lt;C-Left&gt;)</dt> 
 
<dt>right_half (&lt;C-Right&gt;)</dt> 
<dd>Scroll by half of the viewport</dd> 
<dt>to_top (&lt;C-Home&gt;)</dt> 
 
<dt>to_bottom (&lt;C-End&gt;)</dt> 
 
<dt>to_leftmost (&lt;Home&gt;)</dt> 
 
<dt>to_rightmost (&lt;End&gt;)</dt> 
<dd>Scroll to the edge of the area</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $scrollbox = Tickit::Widget::ScrollBox-&gt;new( %args )
</pre>
<p>Constructs a new &quot;Tickit::Widget::ScrollBox&quot; object.</p>
<p>Takes the following named arguments in addition to those taken by the base Tickit::SingleChildWidget constructor:</p>
<dl> 
<dt>vertical =&gt; BOOL or &quot;on_demand&quot;</dt> 
 
<dt>horizontal =&gt; BOOL or &quot;on_demand&quot;</dt> 
<dd>Whether to apply a scrollbar in the vertical or horizontal directions. If not given, these default to vertical only. <p>If given as the string &quot;on_demand&quot; then the scrollbar will be optionally be displayed only if needed; if the space given to the widget is smaller than the child content necessary to display.</p> </dd>
</dl> <h2>ACCESSORS</h2> <h3>vextent</h3>
<pre>   $vextent = $scrollbox-&gt;vextent
</pre>
<p>Returns the Tickit::Widget::ScrollBox::Extent object representing the box's vertical scrolling extent.</p> <h3>hextent</h3>
<pre>   $hextent = $scrollbox-&gt;hextent
</pre>
<p>Returns the Tickit::Widget::ScrollBox::Extent object representing the box's horizontal scrolling extent.</p> <h2>METHODS</h2> <h3>scroll</h3>
<pre>   $scrollbox-&gt;scroll( $downward, $rightward )
</pre>
<p>Requests the content be scrolled downward a number of lines and rightward a number of columns (either of which which may be negative).</p> <h3>scroll_to</h3>
<pre>   $scrollbox-&gt;scroll_to( $top, $left )
</pre>
<p>Requests the content be scrolled such that the given line and column number of the child's content is the topmost visible in the container.</p> <h2>SMART SCROLLING</h2>
<p>If the child widget declares it supports smart scrolling, then the ScrollBox will not implement content scrolling on its behalf. Extra methods are used to co-ordinate the scroll position between the scrolling-aware child widget and the containing ScrollBox. This is handled by the following methods on the child widget.</p>
<p>If smart scrolling is enabled for the child, then its window will be set to the viewport directly, and the child widget must offset its content within the window as appropriate. The child must indicate the range of its scrolling ability by using the &quot;set_total&quot; method on the extent object it is given.</p> <h3>$smart = $child-&gt;CAN_SCROLL</h3>
<p>If this method exists and returns a true value, the ScrollBox will use smart scrolling. This method must return a true value for this to work, allowing the method to itself be a proxy, for example, to proxy scrolling information through a single child widget container.</p> <h3>$child-&gt;set_scrolling_extents( $vextent, $hextent )</h3>
<p>Gives the child widget the vertical and horizontal scrolling extents. The child widget should save thes values, and inspect the &quot;start&quot; value of them any time it needs these to implement content offset position when rendering.</p> <h3>$child-&gt;scrolled( $downward, $rightward, $h_or_v )</h3>
<p>Informs the child widget that one of the scroll positions has changed. It passes the delta (which may be negative) of each position, and a string which will be either &quot;h&quot; or &quot;v&quot; to indicate whether it was an adjustment of the horizontal or vertical scrollbar. The extent objects will already have been updated by this point, so the child may also inspect the &quot;start&quot; value of them to obtain the new absolute offsets.</p> <h2>TODO</h2>
<ul> <li>Choice of left/right and top/bottom bar positions.</li> <li>Click-and-hold on arrow buttons for auto-repeat</li> <li>Allow smarter cooperation with a scrolling-aware child widget; likely by setting extent objects on the child if it declares to be supported, and use that instead of an offset child window.</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
