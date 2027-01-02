---
title: "GD::Text::Wrap(3)"
name: "gd-text-wrap"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-text-wrap/"
description: "GD::Text::Wrap – Wrap strings in boxes"
---

<p>GD::Text::Wrap – Wrap strings in boxes</p> <h2>SYNOPSIS</h2>
<pre><code>  use GD;
  use GD::Text::Wrap;
  my $gd = GD::Image-&gt;new(800,600);
  # allocate colours, do other things.
  
  my $text = &lt;&lt;EOSTR;
  Lorem ipsum dolor sit amet, consectetuer adipiscing elit, 
  sed diam nonummy nibh euismod tincidunt ut laoreet dolore 
  magna aliquam erat volutpat.
  EOSTR
  
  my $wrapbox = GDTextWrap-&gt;new( $gd,
      line_space  =&gt; 4,
      color       =&gt; $black,
      text        =&gt; $text,
  );
  $wrapbox-&gt;set_font(gdMediumBoldFont);
  $wrapbox-&gt;set_font('arial', 12);
  $wrapbox-&gt;set(align =&gt; 'left', width =&gt; 120);
  $wrapbox-&gt;draw(10,140);
  $gd-&gt;rectangle($wrap_box-&gt;get_bounds(10,140), $color);</code></pre><h2>DESCRIPTION</h2>
<p>GD::Text::Wrap provides an object that draws a formatted paragraph of text in a box on a GD::Image canvas, using either a builtin GD font or a TrueType font.</p> <h2>METHODS</h2>
<p>This class doesn't inherit from GD::Text directly, but delegates most of its work to it (in fact to a GD::Text::Align object. That means that most of the GD::Text::Align methods are available for this class, specifically &quot;set_font&quot; and &quot;font_path&quot;. Other methods and methods with a different interface are described here:</p> <h3>GD::Text::Wrap-&gt;new( $gd_object, attribute =&gt; value, ... )</h3>
<p>Create a new object. The first argument to new has to be a valid GD::Image object. The other arguments will be passed to the <b>set()</b> method for initialisation of the attributes.</p> <h3>$wrapbox-&gt;set( attribute =&gt; value, ... )</h3>
<p>set the value for an attribute. Valid attributes are:</p>
<dl> 
<dt>width</dt> 
<dd>The width of the box to draw the text in. If unspecified, they will default to the width of the GD::Image object.</dd> 
<dt>line_space</dt> 
<dd>The number of pixels between lines. Defaults to 2.</dd> 
<dt>para_space, paragraph_space</dt> 
<dd>The number of extra pixels between paragraphs, above line_space. Defaults to 0.</dd> 
<dt>color, colour</dt> 
<dd>Synonyms. The colour to use when drawing the font. Will be initialised to the last colour in the GD object's palette.</dd> 
<dt>align, alignment</dt> 
<dd>Synonyms. One of 'justified' (the default), 'left', 'right' or 'center'.</dd> 
<dt>text</dt> 
<dd>The text to draw. This is the only attribute that you absolutely have to set.</dd> 
<dt>preserve_nl</dt> 
<dd>If set to a true value, newlines in the text will cause a line break. Note that lines will still be justified. If only one word appears on the line, it could get ugly. Defaults to 0.</dd>
</dl>
<p>As with the methods, attributes unknown to this class get delegated to the GD::Text::Align class.</p> <h3>$wrapbox-&gt;get( attribute );</h3>
<p>Get the current value of an attribute. All attributes mentioned under the set() method can be retrieved</p> <h3>$wrapbox-&gt;<b>get_bounds()</b></h3>
<p>Returns the bounding box of the box that will be drawn with the current attribute settings as a list. The values returned are the coordinates of the upper left and lower right corner.</p>

<pre>        ($left, $top, $right, $bottom) = $wrapbox-&gt;get_bounds();
</pre>
<p>Returns an empty list on error.</p>
<p>NOTE: The return list of this method may change in a future implementation that allows angled boxes.</p> <h3>$wrapbox-&gt;draw(x, y)</h3>
<p>Draw the box, with (x,y) as the top right corner. Returns the same values as the getbounds() method.</p>
<p>NOTE: The return list of this method may change in a future implementation that allows angled boxes.</p> <h2>NOTES</h2>
<p>As with all Modules for Perl: Please stick to using the interface. If you try to fiddle too much with knowledge of the internals of this module, you may get burned. I may change them at any time.</p>
<p>You can only use TrueType fonts with version of GD &gt; 1.20, and then only if compiled with support for this. If you attempt to do it anyway, you will get errors.</p>
<p>Even though this module lives in the GD::Text namespace, it is not a GD::Text. It does however delegate a lot of its functionality to a contained object that is one (GD::Text::Align).</p> <h2>BUGS</h2>
<p>None that I know of, but that doesn't mean much. There may be some problems with exotic fonts, or locales and character encodings that I am not used to.</p> <h2>TODO</h2>
<p>Angled boxes.</p>
<p>At the moment, the only bit of the box that is allowed to be unspecified and in fact must be unspecified, is the bottom. If there is enough need for it, I might implement more flexibility, in that that you need to only specify three of the four sides of the box, and the fourth will be calculated.</p>
<p>Automatic resizing of a TrueType font to fit inside a box when four sides are specified, or maybe some other nifty things.</p>
<p>More flexibility in the interface. Especially draw needs some thought.</p>
<p>More and better error handling.</p>
<p>Warnings for lines that are too long and stick out of the box. Warning for emptyish lines?</p> <h2>COPYRIGHT</h2>
<p>copyright 1999 Martien Verbruggen (mgjv@comdyn.com.au)</p> <h2>SEE ALSO</h2>
<p>GD, GD::Text, GD::Text::Align</p>
