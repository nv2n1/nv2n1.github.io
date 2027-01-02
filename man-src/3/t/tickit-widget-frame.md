---
title: "Tickit::Widget::Frame(3)"
name: "tickit-widget-frame"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-frame/"
description: "\"Tickit::Widget::Frame\" – draw a frame around another widget"
---

<p>&quot;Tickit::Widget::Frame&quot; – draw a frame around another widget</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::Frame;
   use Tickit::Widget::Static;
   my $frame = Tickit::Widget::Frame-&gt;new(
      style =&gt; { linetype =&gt; "single" },
   )
      -&gt;set_child(
         Tickit::Widget::Static-&gt;new(
            text   =&gt; "Hello, world",
            align  =&gt; "centre",
            valign =&gt; "middle",
         )
      );
   Tickit-&gt;new( root =&gt; $frame )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This container widget draws a frame around a single child widget.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen. The following style pen prefixes are also used:</p>
<dl> 
<dt>frame =&gt; PEN</dt> 
<dd>The pen used to render the frame lines</dd>
</dl>
<p>The following style keys are used:</p>
<dl> 
<dt>linetype =&gt; STRING</dt> 
<dd>Controls the type of line characters used to draw the frame. Must be one of the following names:  <pre>   ascii single double thick solid_inside solid_outside
    </pre> <p>The &quot;ascii&quot; linetype is default, and uses only the &quot;-|+&quot; ASCII characters. Other linetypes use Unicode box-drawing characters. These may not be supported by all terminals or fonts.</p> </dd> 
<dt>linetype_top =&gt; STRING</dt> 
 
<dt>linetype_bottom =&gt; STRING</dt> 
 
<dt>linetype_left =&gt; STRING</dt> 
 
<dt>linetype_right =&gt; STRING</dt> 
<dd>Overrides the &quot;linetype&quot; attribute for each side of the frame specifically. If two line-drawing styles meet at corners they should be drawn correctly if &quot;Tickit::RenderBuffer&quot; can combine the line segments, but in other circumstances the corners are drawn as extensions of the top or bottom line, and the left and right lines do not meet it. <p>Any edge's linetype may be set to &quot;none&quot; to cause that edge not to have a line at all; no extra space will be consumed on that side.</p> </dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $frame = Tickit::Widget::Frame-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::Widget::Static&quot; object.</p>
<p>Takes the following named arguments in addition to those taken by the base Tickit::SingleChildWidget constructor:</p>
<dl> 
<dt>title =&gt; STRING</dt> 
<dd>Optional.</dd> 
<dt>title_align =&gt; FLOAT|STRING</dt> 
<dd>Optional. Defaults to 0.0 if unspecified.</dd>
</dl>
<p>For more details see the accessors below.</p> <h2>ACCESSORS</h2> <h3>title</h3>
<pre>   $title = $frame-&gt;title;
</pre> <h3>set_title</h3>
<pre>   $frame-&gt;set_title( $title );
</pre>
<p>Accessor for the &quot;title&quot; property, a string written in the top of the frame.</p> <h3>title_align</h3> <h3>set_title_align</h3>
<pre>   $title_align = $frame-&gt;title_align;
   $frame-&gt;set_title_align( $title_align );
</pre>
<p>Accessor for the &quot;title_align&quot; property. Gives a vlaue in the range 0.0 to 1.0 to align the title in the top of the frame.</p>
<p>See also Tickit::WidgetRole::Alignable.</p> <h2>TODO</h2>
<ul> <li>Specific pen for title. Layered on top of frame pen.</li> <li>Caption at the bottom of the frame as well. Identical to title.</li> <li>Consider if it's useful to provide accessors to apply extra padding inside the frame, surrounding the child window.</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
