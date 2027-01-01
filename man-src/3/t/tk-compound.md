---
title: "Tk::Compound(3)"
name: "tk-compound"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-compound/"
description: "Tk::Compound – Create multi-line compound images."
---

<p>Tk::Compound – Create multi-line compound images.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::Compound;
    $image = $widget-&gt;Compound(name,options);
    $image-&gt;Line(options);
    $image-&gt;Text(options);
    $image-&gt;Bitmap(options);
    $image-&gt;Image(options);
    $image-&gt;Space(options);</code></pre><h2>DESCRIPTION</h2>
<p>Compound image types can be used to create images that consists of multiple horizontal lines; each line is composed of a series of items (texts, bitmaps, images or spaces) arranged from left to right. Compound images are mainly used to embed complex drawings into widgets that support the <b>-image</b> option. As shown in the EXAMPLE section below, a compound image can be used to display a bitmap and a text string simutaneously in a Tk <b>Button</b> widget.</p>
<p>Compound images can only be used on windows on the same display as, and with the same pixel depth and visual as the <i>$widget</i><i></i> used to create them.</p> <h2>CREATING COMPOUND IMAGES</h2>
<p>Compounds are created using <i>$widget</i><i></i>-&gt;<b>Compound</b>. Compounds support the following <i>options</i>:</p>
<dl> 
<dt><b>-background</b> =&gt; <i>color</i></dt> 
<dd>Specifies the background color of the compound image. This color is also used as the default background color for the bitmap items in the compound image.</dd> 
<dt><b>-borderwidth</b> =&gt; <i>pixels</i></dt> 
<dd>Specifies a non-negative value indicating the width of the 3-D border drawn around the compound image.</dd> 
<dt><b>-font</b> =&gt; <i>font</i></dt> 
<dd>Specifies the default font for the text items in the compound image.</dd> 
<dt><b>-foreground</b> =&gt; <i>color</i></dt> 
<dd>Specifies the default foreground color for the bitmap and text items in the compound image.</dd> 
<dt><b>-padx</b> =&gt; <i>value</i></dt> 
<dd>Specifies a non-negative value indicating how much extra space to request for the compound image in the X-direction. The <i>value</i> may have any of the forms acceptable to <b><a href="/docs/linux/man/3-tk_getpixels/">Tk_GetPixels</a>(3)</b>.</dd> 
<dt><b>-pady</b> =&gt; <i>value</i></dt> 
<dd>Specifies a non-negative value indicating how much extra space to request for the compound image in the Y-direction.</dd> 
<dt><b>-relief</b> =&gt; <i>value</i></dt> 
<dd>Specifies the 3-D effect desired for the background of the compound image. Acceptable values are <b>raised</b>, <b>sunken</b>, <b>flat</b>, <b>ridge</b>, and <b>groove</b>.</dd> 
<dt><b>-showbackground</b> =&gt; <i>value</i></dt> 
<dd>Specifies whether the background and the 3D borders should be drawn. Must be a valid boolean value. By default the background is not drawn and the compound image appears to have a transparent background.</dd>
</dl> <h2>IMAGE COMMAND</h2>
<p>When a compound image is created, Tk also creates a new object. This object supports the <b>configure</b> and <b>cget</b> methods described in Tk::options which can be used to enquire and modify the options described above.</p>
<p>The object also supports the following methods:</p>
<dl> 
<dt><i>$compound</i><i></i>-&gt;<b>Line</b>?(<i>option =</i> value ...&gt;)?</dt> 
<dd>Creates a new line at the bottom of the compound image. Lines support the following <i>options</i>:</dd>
</dl> <dl> 
<dt><b>-anchor</b> value</dt> 
<dd>Specifies how the line should be aligned along the horizontal axis. When the values are <b>w</b>, <b>sw</b> or <b>nw</b>, the line is aligned to the left. When the values are <b>c</b>, <b>s</b> or <b>n</b>, the line is aligned to the middle. When the values are <b>e</b>, <b>se</b> or <b>ne</b>, the line is aligned to the right.</dd> 
<dt><b>-padx</b> =&gt; <i>value</i></dt> 
<dd>Specifies a non-negative value indicating how much extra space to request for this line in the X-direction.</dd>
</dl> 
<dl> 
<dt><i>$compound</i><i></i>-&gt;<i>Itemtype</i>?(<i>option =</i> value ...&gt;)?</dt> 
<dd>Creates a new item of the type <i>Itemtype</i> at the end of the last line of the compound image. All types of items support these following common <i>options</i>:</dd>
</dl> <dl> 
<dt><b>-anchor</b> value</dt> 
<dd>Specifies how the item should be aligned along the vertical axis. When the values are <b>n</b>, <b>nw</b> or <b>ne</b>, the item is aligned to the top of the line. When the values are <b>c</b>, <b>w</b> or <b>e</b>, the item is aligned to the middle of the line. When the values are <b>s</b>, <b>se</b> or <b>sw</b>, the item is aligned to the bottom of the line.</dd> 
<dt><b>-padx</b> =&gt; <i>value</i></dt> 
<dd>Specifies a non-negative value indicating how much extra space to request for this item in the X-direction.</dd> 
<dt><b>-pady</b> =&gt; <i>value</i></dt> 
<dd>Specifies a non-negative value indicating how much extra space to request for this item in the Y-direction.</dd> 
<dt><i>item-type</i> can be any of the following:</dt> 

