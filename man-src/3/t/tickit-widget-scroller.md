---
title: "Tickit::Widget::Scroller(3)"
name: "tickit-widget-scroller"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-scroller/"
description: "\"Tickit::Widget::Scroller\" – a widget displaying a scrollable collection of items"
---

<p>&quot;Tickit::Widget::Scroller&quot; – a widget displaying a scrollable collection of items</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::Scroller;
   use Tickit::Widget::Scroller::Item::Text;
   my $tickit = Tickit-&gt;new;
   my $scroller = Tickit::Widget::Scroller-&gt;new;
   $scroller-&gt;push(
      Tickit::Widget::Scroller::Item::Text-&gt;new( "Hello world" ),
      Tickit::Widget::Scroller::Item::Text-&gt;new( "Here are some lines" ),
      map { Tickit::Widget::Scroller::Item::Text-&gt;new( "&lt;Line $_&gt;" ) } 1 .. 50,
   );
   $tickit-&gt;set_root_widget( $scroller );
   $tickit-&gt;run</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a widget which displays a scrollable list of items. The view of the items is scrollable, able to display only a part of the list.</p>
<p>A Scroller widget stores a list of instances implementing the &quot;Tickit::Widget::Scroller::Item&quot; interface.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen.</p>
<p>The following style pen prefixes are used:</p>
<dl> 
<dt>indicator =&gt; PEN</dt> 
<dd>The pen used for the scroll position indicators at the top or bottom of the display</dd>
</dl> <h2>KEYBINDINGS</h2>
<p>The following keys are bound</p>
<ul> <li>Down <p>Scroll one line down</p> </li> <li>Up <p>Scroll one line up</p> </li> <li>PageDown <p>Scroll half a window down</p> </li> <li>PageUp <p>Scroll half a window up</p> </li> <li>Ctrl-Home <p>Scroll to the top</p> </li> <li>Ctrl-End <p>Scroll to the bottom</p> </li>
</ul> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $scroller = Tickit::Widget::Scroller-&gt;new( %args )
</pre>
<p>Constructs a new &quot;Tickit::Widget::Scroller&quot; object. The new object will start with an empty list of items.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>gravity =&gt; STRING</dt> 
<dd>Optional. If given the value &quot;bottom&quot;, resize events and the &quot;push&quot; method will attempt to preserve the item at the bottom of the screen. Otherwise, will preserve the top.</dd> 
<dt>gen_top_indicator =&gt; CODE</dt> 
 
<dt>gen_bottom_indicator =&gt; CODE</dt> 
<dd>Optional. Generator functions for the top and bottom indicators. See also &quot;set_gen_top_indicator&quot; and &quot;set_gen_bottom_indicator&quot;.</dd>
</dl> <h2>METHODS</h2> <h3>on_scrolled</h3> <h3>set_on_scrolled</h3>
<pre>   $on_scrolled = $scroller-&gt;on_scrolled;
   $scroller-&gt;set_on_scrolled( $on_scrolled );
</pre>
<p>Return or set the CODE reference to be called when the scroll position is adjusted.</p>

