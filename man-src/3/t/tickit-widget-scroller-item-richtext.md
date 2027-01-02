---
title: "Tickit::Widget::Scroller::Item::RichText(3)"
name: "tickit-widget-scroller-item-richtext"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-scroller-item-richtext/"
description: "\"Tickit::Widget::Scroller::Item::RichText\" – static text with render attributes"
---

<p>&quot;Tickit::Widget::Scroller::Item::RichText&quot; – static text with render attributes</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit::Widget::Scroller;
   use Tickit::Widget::Scroller::Item::RichText;
   use String::Tagged;
   my $str = String::Tagged-&gt;new( "An important message" );
   $str-&gt;apply_tag( 3, 9, b =&gt; 1 );
   my $scroller = Tickit::Widget::Scroller-&gt;new;
   $scroller-&gt;push(
      Tickit::Widget::Scroller::Item::RichText-&gt;new( $str )
   );</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Tickit::Widget::Scroller::Item::Text draws static text with rendering attributes, used to apply formatting. The attributes are stored by supplying the text in an instance of a String::Tagged object.</p>
<p>The recognised attributes are those of Tickit::Pen, taking the same names and values. To use a String::Tagged::Formatting instance instead, use the &quot;new_from_formatting&quot; constructor.</p> <h2>CONSTRUCTOR</h2> <h3>new_from_formatting</h3>
<pre>   $item = Tickit::Widget::Scroller::Item::RichText-&gt;new_from_formatting( $str, %opts )
</pre>
<p>Constructs a new item containing the text given by the String::Tagged instance, converting the tags from the String::Tagged::Formatting convention into native Tickit::Pen format.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