</dl> 
<dl> 
<dt><i>$compound</i><i></i>-&gt;<b>Bitmap</b>?(<i>option =</i> value ...&gt;)?</dt> 
<dd>Creates a new bitmap item of at the end of the last line of the compound image. Additional <i>options</i> accepted by the bitmap type are:</dd>
</dl> <dl> 
<dt><b>-background</b> =&gt; <i>color</i></dt> 
<dd>Specifies the background color of the bitmap item.</dd> 
<dt><b>-bitmap</b> =&gt; <i>name</i></dt> 
<dd>Specifies a bitmap to display in this item, in any of the forms acceptable to <b><a href="/docs/linux/man/3-tk_getbitmap/">Tk_GetBitmap</a>(3)</b>.</dd> 
<dt><b>-foreground</b> =&gt; <i>color</i></dt> 
<dd>Specifies the foreground color of the bitmap item.</dd>
</dl> 
<dl> 
<dt><i>$compound</i><i></i>-&gt;<b>Image</b>?(<i>option =</i> value ...&gt;)?</dt> 
<dd>Creates a new image item of at the end of the last line of the compound image. Additional <i>options</i> accepted by the image type are:</dd>
</dl> <dl> 
<dt><b>-image</b> =&gt; <i>name</i></dt> 
<dd>Specifies an image to display in this item. <i>name</i> must have been created with the <b>image create</b> command.</dd>
</dl> 
<dl> 
<dt><i>$compound</i><i></i>-&gt;<b>Space</b>?(<i>option =</i> value ...&gt;)?</dt> 
<dd>Creates a new space item of at the end of the last line of the compound image. Space items do not display anything. They just acts as space holders that add additional spaces between items inside a compound image. Additional <i>options</i> accepted by the image type are:</dd>
</dl> <dl> 
<dt><b>-width</b> =&gt; <i>value</i></dt> 
<dd>Specifies the width of this space. The <i>value</i> may have any of the forms acceptable to <b><a href="/docs/linux/man/3-tk_getpixels/">Tk_GetPixels</a>(3)</b>.</dd> 
<dt><b>-height</b> =&gt; <i>value</i></dt> 
<dd>Specifies the height of this space. The <i>value</i> may have any of the forms acceptable to <b><a href="/docs/linux/man/3-tk_getpixels/">Tk_GetPixels</a>(3)</b>.</dd>
</dl> 
<dl> 
<dt><i>$compound</i><i></i>-&gt;<b>Text</b>?(<i>option =</i> value ...&gt;)?</dt> 
<dd>Creates a new text item of at the end of the last line of the compound image. Additional <i>options</i> accepted by the text type are:</dd>
</dl> <dl> 
<dt><b>-background</b> =&gt; <i>color</i></dt> 
<dd>Specifies the background color of the text item.</dd> 
<dt><b>-font</b> =&gt; <i>name</i></dt> 
<dd>Specifies the font to be used for this text item.</dd> 
<dt><b>-foreground</b> =&gt; <i>color</i></dt> 
<dd>Specifies the foreground color of the text item.</dd> 
<dt><b>-justify</b> <i>value</i></dt> 
<dd>When there are multiple lines of text displayed in a text item, this option determines how the lines line up with each other. <i>value</i> must be one of <b>left</b>, <b>center</b>, or <b>right</b>. <b>Left</b> means that the lines' left edges all line up, <b>center</b> means that the lines' centers are aligned, and <b>right</b> means that the lines' right edges line up.</dd> 
<dt><b>-text</b> =&gt; <i>string</i></dt> 
<dd>Specifies a text string to display in this text item.</dd> 
<dt><b>-underline</b> <i>value</i></dt> 
<dd>Specifies the integer index of a character to underline in the text item. 0 corresponds to the first character of the text displayed in the text item, 1 to the next character, and so on.</dd> 
<dt><b>-wraplength</b> <i>value</i></dt> 
<dd>This option specifies the maximum line length of the label string on this text item. If the line length of the label string exceeds this length, it is wrapped onto the next line, so that no line is longer than the specified length. The value may be specified in any of the standard forms for screen distances. If this value is less than or equal to 0 then no wrapping is done: lines will break only at newline characters in the text.</dd>
</dl>  <h2>EXAMPLE</h2>
<p>The following example creates a compound image with a bitmap and a text string and places this image into a <b>Button(n)</b> widget. Notice that the image must be created using the widget that it resides in.</p>

<pre>  my $b = $parent-&gt;Button;
  my $c = $b-&gt;Compound;
  $b-&gt;configure(-image =&gt; $c);
  $c-&gt;Line;
  $c-&gt;Bitmap(-bitmap =&gt; 'warning');
  $c-&gt;Space(-width =&gt; 8);
  $c-&gt;Text(-text =&gt; &quot;Warning&quot;, -underline =&gt; 0);
  $b-&gt;pack;
</pre> <h2>KEYWORDS</h2>
<p>image(n), Tix(n)</p>
