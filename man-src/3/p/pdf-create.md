---
title: "PDF::Create(3)"
name: "pdf-create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-create/"
description: "PDF::Create – Create PDF files."
---

<p>PDF::Create – Create PDF files.</p> <h2>VERSION</h2>
<p>Version 1.46</p> <h2>DESCRIPTION</h2>
<p>&quot;PDF::Create&quot; allows you to create PDF document using a number of primitives.The result is as a PDF file or stream. PDF stands for Portable Document Format.</p>
<p>Documents can have several pages, a table of content, an information section and many other PDF elements.</p> <h2>SYNOPSIS</h2>
<p>"PDF::Create" provides an easy module to create PDF output from your perl script. It is designed to be easy to use and simple to install and maintain. It provides a couple of subroutines to handle text, fonts, images and drawing primitives. Simple documents are easy to create with the supplied routines.</p><p>In addition to be reasonable simple "PDF::Create" is written in pure Perl and has no external dependencies (libraries, other modules, etc.). It should run on any platform where perl is available.</p><p>For complex stuff some understanding of the underlying Postscript/PDF format is necessary. In this case it might be better go with the more complete PDF::API2 modules to gain more features at the expense of a steeper learning curve.</p><p>Example PDF creation with "PDF::Create" (see PDF::Create::Page for details of methods available on a page):</p><pre><code>    use strict; use warnings;
    use PDF::Create;
    my $pdf = PDF::Create-&gt;new(
        'filename'     =&gt; 'sample.pdf',
        'Author'       =&gt; 'John Doe',
        'Title'        =&gt; 'Sample PDF',
        'CreationDate' =&gt; [ localtime ]
    );
    # Add a A4 sized page
    my $root = $pdf-&gt;new_page('MediaBox' =&gt; $pdf-&gt;get_page_size('A4'));
    # Add a page which inherits its attributes from $root
    my $page1 = $root-&gt;new_page;
    # Prepare a font
    my $font = $pdf-&gt;font('BaseFont' =&gt; 'Helvetica');
    # Prepare a Table of Content
    my $toc = $pdf-&gt;new_outline('Title' =&gt; 'Title Page', 'Destination' =&gt; $page1);
    # Write some text
    $page1-&gt;stringc($font, 40, 306, 426, 'PDF::Create');
    $page1-&gt;stringc($font, 20, 306, 396, "version $PDF::Create::VERSION");
    $page1-&gt;stringc($font, 20, 306, 300, 'by John Doe &lt;john.doe@example.com&gt;');
    # Add another page
    my $page2 = $root-&gt;new_page;
    # Draw some lines
    $page2-&gt;line(0, 0,   592, 840);
    $page2-&gt;line(0, 840, 592, 0);
    $page2-&gt;string($font, 20, 50, 400, "default á é í ó ú ñ  Á É Í Ó Ú Ñ ¿ ¡ a e i o u n'");
    $page2-&gt;string_underline($font, 20, 50, 400, "default á é í ó ú ñ  Á É Í Ó Ú Ñ ¿ ¡ a e i o u n'");
    use utf8;
    $page2-&gt;string($font, 20, 50, 350, "use utf8 á é í ó ú ñ  Á É Í Ó Ú Ñ ¿ ¡ a e i o u n'");
    $page2-&gt;string_underline($font, 20, 50, 350, "use utf8 á é í ó ú ñ  Á É Í Ó Ú Ñ ¿ ¡ a e i o u n'");
    no utf8;
    $page2-&gt;string($font, 20, 50, 300, "no utf8 á é í ó ú ñ  Á É Í Ó Ú Ñ ¿ ¡ a e i o u n'");
    $page2-&gt;string_underline($font, 20, 50, 300, "no utf8 á é í ó ú ñ  Á É Í Ó Ú Ñ ¿ ¡ a e i o u n'");
    $toc-&gt;new_outline('Title' =&gt; 'Second Page', 'Destination' =&gt; $page2);
    # Close the file and write the PDF
    $pdf-&gt;close;</code></pre><h2>CONSTRUCTOR</h2>
