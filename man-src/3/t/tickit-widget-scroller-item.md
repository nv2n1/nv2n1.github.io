---
title: "Tickit::Widget::Scroller::Item(3)"
name: "tickit-widget-scroller-item"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-scroller-item/"
description: "\"Tickit::Widget::Scroller::Item\" – interface for renderable scroller items"
---

<p>&quot;Tickit::Widget::Scroller::Item&quot; – interface for renderable scroller items</p> <h2>DESCRIPTION</h2>
<p>Items added to a &quot;Tickit::Widget::Scroller&quot; must adhere to the interface documented here.</p> <h2>METHODS</h2> <h3>height_for_width</h3>
<pre>  $height = $item-&gt;height_for_width( $width )
</pre>
<p>Returns the number of screen lines the item would occupy if rendered to the given width.</p> <h3>render</h3>
<pre>  $item-&gt;render( $rb, %args )
</pre>
<p>Renders the item to the given Tickit::RenderBuffer. %args will contain the following keys:</p>
<dl> 
<dt>firstline =&gt; INT</dt> 
 
<dt>lastline =&gt; INT</dt> 
<dd>The (inclusive) bounds of the line numbers to render. If these do not cover the entire height of the item, then they imply that clipping will occur; the item need draw only the lines indicated. <p>These are passed for informational purposes. Item implementations are free to ignore this if they wish, as clipping will be performed by the RenderBuffer.</p> </dd> 
<dt>top =&gt; INT</dt> 
<dd>The line of $rc to consider as the top of the item. This is passed for legacy purposes and will always be zero. Item implementations are free to ignore this value, as it will now be performed using the &quot;translate&quot; facility of the RenderBuffer.</dd> 
<dt>width =&gt; INT</dt> 
 
<dt>height =&gt; INT</dt> 
<dd>The width in columns and the height in lines to render the item. This will correspond to the most recent call to &quot;height_for_width&quot;, and is passed in for consistency and convenience of the item's render method. This is given as the full dimensions of the item, which may be larger than the subset of lines requested by the &quot;firstline&quot; and &quot;lastline&quot; parameters.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
