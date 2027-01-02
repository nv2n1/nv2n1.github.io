---
title: "GD::Barcode::QRcode(3)"
name: "gd-barcode-qrcode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-barcode-qrcode/"
description: "GD::Barcode::QRcode – Create QRcode barcode images with GD"
---

<p>GD::Barcode::QRcode – Create QRcode barcode images with GD</p> <h2>SYNOPSIS</h2>
<p>ex. CGI</p><pre><code>  use GD::Barcode::QRcode;
  binmode(STDOUT);
  print "Content-Type: image/png\n\n";
  print GD::Barcode::QRcode-&gt;new('1234567')-&gt;plot-&gt;png;</code></pre><p>with UnitSize, ECC settings</p><pre><code>  my $oGdBar = GD::Barcode::QRcode-&gt;new('123456789',
                            { Ecc =&gt; 'L', Version=&gt;2, ModuleSize =&gt; 20}
                        );</code></pre><h2>DESCRIPTION</h2>
<p>GD::Barcode::QRcode is a subclass of GD::Barcode and allows you to create QRcode barcode images with GD. This module based on &quot;QRcode image CGI version 0.50 (C)2000-2002,Y.Swetake&quot;.</p> <h3>new</h3>
<p><i>$oGdBar</i><i></i> = GD::Barcode::QRcode-&gt;new(<i></i><i>$sTxt</i><i></i>, <br/> { Ecc =&gt; <i>Ecc Mode</i>, <br/> Version =&gt; <i>Version</i>, <br/> ModuleSize =&gt; <i>Size of 1 module</i>, <br/> });</p>
<p>Constructor. Creates a GD::Barcode::QRcode object for <i>$sTxt</i><i></i>.</p>
<p>Parameters:</p>
<dl> 
<dt>Ecc</dt> 
<dd>Ecc mode. Select 'M', 'L', 'H' or 'Q' (Default = 'M').</dd> 
<dt>Version</dt> 
<dd>Version ie. size of barcode image (Default = auto select).</dd> 
<dt>ModuleSize</dt> 
<dd>Size of modules(barcode unit) (Default = 1).</dd>
</dl> <h3><b>plot()</b></h3>
<p><i>$oGd</i><i></i> = $oGdBar-&gt;plot([Height =&gt; <i></i><i>$iHeight</i><i></i>, NoText =&gt; <i>0 | 1</i>]);</p>
<p>creates GD object with barcode image for the <i>$sTxt</i><i></i> specified at new method. <i></i><i>$iHeight</i><i></i> is height of the image. If <i>NoText</i> is 1, the image has no text image of <i></i><i>$sTxt</i><i></i>.</p>

<pre> ex.
  my $oGdB = GD::Barcode::QRcode-&gt;new('1234567');
  my $oGD = $oGdB-&gt;plot();
  # $sGD is a GD image with Height=&gt;20 pixels, with no text.
</pre> <h3><b>barcode()</b></h3>
<p><i>$sPtn</i><i></i> = $oGdBar-&gt;<b>barcode()</b>;</p>
<p>returns a barcode pattern in string with '1' and '0'. '1' means black, '0' means white.</p>

<pre> ex.
  my $oGdB = GD::Barcode::QRcode-&gt;new('1234567');
  my $sPtn = $oGdB-&gt;barcode();
</pre> <h3>$errStr</h3>
<p>$GD::Barcode::QRcode::errStr</p>
<p>has error message.</p> <h3>$text</h3>
<p>$oGdBar-&gt;{$text}</p>
<p>has barcode text based on <i>$sTxt</i><i></i> specified in new method.</p> <h2>AUTHOR</h2>
<p>Kawai Takanori GCD00051@nifty.ne.jp</p> <h2>COPYRIGHT</h2>
<p>The GD::Barocde::QRcode module is Copyright (c) 2003 Kawai Takanori. Japan. All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>GD::Barcode</p>
