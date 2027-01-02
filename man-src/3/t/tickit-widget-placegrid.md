---
title: "Tickit::Widget::Placegrid(3)"
name: "tickit-widget-placegrid"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-placegrid/"
description: "\"Tickit::Widget::Placegrid\" – a placeholder grid display"
---

<p>&quot;Tickit::Widget::Placegrid&quot; – a placeholder grid display</p> <h2>DESCRIPTION</h2>
<p>This class provides a widget which displays a simple grid pattern in its display area, and prints the size of the area in its centre.</p>
<p>It is intended as a placeholder for other widget code while applications are under development. It easily allows a container to have a child that can take any size, and will keep its window area painted (so avoiding bugs caused by &quot;empty&quot; containers that do not clear unused child areas).</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen. The following style pen prefixes are also used:</p>
<dl> 
<dt>grid =&gt; PEN</dt> 
<dd>The pen used to render the grid lines</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>$placegrid = Tickit::Widget::Placegrid-&gt;new( %args )</h3>
<p>Constructs a new &quot;Tickit::Widget::Placegrid&quot; object.</p>
<p>Takes the following named arguments.</p>
<dl> 
<dt>title =&gt; STR</dt> 
<dd>Optional. If provided, prints an identifying title just above the box dimensions in the centre of the grid.</dd>
</dl> <h2>AUTHOR</h2>
<p>Original rendering code by Tom Molesworth &lt;cpan@entitymodel.com&gt;</p>
<p>Widget wrapping by Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
