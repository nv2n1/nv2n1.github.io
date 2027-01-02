---
title: "Tickit::Widget::Fill(3)"
name: "tickit-widget-fill"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-fill/"
description: "\"Tickit::Widget::Fill\" – fill an area with repeated text"
---

<p>&quot;Tickit::Widget::Fill&quot; – fill an area with repeated text</p> <h2>DESCRIPTION</h2>
<p>This class provides a widget which displays a given piece of text repeatedly over its entire area. By default the text is a single space, meaning the area will be entirely drawn with spaces.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen.</p>
<p>The following style keys are used:</p>
<dl> 
<dt>text =&gt; STRING</dt> 
<dd>The text to display in a repeating pattern on the window.</dd> 
<dt>skew =&gt; INT</dt> 
<dd>If defined, successive lines will be advanced by this number of columns (which may be negative) to create a skewed repeating pattern.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
