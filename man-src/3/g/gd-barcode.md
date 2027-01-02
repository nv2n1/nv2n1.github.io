---
title: "GD::Barcode(3)"
name: "gd-barcode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-barcode/"
description: "GD::Barcode – Create barcode image with GD"
---

<p>GD::Barcode – Create barcode image with GD</p> <h2>SYNOPSIS</h2>
<p>ex. CGI</p><pre><code>  use GD::Barcode::UPCE;
  binmode(STDOUT);
  print "Content-Type: image/png\n\n";
  print GD::Barcode-&gt;new('EAN13', '123456789012')-&gt;plot-&gt;png;</code></pre><p>with Error Check</p><pre><code>  my $oGdBar = GD::Barcode-&gt;new('EAN13', '12345678901');
  die $GD::Barcode::errStr unless($oGdBar);     #Invalid Length
  $oGdBar-&gt;plot-&gt;png;</code></pre><h2>DESCRIPTION</h2>
<p>GD::Barcode is a subclass of GD and allows you to create barcode image with GD. This module based on &quot;Generate Barcode Ver 1.02 By Shisei Hanai 97/08/22&quot;.</p>
<p>From 1.14, you can use this module even if no GD (except plot method).</p> <h3>new</h3>
<p><i>$oGdBar</i><i></i> = GD::Barcode::UPCE-&gt;new(<i></i><i>$sType</i><i></i>, <i></i><i>$sTxt</i><i></i>);</p>
<p>Constructor. Creates a GD::Barcode::<i>$sType</i><i></i> object for <i></i><i>$sTxt</i><i></i>.</p> <h3><b>plot()</b></h3>
<p><i>$oGd</i><i></i> = $oGdBar-&gt;plot([Height =&gt; <i></i><i>$iHeight</i><i></i>, NoText =&gt; <i>0 | 1</i>]);</p>
<p>creates GD object with barcode image for the <i>$sTxt</i><i></i> specified at &quot;new&quot; method. <i></i><i>$iHeight</i><i></i> is height of the image. If <i>NoText</i> is 1, the image has no text image of <i></i><i>$sTxt</i><i></i>.</p>

<pre> ex.
  my $oGdB = GD::Barcode-&gt;new('EAN13', '123456789012');
  my $oGD = $oGdB-&gt;plot(NoText=&gt;1, Height =&gt; 20);
  # $sGD is a GD image with Height=&gt;20 pixels, with no text.
</pre> <h3><b>barcode()</b></h3>
<p><i>$sPtn</i><i></i> = $oGdBar-&gt;<b>barcode()</b>;</p>
<p>returns a barcode pattern in string with '1' and '0'. '1' means black, '0' means white.</p>

<pre> ex.
  my $oGdB = GD::Barcode-&gt;new('UPCE', '123456789012');
  my $sPtn = $oGdB-&gt;barcode();
  # $sPtn = '';
</pre> <h3>$errStr</h3>
<p>$GD::Barcode::errStr</p>
<p>has error message.</p> <h3>$text</h3>
<p>$oGdBar-&gt;{$text}</p>
<p>has barcode text based on <i>$sTxt</i><i></i> specified in &quot;new&quot; method.</p> <h2>AUTHOR</h2>
<p>Kawai Takanori GCD00051@nifty.ne.jp</p> <h2>COPYRIGHT</h2>
<p>The GD::Barcode module is Copyright (c) 2000 Kawai Takanori. Japan. All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>GD GD::Barcode subclasses</p>
