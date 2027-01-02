---
title: "Text::Layout::PDFAPI2::ImageElement(3)"
name: "text-layout-pdfapi2-imageelement"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-layout-pdfapi2-imageelement/"
description: "Text::Layout::PDFAPI2::ImageElement – <img> element for PDF images"
---

<p>Text::Layout::PDFAPI2::ImageElement – &lt;img&gt; element for PDF images</p> <h2>DESCRIPTION</h2>
<p>This class implements support for an &quot;&lt;img&gt;&quot; element. It can be used to include inline images in marked-up texts.</p>
<p>The class provides the three mandatory methods according to the requirements of Text::Layout::ElementRole.</p>
<dl> 
<dt>parse</dt> 
<dd>To parse the &quot;&lt;img&gt;&quot; tag in marked-up text.</dd> 
<dt>bbox</dt> 
<dd>To provide the augmented bounding box for the image.</dd> 
<dt>render</dt> 
<dd>To render the image using one of the PDF::API2 compatible libraries.</dd>
</dl>
<p>An additional, overridable method <b>getimage()</b> is provided to actually produce the desired image object. See &quot;IMAGE PRODUCER&quot;</p> <h2>THE &quot;&lt;img&gt;&quot; ELEMENT</h2>
<pre>    &lt;img attributes /&gt;
</pre>
<p>Note that the &quot;&lt;img&gt;&quot; element must be self-closed, i.e., end with &quot;/&gt;&quot;.</p>
<p>The image is placed at the current location in the text and aligned on the baseline of the text. The image dimensions contribute to the resultant bounding box of the formatted text. See &quot;dx&quot; and &quot;dy&quot; below.</p>
<p>All attributes are key=value pairs. The value should (but need not) be enclosed in quotes.</p>
<p>Dimensional values may be a (fractional) number optionally postfixed by &quot;em&quot; or &quot;ex&quot;, or a percentage. A number indicates points. &quot;em&quot; values are multiplied by the current font size and &quot;ex&quot; values are multiplied by half the font size.</p>
<dl> 
<dt>&quot;src=&quot;<i>IMAGE</i></dt> 
<dd>Provides the source of the image. This can be the filename of a jpg, png or gif image.</dd> 
<dt>&quot;width=&quot;<i>NNN</i></dt> 
<dd>The desired width for the image. Dimensional. The image is scaled if necessary.</dd> 
<dt>&quot;height=&quot;<i>NNN</i></dt> 
<dd>The desired height for the image. Dimensional. The image is scaled if necessary.</dd> 
<dt>&quot;dx=&quot;<i>NNN</i></dt> 
<dd>A horizontal offset for the image, wrt. the current location in the text. Dimensional.</dd> 
<dt>&quot;dy=&quot;<i>NNN</i></dt> 
<dd>Same, but vertical. Positive amounts move up. <p>Note the direction is opposite to the Pango &quot;rise&quot;.</p> </dd> 
<dt>&quot;scale=&quot;<i>NNN</i></dt> 
<dd>A scaling factor, to be applied <i>after</i> width/height scaling. The value may be expressed as a percentage. <p>Independent horizontal and vertical scaling can be specified as two comma-separated scale values.</p> </dd> 
<dt>&quot;align=&quot;<i>XXX</i></dt> 
<dd>Align the image in the width given by &quot;w=&quot;<i>NNN</i>. <p>Possible alignments are &quot;left&quot;, &quot;center&quot;, and &quot;right&quot;.</p> </dd> 
<dt>&quot;bbox=&quot;<i>N</i></dt> 
<dd>If true, the actual bounding box of an object is used for placement. <p>By default the bounding box is only used to obtain the width and height.</p> <p>This attribute has no effect on image objects.</p> </dd> 
<dt>&quot;w=&quot;<i>NNN</i></dt> 
<dd>The advance width of the image. Dimensional. Default advance is the image width plus horizontal offset. This overrides the advance and may be zero.</dd> 
<dt>&quot;h=&quot;<i>NNN</i></dt> 
<dd>The advance height of the image. Dimensional. Default advance is the image height plus vertical offset. This overrides the advance and may be zero.</dd>
</dl> <h2>CONSTRUCTOR</h2>
<p>This class is usually instantiated in a Text::Layout register_element call:</p>

<pre>    $layout-&gt;register_element
      ( Text::Layout::PDFAPI2::ImageElement-&gt;new( pdf =&gt; $pdf ) );
</pre> <h2>IMAGE PRODUCER</h2>
<p>The image object is produced with a call to method <b>getimage()</b>, that can be overridden in a subclass. The method gets a hash ref as argument. This hash contains all the attributes and may be used for cacheing purposes.</p>
<p>For example,</p>

<pre>    method getimage ($fragment) {
        $fragment-&gt;{_img} //= $self-&gt;pdf-&gt;image($fragment-&gt;{src});
    }
</pre>
<p>An overridden <b>getimage()</b> may produce a PDF XObject instead of an image object. An XObject is treated similar to an image object, but is aligned according to its bounding box if attribute &quot;bbox&quot; is set to a <i>true</i> value, i.e., not zero.</p> <h2>SEE ALSO</h2>
<p>Text::Layout, PDF::API2, PDF::Builder.</p> <h2>AUTHOR</h2>
<p>Johan Vromans, &quot;&lt;JV at CPAN dot org&gt;&quot;</p> <h2>SUPPORT</h2>
<p>This class is part of &lt;Text::Layout&gt;.</p>
<p>Development takes place on GitHub: &lt;https://github.com/sciurius/perl-Text-Layout&gt;.</p>
<p>Please report any bugs or feature requests using the issue tracker for Text::Layout on GitHub.</p> <h2>LICENSE</h2>
<p>See Text::Layout.</p>
