---
title: "Tickit::Widget::Static(3)"
name: "tickit-widget-static"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-static/"
description: "\"Tickit::Widget::Static\" – a widget displaying static text"
---

<p>&quot;Tickit::Widget::Static&quot; – a widget displaying static text</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::Static;
   my $hello = Tickit::Widget::Static-&gt;new(
      text   =&gt; "Hello, world",
      align  =&gt; "centre",
      valign =&gt; "middle",
   );
   Tickit-&gt;new( root =&gt; $hello )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a widget which displays a single piece of static text. The text may contain more than one line, separated by linefeed (&quot;\n&quot;) characters. No other control sequences are allowed in the string.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen.</p>
<p>Note that while the widget pen is mutable and changes to it will result in immediate redrawing, any changes made will be lost if the widget style is changed.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $static = Tickit::Widget::Static-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::Widget::Static&quot; object.</p>
<p>Takes the following named arguments in addition to those taken by the base Tickit::Widget constructor:</p>
<dl> 
<dt>text =&gt; STRING</dt> 
<dd>The text to display</dd> 
<dt>align =&gt; FLOAT|STRING</dt> 
<dd>Optional. Defaults to 0.0 if unspecified.</dd> 
<dt>valign =&gt; FLOAT|STRING</dt> 
<dd>Optional. Defaults to 0.0 if unspecified.</dd> 
<dt>on_click =&gt; CODE</dt> 
<dd>Optional. Defaults to &quot;undef&quot; if unspecified.</dd>
</dl>
<p>For more details see the accessors below.</p> <h2>ACCESSORS</h2> <h3>text</h3>
<pre>   $text = $static-&gt;text;
</pre> <h3>set_text</h3>
<pre>   $static-&gt;set_text( $text );
</pre>
<p>Accessor for &quot;text&quot; property; the actual text on display in the widget</p> <h3>align</h3> <h3>set_align</h3>
<pre>   $align = $static-&gt;align;
   $static-&gt;set_align( $align );
</pre>
<p>Accessor for horizontal alignment value.</p>
<p>Gives a value in the range from 0.0 to 1.0 to align the text display within the window. If the window is larger than the width of the text, it will be aligned according to this value; with 0.0 on the left, 1.0 on the right, and other values inbetween.</p>
<p>See also Tickit::WidgetRole::Alignable.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
