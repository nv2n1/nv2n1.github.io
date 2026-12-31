---

title: "djvuxmlparser(1)"
name: "djvuxmlparser"
section: "1"
letter: "d"
url: "/docs/linux/man/1-djvuxmlparser/"
description: "djvutoxml, djvuxmlparser – DjVuLibre XML Tools."
---

<p>djvutoxml, djvuxmlparser – DjVuLibre XML Tools.</p>
 <h2>SYNOPSIS</h2>
<pre><code>djvutoxml [options] inputdjvufile [outputxmlfile]
djvuxmlparser [ -o djvufile ] inputxmlfile</code></pre><h2>DESCRIPTION</h2>
<p>The DjVuLibre XML Tools provide for editing the metadata, hyperlinks and hidden text associated with DjVu files. Unlike <b><a href="/docs/linux/man/1-djvused/">djvused</a></b>(1) the DjVuLibre XML Tools rely on the XML technology and can take advantage of XML editors and verifiers.</p>
 <h2>DJVUTOXML</h2>
<p>Program <b>djvutoxml</b> creates a XML file <i>outputxmlfile</i> containing a reference to the original DjVu document <i>inputdjvufile</i> as well as tags describing the metadata, hyperlinks, and hidden text associated with the DjVu file.</p>
<p>The following options are supported:</p>
<dl> 
<dt><b>--page </b><i>pagenum</i></dt> 
<dd>Select a page in a multi-page document. Without this option, <b>djvutoxml</b> outputs the XML corresponding to all pages of the document.</dd> 
<dt><b>--with-text</b></dt> 
<dd>Specifies the <b>HIDDENTEXT</b> element for each page should be included in the output. If specified without the <b>--with-anno</b> flag then the <b>--without-anno</b> is implied. If none of the <b>--with-text,</b> <b>--without-text,</b> <b>--with-anno,</b> or <b>--without-anno,</b> flags are specified, then the <b>--with-text</b> and <b>--with-anno</b> flags are implied.</dd> 
<dt><b>--without-text</b></dt> 
<dd>Specifies not to output the <b>HIDDENTEXT</b> element for each page. If specified without the <b>--without-anno</b> flag then the <b>--with-anno</b> flag is implied.</dd> 
<dt><b>--with-anno</b></dt> 
<dd>Specifies the area <b>MAP</b> element for each page should be included in the output. If specified without the <b>--with-text</b> flag then the <b>--without-text</b> flag is implied.</dd> 
<dt><b>--without-anno</b></dt> 
<dd>Specifies the area <b>MAP</b> element for each page should not be included in the output. If specified without the <b>--without-text</b> flag then the <b>--with-text</b> flag is implied.   </dd>
</dl> <h2>DJVUXMLPARSER</h2>
<p>Files produced by <b>djvutoxml</b> can then be modified using either a text editor or a XML editor. Program <b>djvuxmlparser</b> parses the XML file <i>inputxmlfile</i> in order to modify the metadata of the corresponding DjVu file.</p>
<dl> 
<dt><b>-o </b><i>djvufile</i></dt> 
<dd>In principle the target DjVu file is the file referenced by the <i>OBJECT</i> element of the XML file. This option provides the means to override the filename specified in the <i>OBJECT</i> element.  </dd>
</dl> <h2>DJVUXML DOCUMENT TYPE DEFINITION</h2>
<p>The document type definition file (DTD)</p>
<dl> 
 
<dd><b>/usr/share/djvu/pubtext/DjVuXML-s.dtd</b></dd>
</dl>
<p>defines the input and output of the DjVu XML tools.</p>
<p>The DjVuXML-s DTD is a simplification of the HTML DTD:</p>
<dl> 
 
<dd><b>http://www.w3c.org/TR/1998/REC-html40-19980424/sgml/dtd.html</b></dd>
</dl>
<p>with a few new attributes added specific to DjVu. Each of the specified pages of a DjVu document are represented as <b>OBJECT</b> elements within the <b>BODY</b> element of the XML file. Each <b>OBJECT</b> element may contain multiple <b>PARAM</b> elements to specify attributes like page name, resolution, and gamma factor. Each <b>OBJECT</b> element may also contain one <b>HIDDENTTEXT</b> element to specify the hidden text (usually generated with an OCR engine) within the DjVu page. In addition each <b>OBJECT</b> element may reference a single area <b>MAP</b> element which contains multiple <b>AREA</b> elements to represent all the hyperlink and highlight areas within the DjVu document.</p>
 <h2>   PARAM Elements</h2>
<p>Legal <b>PARAM</b> elements of a DjVu <b>OBJECT</b> include but are not limited to <b>PAGE</b> for specifying the page-name, <b>GAMMA</b> for specifying the gamma correction factor (normally 2.2), and <b>DPI</b> for specifying the page resolution.</p>
 <h2>   HIDDENTEXT Elements</h2>
<p>The <b>HIDDENTEXT</b> elements consists of nested elements of <b>PAGECOLUMNS,</b> <b>REGION,</b> <b>PARAGRAPH,</b> <b>LINE,</b> and <b>WORD.</b> The most deeply nested element specified, should specify the bounding coordinates of the element in top-down orientation. The body of the most deeply nested element should contain the text. Most DjVu documents use either <b>LINE</b> or <b>WORD</b> as the lowest level element, but any element is legal as the lowest level element. A white space is always added between <b>WORD</b> elements and a line feed is always added between <b>LINE</b> elements. Since languages such as Japanese do not use spaces between words, it is quite common for Asian OCR engines to use <b>WORD</b> as characters instead.</p>
 <h2>   MAP Elements</h2>
<p>The body of the <b>MAP</b> elements consist of <b>AREA</b> elements. In addition to the attributes listed in</p>
<dl> 
 
<dd><b>http://www.w3.org/TR/1998/REC-html40-19980424/struct/objects.html#edef-AREA</b>,</dd>
</dl>
<p>the attributes <b>bordertype</b>, <b>bordercolor</b>, <b>border</b>, and <b>highlight</b> have been added to specify border type, border color, border width, and highlight colors respectively. Legal values for each of these attributes are listed in the DjVuXML-s DTD. In addition, the shape <b>oval</b> has been added to the legal list of shapes. An oval uses a rectangular bounding box.</p>
 <h2>BUGS</h2>
<p>Perhaps it would have been better to use CC2 style sheets with standard HTML elements instead of defining the <b>HIDDENTEXT</b> element.</p>
 <h2>CREDITS</h2>
<p>The DjVu XML tools and DTD were written by Bill C. Riemers &lt;docbill@sourceforge.net&gt; and Fred Crary.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-djvu/">djvu</a></b>(1), <b><a href="/docs/linux/man/1-djvused/">djvused</a></b>(1), and <b><a href="/docs/linux/man/7-utf8/">utf8</a></b>(7).</p>
