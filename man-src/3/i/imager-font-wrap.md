---
title: "Imager::Font::Wrap(3)"
name: "imager-font-wrap"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-font-wrap/"
description: "Imager::Font::Wrap – This is a simple text wrapper with options to control the layout of text within the line."
---

<pre>  Imager::Font::Wrap - simple wrapped text output
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Imager::Font::Wrap;
  my $img = Imager-&gt;new(xsize=&gt;$xsize, ysize=&gt;$ysize);
  my $font = Imager::Font-&gt;new(file=&gt;$fontfile);
  my $string = "..."; # text with or without newlines
  Imager::Font::Wrap-&gt;wrap_text( image  =&gt; $img,
                                 font   =&gt; $font,
                                 string =&gt; $string,
                                 x      =&gt; $left,
                                 y      =&gt; $top,
                                 width  =&gt; $width,
                                 .... );</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple text wrapper with options to control the layout of text within the line.</p>
<p>You can control the position, width and height of the text with the &quot;image&quot;, &quot;x&quot;, &quot;y&quot;, &quot;width&quot; and &quot;height&quot; options.</p>
<p>You can simply calculate space usage by setting &quot;image&quot; to &quot;undef&quot;, or set &quot;savepos&quot; to see how much text can fit within the given &quot;height&quot;.</p>
<dl> 
<dt><b>wrap_text()</b></dt> 
<dd>Draw word-wrapped text.</dd>
</dl> <ul> <li>&quot;x&quot;, &quot;y&quot; - The top-left corner of the rectangle the text is formatted into. Defaults to (0, 0).</li> <li>&quot;width&quot; - The width of the formatted text in pixels. Defaults to the horizontal gap between the top-left corner and the right edge of the image. If no image is supplied then this is required.</li> <li>&quot;height&quot; - The maximum height of the formatted text in pixels. Not required.</li> <li>&quot;savepos&quot; - The amount of text consumed (as a count of characters) will be stored into the scalar this refers to.  <pre>  my $pagenum = 1;
  my $string = &quot;...&quot;;
  my $font = ...;
  my $savepos;
  while (length $string) { 
    my $img = Imager-&gt;new(xsize=&gt;$xsize, ysize=&gt;$ysize);
    Imager::Font::Wrap-&gt;wrap_text(string=&gt;$string, font=&gt;$font, 
                                  image=&gt;$img, savepos =&gt; \$savepos)
      or die $img-&gt;errstr;
    $savepos &gt; 0
      or die &quot;Could not fit any text on page\n&quot;;
    $string = substr($string, $savepos);
    $img-&gt;write(file=&gt;&quot;page$pagenum.ppm&quot;);
  }
    </pre> </li> <li>&quot;image&quot; - The image to render the text to. Can be supplied as &quot;undef&quot; or not provided to simply calculate the bounding box.</li> <li>&quot;font&quot; - The font used to render the text. Required.</li> <li>&quot;size&quot; - The size to render the font in. Defaults to the size stored in the font object. Required if it isn't stored in the font object.</li> <li>&quot;string&quot; - The text to render. This can contain non-white-space, blanks (ASCII 0x20), and newlines. <p>Newlines must match /(?:\x0A\x0D?|\x0D\x0A?)/. White-space other than blanks and newlines are completely ignored.</p> </li> <li>&quot;justify&quot; <p>The way text is formatted within each line. Possible values include:</p> </li>
</ul> <ul> <li>&quot;left&quot; - left aligned against the left edge of the text box.</li> <li>&quot;right&quot; - right aligned against the right edge of the text box.</li> <li>&quot;center&quot; - centered horizontally in the text box.</li> <li>fill - all but the final line of the paragraph has spaces expanded so that the line fills from the left to the right edge of the text box.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;linegap&quot; - Gap between lines of text in pixels. This is in addition to the size from &quot;$font-&gt;font_height&quot;. Can be positive or negative. Default 0.</dd>
</dl> <p>Any other parameters are passed onto Imager::Font-&gt;<b>draw()</b>.</p>
<p>Returns a list:</p>

<pre>  ($left, $top, $right, $bottom)
</pre>
<p>which are the bounds of the space used to layout the text.</p>
<p>If &quot;height&quot; is set then this is the space used within that height.</p>
<p>You can use this to calculate the space required to format the text before doing it:</p>

<pre>  my ($left, $top, $right, $bottom) =
    Imager::Font::Wrap-&gt;wrap_text(string =&gt; $string,
                                  font   =&gt; $font,
                                  width  =&gt; $xsize);
  my $img = Imager-&gt;new(xsize=&gt;$xsize, ysize=&gt;$bottom);
  Imager::Font::Wrap-&gt;wrap_text(string =&gt; $string,
                                font   =&gt; $font,
                                width  =&gt; $xsize,
                                image  =&gt; $image);
</pre> <h2>BUGS</h2>
<p>Imager::Font can handle UTF-8 encoded text itself, but this module doesn't support that (and probably won't). This could probably be done with regex magic.</p>
<p>Currently ignores the &quot;sizew&quot; parameter, if you supply one it will be supplied to the <b>draw()</b> function and the text will be too short or too long for the &quot;width&quot;.</p>
<p>Uses a simplistic text model, which is why there's no hyphenation, and no tabs.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tony@develop-help.com&gt;</p> <h2>SEE ALSO</h2>
<p><b>Imager</b>(3), <b>Imager::Font</b>(3)</p>
