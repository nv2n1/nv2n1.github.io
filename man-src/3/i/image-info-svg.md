---
title: "Image::Info::SVG(3)"
name: "image-info-svg"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-info-svg/"
description: "Image::Info::SVG – SVG support for Image::Info"
---

<p>Image::Info::SVG – SVG support for Image::Info</p> <h2>SYNOPSIS</h2>
<pre><code> use Image::Info qw(image_info dim);
 my $info = image_info("image.svg");
 if (my $error = $info-&gt;{error}) {
     die "Can't parse image info: $error\n";
 }
 my $title = $info-&gt;{SVG_Title};
 my($w, $h) = dim($info);</code></pre><h2>DESCRIPTION</h2>
<p>This modules supplies the standard key names except for BitsPerSample, Compression, Gamma, Interlace, LastModificationTime, as well as:</p>
<dl> 
<dt>ImageDescription</dt> 
<dd>The image description, corresponds to &lt;desc&gt;.</dd> 
<dt>SVG_Image</dt> 
<dd>A scalar or reference to an array of scalars containing the URI's of embedded images (JPG or PNG) that are embedded in the image.</dd> 
<dt>SVG_StandAlone</dt> 
<dd>Whether or not the image is standalone.</dd> 
<dt>SVG_Title</dt> 
<dd>The image title, corresponds to &lt;title&gt;</dd> 
<dt>SVG_Version</dt> 
<dd>The URI of the DTD the image conforms to.</dd>
</dl> <h2>METHODS</h2> <h3><b>process_file()</b></h3>
<pre>        $info-&gt;process_file($source, $options);
</pre>
<p>Processes one file and sets the found info fields in the $info object.</p> <h2>FILES</h2>
<p>This module requires either XML::LibXML::Reader or XML::Simple.</p> <h2>COMPATIBILITY</h2>
<p>Previous versions (until Image-Info-1.28) used XML::Simple as the underlying parser. Since Image-Info-1.29 the default parser is XML::LibXML::Reader which is much more faster, memory-efficient, and does not rely on regular expressions for some aspects of XML parsing. If for some reason you need the old parser, you can force it by setting the variable @Image::Info::SVG::PREFER_MODULE as early as possible:</p>

<pre>    use Image::Info;
    @Image::Info::SVG::PREFER_MODULE = qw(Image::Info::SVG::XMLSimple Image::Info::SVG::XMLLibXMLReader);
</pre>
<p>The variable $Image::Info::SVG::USING_MODULE can be queried to see which parser is in use (after <b>Image::Info::SVG</b> is required).</p>
<p>Since 1.38_50 processing of XML external entities (XXE) is not done anymore for security reasons in both backends (<b>Image::Info::SVG::XMLLibXMLReader</b> and <b>Image::Info::SVG::XMLSimple</b>). Controlling XXE processing behavior in <b>XML::Simple</b> is not really possible (see &lt;https://rt.cpan.org/Ticket/Display.html?id=83794&gt;), so as a workaround the underlying SAX parser is fixed to XML::SAX::PurePerl which is uncapable of processing external entities — but unfortunately it is also a slow parser.</p> <h2>SEE ALSO</h2>
<p>Image::Info, XML::LibXML::Reader, XML::Simple, XML::SAX::PurePerl</p> <h2>NOTES</h2>
<p>For more information about SVG see &lt;http://www.w3.org/Graphics/SVG/&gt;</p>
<p>Random notes:</p>

<pre>  Colors
    # iterate over polygon,rect,circle,ellipse,line,polyline,text for style-&gt;stroke: style-&gt;fill:?
    #  and iterate over each of these within &lt;g&gt; too?! and recurse?!
    # append &lt;color&gt;'s
    # perhaps even deep recursion through &lt;svg&gt;'s?
  ColorProfile &lt;color-profile&gt;
  RenderingIntent ?
  requiredFeatures
  requiredExtensions
  systemLanguage
</pre> <h2>AUTHOR</h2>
<p>Jerrad Pierce &lt;belg4mit@mit.edu&gt;/&lt;webmaster@pthbb.org&gt; wrote the original code based on XML::Simple</p>
<p>Slaven Rezic &lt;srezic@cpan.org&gt; wrote the code using XML::LibXML::Reader</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
