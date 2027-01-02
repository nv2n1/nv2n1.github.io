---
title: "GD::Barcode::EAN13(3)"
name: "gd-barcode-ean13"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-barcode-ean13/"
description: "GD::Barcode::EAN13 – Create EAN13(JAN13) barcode image with GD"
---

<p>GD::Barcode::EAN13 – Create EAN13(JAN13) barcode image with GD</p> <h2>SYNOPSIS</h2>
<p>ex. CGI</p><pre><code>  use GD::Barcode::EAN13;
  binmode(STDOUT);
  print "Content-Type: image/png\n\n";
  print GD::Barcode::EAN13-&gt;new('123456789012')-&gt;plot-&gt;png;</code></pre><p>with Error Check</p><pre><code>  my $oGdBar = GD::Barcode::EAN13-&gt;new('123456789');
  die $GD::Barcode::EAN13::errStr unless($oGdBar);      #Invalid Length</code></pre><h2>DESCRIPTION</h2>
<p>GD::Barcode::EAN13 is a subclass of GD::Barcode and allows you to create EAN13(JAN13) barcode image with GD. This module based on &quot;Generate Barcode Ver 1.02 By Shisei Hanai 97/08/22&quot;.</p> <h3>new</h3>
<p><i>$oGdBar</i><i></i> = GD::Barcode::EAN13-&gt;new(<i></i><i>$sTxt</i><i></i>);</p>
<p>Constructor. Creates a GD::Barcode::EAN13 object for <i>$sTxt</i><i></i>. <i></i><i>$sTxt</i><i></i> has 12 or 13 numeric characters([0-9]). If <i></i><i>$sTxt</i><i></i> has 12 characters, this module calacurates CD for you.</p> <h3><b>plot()</b></h3>
<p><i>$oGd</i><i></i> = $oGdBar-&gt;plot([Height =&gt; <i></i><i>$iHeight</i><i></i>, NoText =&gt; <i>0 | 1</i>]);</p>
<p>creates GD object with barcode image for the <i>$sTxt</i><i></i> specified at new method. <i></i><i>$iHeight</i><i></i> is height of the image. If <i>NoText</i> is 1, the image has no text image of <i></i><i>$sTxt</i><i></i>.</p>

<pre> ex.
  my $oGdB = GD::Barcode::EAN13-&gt;new('123456789012');
  my $oGD = $oGdB-&gt;plot(NoText=&gt;1, Height =&gt; 20);
  # $sGD is a GD image with Height=&gt;20 pixels, with no text.
</pre> <h3><b>barcode()</b></h3>
<p><i>$sPtn</i><i></i> = $oGdBar-&gt;<b>barcode()</b>;</p>
<p>returns a barcode pattern in string with '1', 'G' and '0'. '1' means black, 'G' also means black but little bit long, '0' means white.</p>

<pre> ex.
  my $oGdB = GD::Barcode::EAN13-&gt;new('123456789012');
  my $sPtn = $oGdB-&gt;barcode();
  # $sPtn = '';
</pre> <h3>$errStr</h3>
<p>$GD::Barcode::EAN13::errStr</p>
<p>has error message.</p> <h3>$text</h3>
<p>$oGdBar-&gt;{$text}</p>
<p>has barcode text based on <i>$sTxt</i><i></i> specified in new method.</p> <h2>AUTHOR</h2>
<p>Kawai Takanori GCD00051@nifty.ne.jp</p> <h2>COPYRIGHT</h2>
<p>The GD::Barocde::EAN13 module is Copyright (c) 2000 Kawai Takanori. Japan. All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>GD::Barcode</p>