<pre>   $on_scrolled-&gt;( $scroller, $delta );
</pre>
<p>This is invoked by the &quot;scroll&quot; method, including the &quot;scroll_to&quot;, &quot;scroll_to_top&quot; and &quot;scroll_to_bottom&quot;. In normal cases it will be given the delta offset that &quot;scroll&quot; itself was invoked with, though this may be clipped if this would scroll past the beginning or end of the display.</p> <h3>items</h3>
<pre>   $count = $scroller-&gt;items;
</pre>
<p><i>Since version 0.31.</i></p>
<p>In scalar context, returns the number of items currently stored in the Scroller. The behaviour of this method in non-scalar context is currently unspecified.</p> <h3>push</h3>
<pre>   $scroller-&gt;push( @items );
</pre>
<p>Append the given items to the end of the list.</p>
<p>If the Scroller is already at the tail (that is, the last line of the last item is on display) and the gravity mode is &quot;bottom&quot;, the newly added items will be displayed, possibly by scrolling downward if required. While the scroller isn't adjusted by using any of the &quot;scroll&quot; methods, it will remain following the tail of the items, scrolling itself downwards as more are added.</p> <h3>unshift</h3>
<pre>   $scroller-&gt;unshift( @items );
</pre>
<p>Prepend the given items to the beginning of the list.</p>
<p>If the Scroller is already at the head (that is, the first line of the first item is on display) and the gravity mode is &quot;top&quot;, the newly added items will be displayed, possibly by scrolling upward if required. While the scroller isn't adjusted by using any of the &quot;scroll&quot; methods, it will remain following the head of the items, scrolling itself upwards as more are added.</p> <h3>shift</h3>
<pre>   @items = $scroller-&gt;shift( $count );
</pre>
<p>Remove the given number of items from the start of the list and returns them.</p>
<p>If any of the items are on display, the Scroller will be scrolled upwards an amount sufficient to close the gap, ensuring the first remaining item is now at the top of the display.</p>
<p>The returned items may be re-used by adding them back into the scroller again either by &quot;push&quot; or &quot;unshift&quot;, or may be discarded.</p> <h3>pop</h3>
<pre>   @items = $scroller-&gt;pop( $count );
</pre>
<p>Remove the given number of items from the end of the list and returns them.</p>
<p>If any of the items are on display, the Scroller will be scrolled downwards an amount sufficient to close the gap, ensuring the last remaining item is now at the bottom of the display.</p>
<p>The returned items may be re-used by adding them back into the scroller again either by &quot;push&quot; or &quot;unshift&quot;, or may be discarded.</p> <h3>scroll</h3>
<pre>   $scroller-&gt;scroll( $delta );
</pre>
<p>Move the display up or down by the given $delta amount; with positive moving down. This will be a physical count of displayed lines; if some items occupy multiple lines, then fewer items may be scrolled than lines.</p> <h3>scroll_to</h3>
<pre>   $scroller-&gt;scroll_to( $line, $item_or_idx, $itemline );
</pre>
<p>Moves the display up or down so that display line $line contains line $itemline of the item; which may be given by object reference or index number. Any of these counts may be negative to count backwards from the display lines, items, or lines within the item.</p> <h3>scroll_to_top</h3>
<pre>   $scroller-&gt;scroll_to_top( $item_or_idx, $itemline );
</pre>
<p>Shortcut for &quot;scroll_to&quot; to set the top line of display; where $line is 0. If $itemline is undefined, it will be passed as 0. If $item_or_idx is also undefined, it will be passed as 0. Calling this method with no arguments, therefore scrolls to the very top of the display.</p> <h3>scroll_to_bottom</h3>
<pre>   $scroller-&gt;scroll_to_bottom( $item_or_idx, $itemline );
</pre>
<p>Shortcut for &quot;scroll_to&quot; to set the bottom line of display; where $line is -1. If $itemline is undefined, it will be passed as -1. If $item_or_idx is also undefined, it will be passed as -1. Calling this method with no arguments, therefore scrolls to the very bottom of the display.</p> <h3>scroll_to_visible</h3>
<pre>   $scroller-&gt;scroll_to_visible( $item_or_idx, $itemline, %opts );
</pre>
<p><i>Since version 0.33.</i></p>
<p>If the requested line of the requested item is already visible on the display, this method does nothing. Otherwise, it scrolls up or down by the <b>smallest</b> amount possible so that it becomes visible. If the line was previously above then it scrolls just sufficient to bring that line to the top-most of the display. If it was below, it scrolls to bring it to the bottom-most.</p>
<p>If the optional &quot;margin&quot; named argument it set to a value larger than zero, it causes that number of the top-most and bottom-most lines not to count for purposes of visibility or scrolling.</p> <h3>line2item</h3>
<pre>   $itemidx = $scroller-&gt;line2item( $line );
   ( $itemidx, $itemline ) = $scroller-&gt;line2item( $line );
</pre>
<p>Returns the item index currently on display at the given line of the window. In list context, also returns the line number within item. If no window has been set, or there is no item on display at that line, &quot;undef&quot; or an empty list are returned. $line may be negative to count backward from the last line on display; the last line taking -1.</p> <h3>item2line</h3>
<pre>   $line = $scroller-&gt;item2line( $item_or_idx, $itemline );
   ( $line, $offscreen ) = $scroller-&gt;item2line( $item_or_idx, $itemline, $count_offscreen );
</pre>
<p>Returns the display line in the window of the given line of the item at the given index. $item_or_idx may be an item directly, a non-negative integer to give its index, or a negative to count backwards from the last item. $itemline may be negative to count backward from the last line of the item.</p>
<p>In list context, also returns a value describing the offscreen nature of the item. For items fully on display, this value is &quot;undef&quot;. If the given line of the given item is not on display because it is scrolled off either the top or bottom of the window, this value will be either &quot;above&quot; or &quot;below&quot; respectively. If $count_offscreen is true, then the returned $line value will always be defined, even if the item line is offscreen. This will be negative for items &quot;above&quot;, and a value equal or greater than the number of lines in the scroller's window for items &quot;below&quot;.</p> <h3>lines_above</h3>
<pre>   $count = $scroller-&gt;lines_above;
</pre>
<p>Returns the number of lines of content above the scrolled display.</p> <h3>lines_below</h3>
<pre>   $count = $scroller-&gt;lines_below;
</pre>
<p>Returns the number of lines of content below the scrolled display.</p> <h3>set_gen_top_indicator</h3> <h3>set_gen_bottom_indicator</h3>
<pre>   $scroller-&gt;set_gen_top_indicator( $method );
   $scroller-&gt;set_gen_bottom_indicator( $method );
</pre>
<p>Accessors for the generators for the top and bottom indicator text. If set, each should be a CODE reference or method name on the scroller which will be invoked after any operation that changes the contents of the window, such as scrolling or adding or removing items. It should return a text string which, if defined and non-empty, will be displayed in an indicator window. This will be a small one-line window displayed at the top right or bottom right corner of the Scroller's window.</p>

<pre>   $text = $scroller-&gt;$method();
</pre>
<p>The ability to pass method names allows subclasses to easily implement custom logic as methods without having to capture a closure.</p> <h3>update_indicators</h3>
<pre>   $scroller-&gt;update_indicators;
</pre>
<p>Calls any defined generators for indicator text, and updates the indicator windows with the returned text. This may be useful if the functions would return different text now.</p> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Abstract away the &quot;item storage model&quot; out of the actual widget. Implement more storage models, such as database-driven ones.. more dynamic.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
