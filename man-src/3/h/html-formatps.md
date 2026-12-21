---
title: "HTML::FormatPS(3)"
name: "html-formatps"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formatps/"
description: "HTML::FormatPS – Format HTML as PostScript"
---

<p>HTML::FormatPS – Format HTML as PostScript</p> <h2>VERSION</h2>
<p>version 2.16</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::TreeBuilder;
    $tree = HTML::TreeBuilder-&gt;new-&gt;parse_file("test.html");
    use HTML::FormatPS;
    $formatter = HTML::FormatPS-&gt;new(
        FontFamily =&gt; 'Helvetica',
        PaperSize  =&gt; 'Letter',
    );
    print $formatter-&gt;format($tree);</code></pre><p>Or, for short:</p><pre><code>    use HTML::FormatPS;
    print HTML::FormatPS-&gt;format_file(
        "test.html",
        'FontFamily' =&gt; 'Helvetica',
        'PaperSize'  =&gt; 'Letter',
    );</code></pre><h2>DESCRIPTION</h2>
<p>The HTML::FormatPS is a formatter that outputs PostScript code. Formatting of HTML tables and forms is not implemented.</p>
<p>HTML::FormatPS is built on top of HTML::Formatter and so further detail may be found in the documentation for HTML::Formatter.</p>
<p>You might specify the following parameters when constructing the formatter object (or when calling format_file or format_string):</p>
<dl> 
<dt>PaperSize</dt> 
<dd>What kind of paper should we format for. The value can be one of these: A3, A4, A5, B4, B5, Letter, Legal, Executive, Tabloid, Statement, Folio, 10x14, Quarto. <p>The default is &quot;A4&quot;.</p> </dd> 
<dt>PaperWidth</dt> 
<dd>The width of the paper, in points. Setting PaperSize also defines this value.</dd> 
<dt>PaperHeight</dt> 
<dd>The height of the paper, in points. Setting PaperSize also defines this value.</dd> 
<dt>LeftMargin</dt> 
<dd>The left margin, in points.</dd> 
<dt>RightMargin</dt> 
<dd>The right margin, in points.</dd> 
<dt>HorizontalMargin</dt> 
<dd>Both left and right margin at the same time. The default value is 4 cm.</dd> 
<dt>TopMargin</dt> 
<dd>The top margin, in points.</dd> 
<dt>BottomMargin</dt> 
<dd>The bottom margin, in points.</dd> 
<dt>VerticalMargin</dt> 
<dd>Both top and bottom margin at the same time. The default value is 2 cm,</dd> 
<dt>PageNo</dt> 
<dd>This parameter determines if we should put page numbers on the pages. The default value is true; so you have to set this value to 0 in order to suppress page numbers. (The &quot;No&quot; in &quot;PageNo&quot; means number/numero!)</dd> 
<dt>FontFamily</dt> 
<dd>This parameter specifies which family of fonts to use for the formatting. Legal values are &quot;Courier&quot;, &quot;Helvetica&quot; and &quot;Times&quot;. The default is &quot;Times&quot;.</dd> 
<dt>FontScale</dt> 
<dd>This is a scaling factor for all the font sizes. The default value is 1. <p>For example, if you want everything to be almost three times as large, you could set this to 2.7. If you wanted things just a bit smaller than normal, you could set it to .92.</p> </dd> 
<dt>Leading</dt> 
<dd>This option (pronounced &quot;ledding&quot;, not &quot;leeding&quot;) controls how much is space between lines. This is a factor of the font size used for that line. Default is 0.1 -- so between two 12-point lines, there will be 1.2 points of space.</dd> 
<dt>StartPage</dt> 
<dd>Assuming you have PageNo on, StartPage controls what the page number of the first page will be. By default, it is 1. So if you set this to 87, the first page would say &quot;87&quot; on it, the next &quot;88&quot;, and so on.</dd> 
<dt>NoProlog</dt> 
<dd>If this option is set to a true value, HTML::FormatPS will make a point of <i>not</i> emitting the PostScript prolog before the document. By default, this is off, meaning that HTML::FormatPS <i>will</i> emit the prolog. This option is of interest only to advanced users.</dd> 
<dt>NoTrailer</dt> 
<dd>If this option is set to a true value, HTML::FormatPS will make a point of <i>not</i> emitting the PostScript trailer at the end of the document. By default, this is off, meaning that HTML::FormatPS <i>will</i> emit the bit of PostScript that ends the document. This option is of interest only to advanced users.</dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $formatter = FormatterClass-&gt;new(
        option1 =&gt; value1, option2 =&gt; value2, ...
    );
</pre>
<p>This creates a new formatter object with the given options.</p> <h2>SEE ALSO</h2>
<p>HTML::Formatter</p> <h2>ISSUES</h2>
<dl> 
<dt>•</dt> 
<dd>Output is in ISO Latin1 format. The underlying HTML parsers tend to now work in Unicode (perl native) code points. There is an impedance mismatch between these, which may give issues with complex characters within HTML.</dd>
</dl> <h2>TO DO</h2>
<ul> <li>Support for some more character styles, notably including: strike-through, underlining, superscript, and subscript.</li> <li>Support for Unicode.</li> <li>Support for Win-1252 encoding, since that's what most people mean when they use characters in the range 0x80-0x9F in HTML.</li> <li>And, if it's ever even reasonably possible, support for tables.</li>
</ul>
<p>I would welcome email from people who can help me out or advise me on the above.</p> <h2>AUTHORS</h2>
<ul> <li>Nigel Metheringham &lt;nigelm@cpan.org&gt;</li> <li>Sean M Burke &lt;sburke@cpan.org&gt;</li> <li>Gisle Aas &lt;gisle@ActiveState.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Nigel Metheringham, 2002-2005 Sean M Burke, 1999-2002 Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
