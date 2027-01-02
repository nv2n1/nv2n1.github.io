---
title: "Tickit::Widget::Button(3)"
name: "tickit-widget-button"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-button/"
description: "\"Tickit::Widget::Button\" – a widget displaying a clickable button"
---

<p>&quot;Tickit::Widget::Button&quot; – a widget displaying a clickable button</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::Button;
   my $button = Tickit::Widget::Button-&gt;new(
      label =&gt; "Click Me!",
      on_click =&gt; sub {
         my ( $self ) = @_;
         # Do something!
      },
   );
   Tickit-&gt;new( root =&gt; $button )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a widget which displays a clickable area with a label. When the area is clicked, a callback is invoked.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen. The following style keys are used:</p>
<dl> 
<dt>linetype =&gt; STRING</dt> 
<dd>What kind of border to draw around the button; one of  <pre>   none single double thick
    </pre> </dd> 
<dt>marker_left =&gt; STRING</dt> 
<dd>A two-character string to place just before the button label</dd> 
<dt>marker_right =&gt; STRING</dt> 
<dd>A two-character string to place just after the button label</dd>
</dl>
<p>The following style tags are used:</p>
<dl> 
<dt>:active</dt> 
<dd>Set when the mouse is being held over the button, before it is released</dd>
</dl>
<p>The following style actions are used:</p>
<dl> 
<dt>click</dt> 
<dd>The main action to activate the &quot;on_click&quot; handler.</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $button = Tickit::Widget::Button-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::Widget::Button&quot; object.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>label =&gt; STR</dt> 
<dd>Text to display in the button area</dd> 
<dt>on_click =&gt; CODE</dt> 
<dd>Optional. Callback function to invoke when the button is clicked.</dd>
</dl> <h2>ACCESSORS</h2> <h3>label</h3>
<pre>   $label = $button-&gt;label;
</pre> <h3>set_label</h3>
<pre>   $button-&gt;set_label( $label );
</pre>
<p>Return or set the text to display in the button area.</p> <h3>on_click</h3>
<pre>   $on_click = $button-&gt;on_click;
</pre> <h3>set_on_click</h3>
<pre>   $button-&gt;set_on_click( $on_click );
</pre>
<p>Return or set the CODE reference to be called when the button area is clicked.</p>

<pre>   $on_click-&gt;( $button );
</pre> <h3>click</h3>
<pre>   $button-&gt;click;
</pre>
<p>Behave as if the button has been clicked; running its &quot;on_click&quot; handler. This is provided for convenience of activating its handler programmatically via other parts of code.</p> <h3>align</h3> <h3>set_align</h3> <h3>valign</h3> <h3>set_valign</h3>
<pre>   $align = $button-&gt;align;
   $button-&gt;set_align( $align );
   $valign = $button-&gt;valign;
   $button-&gt;set_valign( $valign );
</pre>
<p>Accessors for the horizontal and vertical alignment of the label text within the button area. See also Tickit::WidgetRole::Alignable.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
