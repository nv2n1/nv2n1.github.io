---
title: "Tickit::Widget::Border(3)"
name: "tickit-widget-border"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-border/"
description: "\"Tickit::Widget::Border\" – draw a fixed-size border around a widget"
---

<p>&quot;Tickit::Widget::Border&quot; – draw a fixed-size border around a widget</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::Border;
   use Tickit::Widget::Static;
   my $border = Tickit::Widget::Border-&gt;new
      -&gt;set_child(
         Tickit::Widget::Static-&gt;new(
            text   =&gt; "Hello, world",
            align  =&gt; "centre",
            valign =&gt; "middle",
         )
      );
   Tickit-&gt;new( root =&gt; $border )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This container widget holds a single child widget and implements a border by using Tickit::WidgetRole::Borderable.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $border = Tickit::Widget::Border-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::Widget::Border&quot; object.</p>
<p>Takes arguments having the names of any of the &quot;set_*&quot; methods listed below, without the &quot;set_&quot; prefix.</p> <h2>ACCESSSORS</h2> <h3>top_border</h3> <h3>set_top_border</h3>
<pre>   $lines = $border-&gt;top_border;
   $border-&gt;set_top_border( $lines );
</pre>
<p>Return or set the number of lines of border at the top of the widget</p> <h3>bottom_border</h3> <h3>set_bottom_border</h3>
<pre>   $lines = $border-&gt;bottom_border;
   $border-&gt;set_bottom_border( $lines );
</pre>
<p>Return or set the number of lines of border at the bottom of the widget</p> <h3>left_border</h3> <h3>set_left_border</h3>
<pre>   $cols = $border-&gt;left_border;
   $border-&gt;set_left_border( $cols );
</pre>
<p>Return or set the number of cols of border at the left of the widget</p> <h3>right_border</h3> <h3>set_right_border</h3>
<pre>   $cols = $border-&gt;right_border;
   $border-&gt;set_right_border( $cols );
</pre>
<p>Return or set the number of cols of border at the right of the widget</p> <h3>set_h_border</h3>
<pre>   $border-&gt;set_h_border( $cols );
</pre>
<p>Set the number of cols of both horizontal (left and right) borders simultaneously</p> <h3>set_v_border</h3>
<pre>   $border-&gt;set_v_border( $cols );
</pre>
<p>Set the number of lines of both vertical (top and bottom) borders simultaneously</p> <h3>set_border</h3>
<pre>   $border-&gt;set_border( $count );
</pre>
<p>Set the number of cols or lines in all four borders simultaneously</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
