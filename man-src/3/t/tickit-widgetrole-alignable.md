---
title: "Tickit::WidgetRole::Alignable(3)"
name: "tickit-widgetrole-alignable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widgetrole-alignable/"
description: "\"Tickit::WidgetRole::Alignable\" – implement widgets with adjustable alignment"
---

<p>&quot;Tickit::WidgetRole::Alignable&quot; – implement widgets with adjustable alignment</p> <h2>DESCRIPTION</h2>
<p>Mixing this parametric role into a Tickit::Widget subclass adds behaviour to implement alignment of content within a possibly-larger space.</p> <h2>METHODS</h2>
<p>The following methods are provided parametrically on the caller package when the module is imported by</p>

<pre>   use Tickit::WidgetRole::Alignable
      name    =&gt; NAME,
      style   =&gt; STYLE,
      reshape =&gt; RESHAPE;
</pre>
<p>The parameters are</p>
<dl> 
<dt>name =&gt; STRING</dt> 
<dd>Optional. The name to use for &quot;NAME&quot; in the following generated methods. Defaults to 'align' if not provided.</dd> 
<dt>dir =&gt; &quot;h&quot; or &quot;v&quot;</dt> 
<dd>Optional. The direction, horizontal or vertical, that the alignment represents. Used to parse symbolic names into fractions. Defaults to 'h' if not provided.</dd> 
<dt>reshape =&gt; BOOL</dt> 
<dd>Optional. If true, the widget will be reshaped after the value has been set by calling the &quot;reshape&quot; method. If false or absent then it will just be redrawn by calling &quot;redraw&quot;.</dd>
</dl> <h3><i>NAME</i></h3>
<pre>   $align = $widget-&gt;NAME;
</pre>
<p>Return the current alignment value</p> <h3>set_<i>NAME</i></h3>
<pre>   $widget-&gt;set_NAME( $value );
</pre>
<p>Set the new alignment value</p>
<p>Gives a value in the range from 0.0 to 1.0 to align the content display within the window.</p>
<p>For vertical direction alignments, the symbolic values &quot;top&quot;, &quot;middle&quot; and &quot;bottom&quot; can be supplied instead of 0.0, 0.5 and 1.0 respectively.</p>
<p>For horizontal direction alignments, the symbolic values &quot;left&quot;, &quot;centre&quot; and &quot;right&quot; can be supplied instead of 0.0, 0.5 and 1.0 respectively.</p> <h3>_<i>NAME</i>_allocation</h3>
<pre>   ( $before, $alloc, $after ) = $widget-&gt;_NAME_allocation( $value, $total );
</pre>
<p>Returns a list of three integers created by aligning the $value to the given alignment position within the $total. See also &quot;align&quot; in Tickit::Utils.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
