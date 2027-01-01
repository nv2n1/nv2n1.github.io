---
title: "PDF::API2::Resource::CIDFont::CJKFont(3)"
name: "pdf-api2-resource-cidfont-cjkfont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-resource-cidfont-cjkfont/"
description: "PDF::API2::Resource::CIDFont::CJKFont – Deprecated base class for CJK fonts"
---

<p>PDF::API2::Resource::CIDFont::CJKFont – Deprecated base class for CJK fonts</p> <h2>DESCRIPTION</h2>
<p>This is not the CJK font support you are looking for. It dates back to the days when Unicode was young and poorly supported. PDFs created using this class are not portable.</p>
<p>Instead, use a regular TrueType or OpenType font that includes Unicode support and create your PDF normally:</p>

<pre>    use PDF::API2;
    use utf8;
    my $pdf = PDF::API2-&gt;new();
    my $font = $pdf-&gt;font('/path/to/font.ttf');
    my $page = $pdf-&gt;page();
    my $content = $page-&gt;text();
    $content-&gt;font($font, 24);
    # Chinese
    $content-&gt;translate(72, 72 * 9);
    $content-&gt;text('你好');
    # Japanese
    $content-&gt;distance(0, -72);
    $content-&gt;text('こんにちは');
    # Korean
    $content-&gt;distance(0, -72);
    $content-&gt;text('안녕하세요');
    $pdf-&gt;save('hello.pdf');
</pre>
<p>Note: The maintainer is not familiar with CJK languages and has deprecated this class based on his current understanding of Unicode and from reading many bug reports. If you are successfully using the CJK support from this class and think it should not be deprecated, please contact him to discuss.</p> <h2>DEPRECATED METHODS</h2>
<dl> 
<dt>$font = $class-&gt;new($pdf, $cjk_font_name, %options)</dt> 
<dd>Returns a CJK font object. The requested font will not be embedded in the PDF, so it will only be readable on computers that have the font installed. <p>Available fonts:</p> </dd>
</dl> <dl> 
<dt>Chinese (Traditional)</dt> 
<dd>Ming, Ming-Bold, Ming-Italic, and Ming-BoldItalic</dd> 
<dt>Chinese (Simplified)</dt> 
<dd>Song, Song-Bold, Song-Italic, and Song-BoldItalic</dd> 
<dt>Korean</dt> 
<dd>MyungJo, MyungJo-Bold, MyungJo-Italic, and MyungJo-BoldItalic</dd> 
<dt>Japanese (Mincho Serif)</dt> 
<dd>KozMin, KozMin-Bold, KozMin-Italic, and KozMin-BoldItalic</dd> 
<dt>Japanese (Gothic Sans Serif)</dt> 
<dd>KozGo, KozGo-Bold, KozGo-Italic, KozGo-BoldItalic</dd>
</dl> <p>If the text isn't UTF-8, include an &quot;-encode&quot; option with the encoding to be used.</p>
