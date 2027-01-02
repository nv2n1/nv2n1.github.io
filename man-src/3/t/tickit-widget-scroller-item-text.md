---
title: "Tickit::Widget::Scroller::Item::Text(3)"
name: "tickit-widget-scroller-item-text"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-scroller-item-text/"
description: "\"Tickit::Widget::Scroller::Item::Text\" – add static text to a Scroller"
---

<p>&quot;Tickit::Widget::Scroller::Item::Text&quot; – add static text to a Scroller</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit::Widget::Scroller;
   use Tickit::Widget::Scroller::Item::Text;
   my $scroller = Tickit::Widget::Scroller-&gt;new;
   $scroller-&gt;push(
      Tickit::Widget::Scroller::Item::Text-&gt;new( "Hello world" )
   );</code></pre><h2>DESCRIPTION</h2>
<p>This implementation of Tickit::Widget::Scroller::Item displays a simple static piece of text. It will be wrapped on whitespace (characters matching the &quot;/\s/&quot; regexp pattern).</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $item = Tickit::Widget::Scroller::Item::Text-&gt;new( $text, %opts );
</pre>
<p>Constructs a new text item, containing the given string of text. Once constructed, the item is immutable.</p>
<p>The following options are recognised in %opts:</p>
<dl> 
<dt>indent =&gt; INT</dt> 
<dd>If the text item needs to wrap, indent the second and subsequent lines by this amount. Does not apply to the first line.</dd> 
<dt>margin_left =&gt; INT</dt> 
 
<dt>margin_right =&gt; INT</dt> 
<dd><i>Since version 0.30.</i> <p>A number of columns to leave blank at the left and right edge of the item. This applies outside of any additional space added by &quot;indent&quot;.</p> </dd> 
<dt>margin =&gt; INT</dt> 
<dd><i>Since version 0.30.</i> <p>Shortcut to setting both &quot;margin_left&quot; and &quot;margin_right&quot; to the same value.</p> </dd> 
<dt>pen =&gt; Tickit::Pen</dt> 
<dd>A pen to set for rendering the item, including erasing its background. This will not be set while erasing area required for its margin.</dd>
</dl> <h2>METHODS</h2> <h3>chunks</h3>
<pre>   @chunks = $item-&gt;chunks;
</pre>
<p>Returns the chunks of text displayed by this item. Each chunk is represented by an ARRAY reference of three fields, giving the text string, its width in columns, and various options</p>

<pre>   [ $text, $width, %opts ]
</pre>
<p>Recognised options are:</p>
<dl> 
<dt>pen =&gt; Tickit::Pen</dt> 
<dd>Pen to render the chunk with.</dd> 
<dt>linebreak =&gt; BOOL</dt> 
<dd>If true, force a linebreak after this chunk; the next one starts on the following line.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
