---
title: "PDF::API2::Resource::XObject::Form::BarCode::qrcode(3)"
name: "pdf-api2-resource-xobject-form-barcode-qrcode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-resource-xobject-form-barcode-qrcode/"
description: "PDF::API2::Resource::XObject::Form::BarCode::qrcode – Generate QR codes"
---

<p>PDF::API2::Resource::XObject::Form::BarCode::qrcode – Generate QR codes</p> <h2>SYNOPSIS</h2>
<pre><code>    use PDF::API2;
    my $pdf = PDF::API2-&gt;new();
    my $page = $pdf-&gt;page();
    # Create a QR Code object
    my $barcode = $pdf-&gt;barcode('qr', 'This is a test');
    # Calculate the scale needed for a desired size (72pt / inch)
    my $desired_inches = 2;
    my $scale = $desired_inches * 72 / $barcode-&gt;width();
    # Place the QR Code one inch (72pt) from the bottom left corner
    $page-&gt;object($barcode, 72, 72, $scale);
    $pdf-&gt;save('qr_test.pdf');</code></pre><h2>REQUIREMENTS</h2>
<p>Text::QRCode is used to encode QR codes.</p> <h2>OPTIONS</h2>
<pre>    my $barcode = $pdf-&gt;barcode('qr', $value, %options);
</pre>
<p>The following standard barcode options are supported, as described in &quot;barcode&quot; in PDF::API2:</p>
<ul> <li>bar_width (default: 1; unit is points)</li> <li>bar_height (default: bar width)</li> <li>quiet_zone (default: 4x bar width)</li> <li>color (default: black)</li>
</ul>
<p>The following options are specific to QR codes:</p>
<dl> 
<dt>•</dt> 
<dd>error_correction (default: L) <p>The QR Code Error Correction Level. Higher levels of error correction generate larger bar codes but remain scannable when parts of the code are damaged or obscured.</p> <p>In increasing order of error correction, the possible values are:</p> </dd>
</dl> <ul> <li>L (7%)</li> <li>M (15%)</li> <li>Q (25%)</li> <li>H (30%)</li>
</ul> 
<ul> <li>version (default: 0) <p>If you need a specific version of QR Code, enter it here. Otherwise, the minimum version will be used that can support the encoded value.</p> </li> <li>mode (default: 8-bit) <p>You can generate smaller QR codes if you're using a restricted character set:</p> </li>
</ul> <ul> <li>8-bit (typically the ISO-8859-1 character set)</li> <li>kanji</li> <li>alphanumeric (digits, uppercase letters, space, or &quot;$ % * + - . / :&quot;)</li> <li>numeric (digits)</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>case_sensitive (default: 1) <p>Whether 8-bit characters should be treated in a case-sensitive manner.</p> </dd>
</dl>
