---
title: "Barcode::ZBar::Processor(3)"
name: "barcode-zbar-processor"
section: "3"
letter: "b"
url: "/docs/linux/man/3-barcode-zbar-processor/"
description: "Barcode::ZBar::Processor – self-contained bar code reader"
---

<p>Barcode::ZBar::Processor – self-contained bar code reader</p> <h2>SYNOPSIS</h2>
<p>setup:</p><pre><code>    use Barcode::ZBar;
    
    my $reader = Barcode::ZBar::Processor-&gt;new();
    $reader-&gt;init("/dev/video1", 1);
    $reader-&gt;parse_config('code39.disable');
    $reader-&gt;set_data_handler(\&amp;my_handler);</code></pre><p>scan an image:</p><pre><code>    $reader-&gt;process_image($image);</code></pre><p>scan from video:</p><pre><code>    $reader-&gt;set_visible();
    $reader-&gt;set_active();
    $reader-&gt;user_wait();</code></pre><h2>DESCRIPTION</h2>
<p>A Barcode::ZBar::Processor may be used to quickly create stand-alone bar code scanning applications. It has interfaces to scan images or video and to optionally display a video/image preview to a window.</p>
<p>This interface is not well suited for integration with an existing GUI, as the library manages the optional preview window and any user interaction. Use a Barcode::ZBar::ImageScanner or Investigate the available widget interfaces for GUI applications.</p> <h2>REFERENCE</h2> <h3>Methods</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>Create a new bar code reader instance.</dd> 
<dt>init([<i>video_device</i>], [<i>enable_display</i>])</dt> 
<dd>Open a video input device and/or prepare to display output.</dd> 
<dt>set_data_handler([<i>handler</i>], [<i>closure</i>])</dt> 
<dd>Setup a callback to process results whenever new results are available from the video stream or a static image. The specified callable will be invoked with the associated Barcode::ZBar::Processor object and <i>closure</i> as arguments. Closure may be achieved either using standard Perl closure or by manually passing a scalar via <i>closure</i>.</dd> 
<dt><b>is_visible()</b></dt> 
 
<dt>set_visible([<i>visible</i>])</dt> 
<dd>Test/set visibility of the output window.</dd> 
<dt>set_active([<i>active</i>])</dt> 
<dd>Enable/disable video streaming and scanning for bar codes.</dd> 
<dt><b>get_results()</b></dt> 
<dd>Return a list of Barcode::ZBar::Symbol results from the last scanned image or video frame.</dd> 
<dt>user_wait([<i>timeout</i>])</dt> 
<dd>Wait for the user to press a key/button or close the window. Bar codes will continue to be processed if video is active.</dd> 
<dt>process_one([<i>timeout</i>])</dt> 
<dd>Enable video and scan until at least one barcode is found. Note that multiple results may still be returned.</dd> 
<dt>process_image([<i>image</i>])</dt> 
<dd>Scan a Barcode::ZBar::Image for bar codes.</dd> 
<dt>parse_config(<i>configstr</i>)</dt> 
<dd>Apply a decoder configuration setting. See the documentation for &quot;zbarcam&quot;/&quot;zbarimg&quot; for available configuration options.</dd> 
<dt>request_size(<i>width</i>, <i>height</i>)</dt> 
<dd>Request a preferred size for the video image from the device. The request may be adjusted or completely ignored by the driver. Must be called before init()</dd> 
<dt>force_format(<i>input</i>, <i>output</i>)</dt> 
<dd>force specific input and output formats for debug/testing.</dd> 
<dt>set_config(<i>symbology</i>, <i>config</i>, <i>value</i>)</dt> 
<dd>Set config for indicated symbology (0 for all) to specified value. @returns 0 for success, non-0 for failure (config does not apply to specified symbology, or value out of range)</dd>
</dl> <h2>SEE ALSO</h2>
<p>Barcode::ZBar, Barcode::ZBar::Image, Barcode::ZBar::ImageScanner</p>
<p><b><a href="/docs/linux/man/1-zbarimg/">zbarimg</a></b>(1), <b><a href="/docs/linux/man/1-zbarcam/">zbarcam</a></b>(1)</p>
<p>http://zbar.sf.net</p> <h2>AUTHOR</h2>
<p>Jeff Brown, &lt;spadix@users.sourceforge.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2010 (c) Jeff Brown &lt;spadix@users.sourceforge.net&gt;</p>
<p>The ZBar Bar Code Reader is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
