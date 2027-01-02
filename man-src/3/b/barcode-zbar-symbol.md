---
title: "Barcode::ZBar::Symbol(3)"
name: "barcode-zbar-symbol"
section: "3"
letter: "b"
url: "/docs/linux/man/3-barcode-zbar-symbol/"
description: "Barcode::ZBar::Symbol – bar code scan result object"
---

<p>Barcode::ZBar::Symbol – bar code scan result object</p> <h2>SYNOPSIS</h2>
<pre><code>    my @symbols = $image-&gt;get_symbols();
    foreach my $sym (@symbols) {
        print("decoded: " . $sym-&gt;get_type() .
              ":" . $sym-&gt;get_data().
              "(" . $sym-&gt;get_count() . ")");
    }</code></pre><h2>DESCRIPTION</h2>
<p>Barcode::ZBar::Symbol objects are constant results returned for each bar code scanned from images or video. This object wraps the raw symbol data with additional information about the decode (symbology, confidence, location, etc)</p> <h2>REFERENCE</h2> <h3>Methods</h3>
<dl> 
<dt><b>get_type()</b></dt> 
<dd>The type of bar code &quot;symbology&quot; from which the data was decoded.</dd> 
<dt><b>get_data()</b></dt> 
<dd>The decoded data string. Note that some symbologies can encode binary data.</dd> 
<dt><b>get_quality()</b></dt> 
<dd>Confidence metric. An unscaled integer value that indicates something (intentionally unspecified) about the reliability of this result relative to another. Larger values are better than smaller values, where &quot;large&quot; and &quot;small&quot; are application dependent. Expect this definition to become more specific as the metric is enhanced.</dd> 
<dt><b>get_count()</b></dt> 
<dd>Current cache count of the symbol. This integer value provides inter-scan reliability and redundancy information if enabled at the Barcode::ZBar::ImageScanner.</dd> 
<dt><b>get_orientation()</b></dt> 
<dd>General orientation of decoded symbol. This returns one of the Barcode::ZBar::Orient constants, which provide a coarse, axis-aligned indication of symbol orientation.</dd> 
<dt><b>get_components()</b></dt> 
<dd>Components of a composite result. This yields an array of physical component symbols that were combined to form a composite result.</dd> 
<dt><b>get_configs()</b></dt> 
<dd>Retrieve symbology boolean config settings. Returns a bitmask indicating which configs were set for the detected symbology during decoding.</dd> 
<dt><b>get_modifiers()</b></dt> 
<dd>Retrieve symbology modifier flag settings. Returns a bitmask indicating which characteristics were detected during decoding.</dd> 
<dt><b>get_loc()</b></dt> 
<dd>Retrieve an array of symbol location points (x,y)</dd>
</dl> <ul> <li>A negative value indicates that this result is still uncertain</li> <li>A zero value indicates the first occurrence of this result with high confidence</li> <li>A positive value indicates a duplicate scan</li>
</ul>  <h3>Constants</h3>
<p>Bar code type &quot;symbology&quot; constants:</p>
<dl> 
<dt>NONE</dt> 
 
<dt>PARTIAL</dt> 
 
<dt>EAN13</dt> 
 
<dt>EAN8</dt> 
 
<dt>UPCA</dt> 
 
<dt>UPCE</dt> 
 
<dt>ISBN10</dt> 
 
<dt>ISBN13</dt> 
 
<dt>I25</dt> 
 
<dt>CODABAR</dt> 
 
<dt>CODE39</dt> 
 
<dt>CODE93</dt> 
 
<dt>CODE128</dt> 
 
<dt>QRCODE</dt> 
 
<dt>PDF417</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Barcode::ZBar, Barcode::ZBar::Image</p>
<p><b><a href="/docs/linux/man/1-zbarimg/">zbarimg</a></b>(1), <b><a href="/docs/linux/man/1-zbarcam/">zbarcam</a></b>(1)</p>
<p>http://zbar.sf.net</p> <h2>AUTHOR</h2>
<p>Jeff Brown, &lt;spadix@users.sourceforge.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2010 (c) Jeff Brown &lt;spadix@users.sourceforge.net&gt;</p>
<p>The ZBar Bar Code Reader is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
