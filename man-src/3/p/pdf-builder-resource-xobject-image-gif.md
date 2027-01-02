---
title: "PDF::Builder::Resource::XObject::Image::GIF(3)"
name: "pdf-builder-resource-xobject-image-gif"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-xobject-image-gif/"
description: "PDF::Builder::Resource::XObject::Image::GIF – Support routines for GIF image library"
---

<p>PDF::Builder::Resource::XObject::Image::GIF – Support routines for GIF image library</p>
<p>Inherits from PDF::Builder::Resource::XObject::Image</p> <h3>History</h3>
<p>GIF89a Specification: https://www.w3.org/Graphics/GIF/spec-gif89a.txt</p>
<p>A fairly thorough description of the GIF format may be found in &lt;http://giflib.sourceforge.net/whatsinagif/bits_and_bytes.html&gt;.</p>
<p>Code originally from PDF::Create, PDF::Image::GIFImage - GIF image support Author: Michael Gross &lt;mdgrosse@sboxtugraz.at&gt;</p> <h2>Supported Formats</h2>
<p>GIF87a and GIF89a headers are supported. The Image block (x2C) is supported.</p>
<p>The Graphic Control Extension block (x21 + xF9) is supported for transparency control. Animation is not supported.</p>
<p>The Comment Extension block (x21 + xFE), Plain Text Extension block (x21 + x01), and Application Extension block (x21 + xFF) are read, but ignored. Any other block or Extension block will be flagged as an error.</p>
<p>If given, Local Color Tables are read and used, supposedly permitting more than 256 colors to be used overall in the image (despite the 8 bit color table depth).</p> <h3>Options</h3>
<dl> 
<dt>notrans</dt> 
<dd>When defined and not 0, &quot;notrans&quot; suppresses the use of transparency if such is defined in the GIF file.</dd> 
<dt>name =&gt; 'string'</dt> 
<dd>This is the name you can give for the GIF image object. The default is Gxnnnn.</dd> 
<dt>multi</dt> 
<dd>When defined and not 0, &quot;multi&quot; continues processing past the end of the first Image Block. The old behavior, which is now the default, is to stop processing at the end of the first Image Block.</dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<pre>     PDF::Builder::Resource::XObject::Image::GIF-&gt;new()
</pre>

<p>Create an image object from a GIF input file. Remember that this should be invoked via the Builder.pm method!</p>
