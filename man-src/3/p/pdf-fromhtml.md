---
title: "PDF::FromHTML(3)"
name: "pdf-fromhtml"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml/"
description: "PDF::FromHTML – Convert HTML documents to PDF"
---

<p>PDF::FromHTML – Convert HTML documents to PDF</p> <h2>SYNOPSIS</h2>
<pre><code>    my $pdf = PDF::FromHTML-&gt;new( encoding =&gt; 'utf-8' );
    # Loading from a file:
    $pdf-&gt;load_file('source.html');
    # Or from a scalar reference:
    # $pdf-&gt;load_file(\$input);
    # Perform the actual conversion:
    $pdf-&gt;convert(
        # With PDF::API2, font names such as 'traditional' also works
        Font        =&gt; 'font.ttf',
        LineHeight  =&gt; 10,
        Landscape   =&gt; 1,
    );
    # Write to a file:
    $pdf-&gt;write_file('target.pdf');
    # Or to a scalar reference:
    # $pdf-&gt;write_file(\$output);</code></pre><h2>DESCRIPTION</h2>
<p>This module transforms HTML into PDF, using an assortment of XML transformations implemented in PDF::FromHTML::Twig.</p>
<p>There is also a command-line utility, html2pdf.pl, that comes with this distribution.</p> <h2>PUBLIC METHODS</h2> <h3>convert(%params)</h3>
<p>Convert the loaded file to PDF. Valid parameters are:</p>

<pre>    PageWidth         640
    PageResolution    540
    FontBold          'HelveticaBold'
    FontOblique       'HelveticaOblique'
    FontBoldOblique   'HelveticaBoldOblique'
    LineHeight        12
    FontUnicode       'Helvetica'
    Font              (same as FontUnicode)
    PageSize          'A4'
    Landscape         0
</pre> <h2>HINTS &amp; TIPS</h2> <h3>&lt;img&gt; tags</h3>
<p>Add the height and width attributes if you are creating the source HTML, it keeps PDF::FromHTML from having to open and read the source image file to get the real size. Less file I/O means faster processing.</p> <h2>CAVEATS</h2>
<p>Although <b>PDF::FromHTML</b> will work with both HTML and XHTML formats, it is not designed to utilise CSS.</p>
<p>This means any HTML using external or inline CSS for design and layout, including but not limited to: images, backgrounds, colours, fonts etc... will not be converted into the PDF.</p>
<p>To get an idea of the likely resulting PDF, you may wish to use an non-CSS capable browser for testing first.</p>
<p>There is currently no plan to adapt this module to utilise CSS. (Patches welcome, though!)</p> <h2>SEE ALSO</h2>
<p>html2pdf.pl is a simple command-line interface to this module.</p>
<p>PDF::FromHTML::Twig, PDF::Template, XML::Twig.</p> <h2>CONTRIBUTORS</h2>
<p>Charleston Software Associates &lt;info@charletonsw.com&gt;</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>CC0 1.0 Universal</h2>
<p>To the extent possible under law, 唐鳳 has waived all copyright and related or neighboring rights to PDF-FromHTML.</p>
<p>This work is published from Taiwan.</p>
<p>&lt;http://creativecommons.org/publicdomain/zero/1.0&gt;</p>