<p>The method new(%params) create a new pdf structure for your PDF. It returns an object handle which can be used to add more stuff to the PDF. The parameter keys to the constructor are detailed as below:</p>

<pre>    +--------------+------------------------------------------------------------+
    | Key          | Description                                                |
    +--------------+------------------------------------------------------------+
    |              |                                                            |
    | filename     | Destination file that will contain resulting PDF or '-' for|
    |              | stdout. If neither filename or fh are specified, the       |
    |              | content will be stored in memory and returned when calling |
    |              | close().                                                   |
    |              |                                                            |
    | fh           | Already opened filehandle that will contain resulting PDF. |
    |              | See comment above regarding close().                       |
    |              |                                                            |
    | Version      | PDF Version to claim, can be 1.0 to 1.3 (default: 1.       |
    |              |                                                            |
    | PageMode     | How the document should appear when opened.Possible values |
    |              | UseNone (Default), UseOutlines, UseThumbs and FullScreen   |
    |              |                                                            |
    | Author       | The name of the person who created this document.          |
    |              |                                                            |
    | Creator      | If the document was converted into a PDF document from     |
    |              | another form, this is the name of the application that     |
    |              | created the document.                                      |
    |              |                                                            |
    | Title        | The title of the document.                                 |
    |              |                                                            |
    | Subject      | The subject of the document.                               |
    |              |                                                            |
    | Keywords     | Keywords associated with the document.                     |
    |              |                                                            |
    | CreationDate | The date the document was created.This is passed as an     |
    |              | anonymous array in the same format as localtime returns.   |
    |              |                                                            |
    | Debug        | The debug level, defaults to 0. It can be any positive     |
    |              | integers.                                                  |
    |              |                                                            |
    +--------------+------------------------------------------------------------+
</pre>
<p>Example:</p>

<pre>    my $pdf = PDF::Create-&gt;new(
        'filename'     =&gt; 'sample.pdf',
        'Version'      =&gt; 1.2,
        'PageMode'     =&gt; 'UseOutlines',
        'Author'       =&gt; 'John Doe',
        'Title'        =&gt; 'My Title',
        'CreationDate' =&gt; [ localtime ]
    );
</pre>
<p>If you are writing a CGI you can send your PDF on the fly to stdout / directly to the browser using '-' as filename.</p>
<p>CGI Example:</p>

<pre>  use CGI;
  use PDF::Create;
  print CGI::header(-type =&gt; 'application/x-pdf', -attachment =&gt; 'sample.pdf');
  my $pdf = PDF::Create-&gt;new(
      'filename'     =&gt; '-',
      'Author'       =&gt; 'John Doe',
      'Title'        =&gt; 'My title',
      'CreationDate' =&gt; [ localtime ]
  );
</pre> <h2>METHODS</h2> <h3>new_page(%params)</h3>
<p>Add a page to the document using the given parameters. &quot;new_page&quot; must be called first to initialize a root page, used as model for further pages.Returns a handle to the newly created page. Parameters can be:</p>

<pre>    +-----------+---------------------------------------------------------------+
    | Key       | Description                                                   |
    +-----------+---------------------------------------------------------------+
    |           |                                                               |
    | Parent    | The parent of this page in the pages tree.This is page object.|
    |           |                                                               |
    | Resources | Resources required by this page.                              |
    |           |                                                               |
    | MediaBox  | Rectangle specifying the natural size of the page,for example |
    |           | the dimensions of an A4 sheet of paper. The coordinates are   |
    |           | measured in default user space units It must be the reference |
    |           | of 4 values array.You can use C&lt;get_page_size&gt; to get to get  |
    |           | the size of standard paper sizes.C&lt;get_page_size&gt; knows about |
    |           | A0-A6, A4L (landscape), Letter, Legal, Broadsheet, Ledger,    |
    |           | Tabloid, Executive and 36x36.                                 |
    | CropBox   | Rectangle specifying the default clipping region for the page |
    |           | when displayed or printed. The default is the value of the    |
    |           | MediaBox.                                                     |
    |           |                                                               |
    | ArtBox    | Rectangle specifying  an area  of the page to be used when    |
    |           | placing PDF content into another application. The default is  |
    |           | the value of the CropBox. [PDF 1.3]                           |
    |           |                                                               |
    | TrimBox   | Rectangle specifying the  intended finished size of the page  |
    |           | (for example, the dimensions of an A4 sheet of paper).In some |
    |           | cases,the MediaBox will be a larger rectangle, which includes |
    |           | printing instructions, cut marks or other content.The default |
    |           | is the value of the CropBox. [PDF 1.3].                       |
    |           |                                                               |
    | BleedBox  | Rectangle specifying the region to which all page content     |
    |           | should be clipped if the page is being output in a production |
    |           | environment. In such environments, a bleed area is desired,   |
    |           | to accommodate physical limitations of cutting, folding, and  |
    |           | trimming  equipment. The actual  printed page may  include    |
    |           | printer's marks that fall outside the bleed box. The default  |
    |           | is the value of the CropBox.[PDF 1.3]                         |
    |           |                                                               |
    | Rotate    | Specifies the number of degrees the page should be rotated    |
    |           | clockwise when it is displayed or printed. This value must be |
    |           | zero (the default) or a multiple of 90. The entire page,      |
    |           | including contents is rotated.                                |
    |           |                                                               |
    +-----------+---------------------------------------------------------------+
</pre>
<p>Example:</p>

<pre>    my $a4 = $pdf-&gt;new_page( 'MediaBox' =&gt; $pdf-&gt;get_page_size('A4') );
    my $page1 = $a4-&gt;new_page;
    $page1-&gt;string($f1, 20, 306, 396, &quot;some text on page 1&quot;);
    my $page2 = $a4-&gt;new_page;
    $page2-&gt;string($f1, 20, 306, 396, &quot;some text on page 2&quot;);
</pre> <h3>font(%params)</h3>
<p>Prepare a font using the given arguments. This font will be added to the document only if it is used at least once before the close method is called.Parameters are listed below:</p>

<pre>    +----------+----------------------------------------------------------------+
    | Key      | Description                                                    |
    +----------+----------------------------------------------------------------+
    | Subtype  | Type of font. PDF defines some types of fonts. It must be one  |
    |          | of the predefined type Type1, Type3, TrueType or Type0.In this |
    |          | version, only Type1 is supported. This is the default value.   |
    |          |                                                                |
    | Encoding | Specifies the  encoding  from which the new encoding differs.  |
    |          | It must be one of the predefined encodings MacRomanEncoding,   |
    |          | MacExpertEncoding or WinAnsiEncoding. In this version, only    |
    |          | WinAnsiEncoding is supported. This is the default value.       |
    |          |                                                                |
    | BaseFont | The PostScript name of the font. It can be one of the following|
    |          | base fonts: Courier, Courier-Bold, Courier-BoldOblique,        |
    |          | Courier-Oblique, Helvetica, Helvetica-Bold,                    |
    |          | Helvetica-BoldOblique, Helvetica-Oblique, Times-Roman,         |
    |          | Times-Bold, Times-Italic, Times-BoldItalic or Symbol.          |
    +----------+----------------------------------------------------------------+
</pre>
<p>The ZapfDingbats font is not supported in this version.Default font is Helvetica.</p>

<pre>    my $f1 = $pdf-&gt;font('BaseFont' =&gt; 'Helvetica');
</pre> <h3>new_outline(%params)</h3>
<p>Adds an outline to the document using the given parameters. Return the newly created outline. Parameters can be:</p>

<pre>    +-------------+-------------------------------------------------------------+
    | Key         | Description                                                 |
    +-------------+-------------------------------------------------------------+
    |             |                                                             |
    | Title       | The title of the outline. Mandatory.                        |
    |             |                                                             |
    | Destination | The Destination of this outline item. In this version,it is |
    |             | only possible to give a page as destination. The default    |
    |             | destination is the current page.                            |
    |             |                                                             |
    | Parent      | The parent of this outline in the outlines tree. This is an |
    |             | outline object. This way you represent the tree of your     |
    |             | outlines.                                                   |
    |             |                                                             |
    +-------------+-------------------------------------------------------------+
</pre>
<p>Example:</p>

<pre>    my $outline = $pdf-&gt;new_outline('Title' =&gt; 'Item 1');
    $pdf-&gt;new_outline('Title' =&gt; 'Item 1.1', 'Parent' =&gt; $outline);
    $pdf-&gt;new_outline('Title' =&gt; 'Item 1.2', 'Parent' =&gt; $outline);
    $pdf-&gt;new_outline('Title' =&gt; 'Item 2');
</pre> <h3>get_page_size($name)</h3>
<p>Returns the size of standard paper used for MediaBox-parameter of &quot;new_page&quot;. &quot;get_page_size&quot; has one optional parameter to specify the paper name. Possible values are a0-a6, a4l,letter,broadsheet,ledger,tabloid,legal,executive and 36x36. Default is a4.</p>

<pre>    my $root = $pdf-&gt;new_page( 'MediaBox' =&gt; $pdf-&gt;get_page_size('A4') );
</pre> <h3>version($number)</h3>
<p>Set and return version number. Valid version numbers are 1.0, 1.1, 1.2 and 1.3.</p> <h3>close(%params)</h3>
<p>Close does the work of creating the PDF data from the objects collected before. You must call close() after you have added all the contents as most of the real work building the PDF is performed there. If omit calling close you get no PDF output. Returns the raw content of the PDF. If &quot;fh&quot; was provided when creating object of &quot;PDF::Create&quot; then it does not try to close the file handle. It is, therefore, advised you call flush() rather than close().</p> <h3><b>flush()</b></h3>
<p>Generate the PDF content and returns the raw content as it is.</p> <h3>reserve($name, $type)</h3>
<p>Reserve the next object number for the given object type.</p> <h3>add_comment($message)</h3>
<p>Add comment to the document.The string will show up in the PDF as postscript-style comment:</p>

<pre>    % this is a postscript comment
</pre> <h3>annotation(%params)</h3>
<p>Adds an annotation object, for the time being we only do the 'Link' - 'URI' kind This is a sensitive area in the PDF document where text annotations are shown or links launched. &quot;PDF::Create&quot; only supports URI links at this time.</p>
<p>URI links have two components,the text or graphics object and the area where the mouseclick should occur.</p>
<p>For the object to be clicked on you'll use standard text of drawing methods. To define the click-sensitive area and the destination URI.</p>
<p>Example:</p>

<pre>    # Draw a string and underline it to show it is a link
    $pdf-&gt;string($f1, 10, 450, 200, 'http://www.cpan.org');
    my $line = $pdf-&gt;string_underline($f1, 10, 450, 200, 'http://www.cpan.org');
    # Create the hot area with the link to open on click
    $pdf-&gt;annotation(
        Subtype =&gt; 'Link',
        URI     =&gt; 'http://www.cpan.org',
        x       =&gt; 450,
        y       =&gt; 200,
        w       =&gt; $l,
        h       =&gt; 15,
        Border  =&gt; [0,0,0]
    );
</pre>
<p>The point (x, y) is the bottom left corner of the rectangle containing hotspot rectangle, (w, h) are the width and height of the hotspot rectangle. The Border describes the thickness of the border surrounding the rectangle hotspot.</p>
<p>The function &quot;string_underline&quot; returns the width of the string, this can be used directly for the width of the hotspot rectangle.</p> <h3>image($filename)</h3>
<p>Prepare an XObject (image) using the given arguments. This image will be added to the document if it is referenced at least once before the close method is called. In this version GIF,interlaced GIF and JPEG is supported. Usage of interlaced GIFs are slower because they are decompressed, modified and compressed again. The gif support is limited to images with a LZW minimum code size of 8. Small images with few colors can have a smaller minimum code size and will not work. If you get errors regarding JPEG compression, then the compression method used in your JPEG file is not supported by &quot;PDF::Image::JPEG&quot;. Try resaving the JPEG file with different compression options (for example, disable progressive compression).</p>
<p>Example:</p>

<pre>    my $img = $pdf-&gt;image('image.jpg');
    $page-&gt;image(
        image  =&gt; $img,
        xscale =&gt; 0.25, # scale image for better quality
        yscale =&gt; 0.25,
        xpos   =&gt; 50,
        ypos   =&gt; 60,
        xalign =&gt; 0,
        yalign =&gt; 2,
    );
</pre> <h3><b>get_data()</b></h3>
<p>If you did not ask the $pdf object to write its output to a file, you can pick up the pdf code by calling this method. It returns a big string. You need to call &quot;close&quot; first.</p> <h2>LIMITATIONS</h2>
<p>&quot;PDF::Create&quot; comes with a couple of limitations or known caveats:</p> <h3>PDF Size / Memory</h3>
<p>Unless using a filehandle, &quot;PDF::Create&quot; assembles the entire PDF in memory. If you create very large documents on a machine with a small amount of memory your program can fail because it runs out of memory. If using a filehandle, data will be written immediately to the filehandle after each method.</p> <h3>Small GIF images</h3>
<p>Some gif images get created with a minimal lzw code size of less than 8. &quot;PDF::Create&quot; can not decode those and they must be converted.</p> <h2>SUPPORT</h2>
<p>I support &quot;PDF::Create&quot; in my spare time between work and family, so the amount of work I put in is limited.</p>
<p>If you experience a problem make sure you are at the latest version first many of things have already been fixed.</p>
<p>Please register bug at the CPAN bug tracking system at &lt;http://rt.cpan.org&gt; or send email to &quot;bug-PDF-Create [at] rt.cpan.org&quot;</p>
<p>Be sure to include the following information:</p>
<dl> 
<dt>- PDF::Create Version you are running</dt> 
 
<dt>- Perl version (perl -v)</dt> 
 
<dt>- Operating System vendor and version</dt> 
 
<dt>- Details about your operating environment that might be related to the issue being described</dt> 
 
<dt>- Exact cut and pasted error or warning messages</dt> 
 
<dt>- The shortest, clearest code you can manage to write which reproduces the bug described.</dt> 

</dl>
<p>I appreciate patches against the latest released version of &quot;PDF::Create&quot; which fix the bug.</p>
<p><b>Feature request</b> can be submitted like bugs. If you provide patch for a feature which does not go against the &quot;PDF::Create&quot; philosophy (keep it simple) then you have a good chance for it to be accepted.</p> <h2>SEE ALSO</h2>
<p>Adobe PDF &lt;http://www.adobe.com/devnet/pdf/pdf_reference.html&gt;</p>
<p>PDF::Labels Routines to produce formatted pages of mailing labels in PDF, uses PDF::Create internally.</p>
<p>PDF::Haru Perl interface to Haru Free PDF Library.</p>
<p>PDF::EasyPDF PDF creation from a one-file module, similar to PDF::Create.</p>
<p>PDF::CreateSimple Yet another PDF creation module</p>
<p>PDF::Report A wrapper written for PDF::API2.</p> <h2>AUTHORS</h2>
<p>Fabien Tassin</p>
<p>GIF and JPEG-support: Michael Gross (info@mdgrosse.net)</p>
<p>Maintenance since 2007: Markus Baertschi (markus@markus.org)</p>
<p>Currently maintained by Mohammad S Anwar (MANWAR) &quot;&lt;mohammad.anwar at yahoo.com&gt;&quot;</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/manwar/pdf-create&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 1999-2001,Fabien Tassin.All rights reserved.It may be used and modified freely, but I do request that this copyright notice remain attached to the file. You may modify this module as you wish,but if you redistribute a modified version , please attach a note listing the modifications you have made.</p>
<p>Copyright 2007 Markus Baertschi</p>
<p>Copyright 2010 Gary Lieberman</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and / or modify it under the same terms as Perl 5.6.0.</p>
