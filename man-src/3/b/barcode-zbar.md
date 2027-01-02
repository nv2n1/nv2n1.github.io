---
title: "Barcode::ZBar(3)"
name: "barcode-zbar"
section: "3"
letter: "b"
url: "/docs/linux/man/3-barcode-zbar/"
description: "Barcode::ZBar – Perl interface to the ZBar Barcode Reader"
---

<p>Barcode::ZBar – Perl interface to the ZBar Barcode Reader</p> <h2>SYNOPSIS</h2>
<p>setup:</p><pre><code>    use Barcode::ZBar;
    
    my $reader = Barcode::ZBar::Processor-&gt;new();
    $reader-&gt;init();
    $reader-&gt;set_data_handler(\&amp;my_handler);</code></pre><p>scan an image:</p><pre><code>    my $image = Barcode::ZBar::Image-&gt;new();
    $image-&gt;set_format('422P');
    $image-&gt;set_size(114, 80);
    $image-&gt;set_data($raw_bits);
    $reader-&gt;process_image($image);</code></pre><p>scan from video:</p><pre><code>    $reader-&gt;set_visible();
    $reader-&gt;set_active();
    $reader-&gt;user_wait();</code></pre><p>collect results:</p><pre><code>    my @symbols = $image-&gt;get_symbols();
    foreach my $sym (@symbols) {
        print("decoded: " . $sym-&gt;get_type() . ":" . $sym-&gt;get_data());
    }</code></pre><h2>DESCRIPTION</h2>
<p>The ZBar Bar Code Reader is a library for scanning and decoding bar codes from various sources such as video streams, image files or raw intensity sensors. It supports EAN-13/UPC-A, UPC-E, EAN-8, Code 128, Code 93, Code 39, Codabar, Interleaved 2 of 5 and QR Code.</p>
<p>These are the bindings for interacting directly with the library from Perl.</p> <h2>REFERENCE</h2> <h3>Functions</h3>
<dl> 
<dt><b>version()</b></dt> 
<dd>Returns the version of the zbar library as &quot;<i>major</i>.<i>minor</i>&quot;.</dd> 
<dt><b>increase_verbosity()</b></dt> 
<dd>Increases global library debug by one level.</dd> 
<dt>set_verbosity(<i>level</i>)</dt> 
<dd>Sets global library debug to the indicated level. Higher numbers give more verbosity.</dd> 
<dt>parse_config(<i>configstr</i>)</dt> 
<dd>Parse a decoder configuration setting into a list containing the symbology constant, config constant, and value to set. See the documentation for &quot;zbarcam&quot;/&quot;zbarimg&quot; for available configuration options.</dd>
</dl> <h3>Constants</h3>
<p>Width stream &quot;color&quot; constants:</p>
<dl> 
<dt>SPACE</dt> 
<dd>Light area or space between bars.</dd> 
<dt>BAR</dt> 
<dd>Dark area or colored bar segment.</dd>
</dl>
<p>Decoder configuration constants:</p>
<dl> 
<dt>Config::ENABLE</dt> 
 
<dt>Config::ADD_CHECK</dt> 
 
<dt>Config::EMIT_CHECK</dt> 
 
<dt>Config::ASCII</dt> 
 
<dt>Config::MIN_LEN</dt> 
 
<dt>Config::MAX_LEN</dt> 
 
<dt>Config::POSITION</dt> 
 
<dt>Config::X_DENSITY</dt> 
 
<dt>Config::Y_DENSITY</dt> 

</dl>
<p>Symbology modifier constants:</p>
<dl> 
<dt>Modifier::GS1</dt> 
 
<dt>Modifier::AIM</dt> 

</dl>
<p>Symbol orientation constants:</p>
<dl> 
<dt>Orient::UNKNOWN</dt> 
 
<dt>Orient::UP</dt> 
 
<dt>Orient::RIGHT</dt> 
 
<dt>Orient::DOWN</dt> 
 
<dt>Orient::LEFT</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Barcode::ZBar::Processor, Barcode::ZBar::ImageScanner, Barcode::ZBar::Image, Barcode::ZBar::Symbol, Barcode::ZBar::Scanner, Barcode::ZBar::Decoder</p>
<p><b><a href="/docs/linux/man/1-zbarimg/">zbarimg</a></b>(1), <b><a href="/docs/linux/man/1-zbarcam/">zbarcam</a></b>(1)</p>
<p>http://zbar.sf.net</p> <h2>AUTHOR</h2>
<p>Jeff Brown, &lt;spadix@users.sourceforge.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2010 (c) Jeff Brown &lt;spadix@users.sourceforge.net&gt;</p>
<p>The ZBar Bar Code Reader is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
