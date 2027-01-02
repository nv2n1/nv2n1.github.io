---
title: "Tickit::Widget::HLine(3)"
name: "tickit-widget-hline"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-hline/"
description: "\"Tickit::Widget::HLine\" – a widget displaying a horizontal line"
---

<p>&quot;Tickit::Widget::HLine&quot; – a widget displaying a horizontal line</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit::Widget::VBox;
   use Tickit::Widget::HLine;
   my $vbox = Tickit::Widget::VBox-&gt;new;
   $vbox-&gt;add( ... );
   $vbox-&gt;add( Tickit::Widget::HLine-&gt;new );
   $vbox-&gt;add( ... );
   Tickit-&gt;new( root =&gt; $vbox )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a widget which displays a single horizontal line, using line-drawing characters. It consumes the full width of the window given to it by its parent. By default it is drawn in the vertical middle of the window but this can be adjusted by the &quot;valign&quot; style value.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen.</p>
<p>The following additional style keys are used:</p>
<dl> 
<dt>line_style =&gt; INT</dt> 
<dd>The style to draw the line in. Must be one of the &quot;LINE_*&quot; constants from Tickit::RenderBuffer.</dd> 
<dt>valign =&gt; NUM | STR</dt> 
<dd>A fraction giving a position within the window to draw the line. Defaults to 0.5, which puts it in the middle. <p>Symbolic names of &quot;top&quot;, &quot;middle&quot; and &quot;bottom&quot; are also accepted.</p> </dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $hline = Tickit::Widget::HLine-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::Widget::HLine&quot; object.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
