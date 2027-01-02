---
title: "Tickit::Widget::VLine(3)"
name: "tickit-widget-vline"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-vline/"
description: "\"Tickit::Widget::VLine\" – a widget displaying a vertical line"
---

<p>&quot;Tickit::Widget::VLine&quot; – a widget displaying a vertical line</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit::Widget::HBox;
   use Tickit::Widget::VLine;
   my $hbox = Tickit::Widget::HBox-&gt;new;
   $hbox-&gt;add( ... );
   $hbox-&gt;add( Tickit::Widget::VLine-&gt;new );
   $hbox-&gt;add( ... );
   Tickit-&gt;new( root =&gt; $hbox )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a widget which displays a single vertical line, using line-drawing characters. It consumes the full height of the window given to it by its parent. By default it is drawn in the horizontal centre of the window but this can be adjusted by the &quot;align&quot; style value.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen.</p>
<p>The following additional style keys are used:</p>
<dl> 
<dt>line_style =&gt; INT</dt> 
<dd>The style to draw the line in. Must be one of the &quot;LINE_*&quot; constants from Tickit::RenderBuffer.</dd> 
<dt>align =&gt; NUM | STR</dt> 
<dd>A fraction giving a position within the window to draw the line. Defaults to 0.5, which puts it in the centre. <p>Symbolic names of &quot;left&quot;, &quot;centre&quot; and &quot;right&quot; are also accepted.</p> </dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $vline = Tickit::Widget::VLine-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::Widget::VLine&quot; object.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
