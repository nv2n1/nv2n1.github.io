---
title: "Tickit::Widget::VBox(3)"
name: "tickit-widget-vbox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-vbox/"
description: "\"Tickit::Widget::VBox\" – distribute child widgets in a vertical column"
---

<p>&quot;Tickit::Widget::VBox&quot; – distribute child widgets in a vertical column</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::VBox;
   use Tickit::Widget::Static;
   my $vbox = Tickit::Widget::VBox-&gt;new;
   foreach my $position (qw( top middle bottom )) {
      $vbox-&gt;add(
         Tickit::Widget::Static-&gt;new(
            text   =&gt; $position,
            align  =&gt; "centre",
            valign =&gt; $position,
         ),
         expand =&gt; 1
      );
   }
   Tickit-&gt;new( root =&gt; $vbox )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Tickit::Widget::LinearBox distributes its children in a vertical column. Its width will be the width of the widest child, and its height will be the sum of the heights of all the children, plus the inter-child spacing.</p>
<p>Optionally, if given a non-zero spacing between child widgets and a style to draw in, a horizontal dividing line will be drawn between each child.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen. The following style pen prefixes are also used:</p>
<dl> 
<dt>line =&gt; PEN</dt> 
<dd><i>Since version 0.52.</i> <p>The pen used to render a dividing line between child widgets.</p> </dd>
</dl>
<p>Note that while the widget pen is mutable and changes to it will result in immediate redrawing, any changes made will be lost if the widget style is changed.</p>
<p>The following style keys are used:</p>
<dl> 
<dt>spacing =&gt; INT</dt> 
<dd>The number of lines of spacing between children</dd> 
<dt>line_style =&gt; INT</dt> 
<dd><i>Since version 0.52.</i> <p>If set, the style to draw a dividing line between each child widget. Must be one of the &quot;LINE_*&quot; constants from Tickit::RenderBuffer.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
