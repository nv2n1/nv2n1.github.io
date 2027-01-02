---
title: "Barcode::ZBar::ImageScanner(3)"
name: "barcode-zbar-imagescanner"
section: "3"
letter: "b"
url: "/docs/linux/man/3-barcode-zbar-imagescanner/"
description: "Barcode::ZBar::ImageScanner – scan images for bar codes"
---

<p>Barcode::ZBar::ImageScanner – scan images for bar codes</p> <h2>SYNOPSIS</h2>
<pre><code>    use Barcode::ZBar;
    
    my $scanner = Barcode::ZBar::ImageScanner-&gt;new();
    $scanner-&gt;parse_config('i25.disable');
    $scanner-&gt;scan_image($image);</code></pre><h2>DESCRIPTION</h2>
<p>A Barcode::ZBar::ImageScanner is used to scan for bar codes in a Barcode::ZBar::Image.</p> <h2>REFERENCE</h2> <h3>Methods</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>Create a new bar code image scanner instance.</dd> 
<dt><b>get_results()</b></dt> 
<dd>Return a list of Barcode::ZBar::Symbol results from the last scanned image.</dd> 
<dt>scan_image([<i>image</i>])</dt> 
<dd>Scan a Barcode::ZBar::Image for bar codes. The image must be in the &quot;Y800&quot; format. If necessary, use &quot;<i>$image</i>-&gt;convert(&quot;Y800&quot;)&quot; to convert from other supported formats to Y800 before scanning.</dd> 
<dt>enable_cache([<i>enable</i>])</dt> 
<dd>Enable the inter-image result consistency cache.</dd> 
<dt>set_config(<i>symbology</i>, <i>config</i>, <i>value</i>)</dt> 
<dd>Set config for indicated symbology (0 for all) to specified value.</dd> 
<dt>parse_config(<i>configstr</i>)</dt> 
<dd>Apply a decoder configuration setting. See the documentation for &quot;zbarcam&quot;/&quot;zbarimg&quot; for available configuration options.</dd> 
<dt>recycle_image([<i>image</i>])</dt> 
<dd>Remove previously decoded results from a Barcode::ZBar::Image and recycle the associated memory.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Barcode::ZBar, Barcode::ZBar::Image, <b><a href="/docs/linux/man/1-zbarimg/">zbarimg</a></b>(1), <b><a href="/docs/linux/man/1-zbarcam/">zbarcam</a></b>(1)</p>
<p>http://zbar.sf.net</p> <h2>AUTHOR</h2>
<p>Jeff Brown, &lt;spadix@users.sourceforge.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2010 (c) Jeff Brown &lt;spadix@users.sourceforge.net&gt;</p>
<p>The ZBar Bar Code Reader is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
