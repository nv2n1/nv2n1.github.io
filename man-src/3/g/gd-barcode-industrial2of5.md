---
title: "GD::Barcode::Industrial2of5(3)"
name: "gd-barcode-industrial2of5"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-barcode-industrial2of5/"
description: "GD::Barcode::Industrial2of5 – Create Industrial2of5 barcode image with GD"
---

<p>GD::Barcode::Industrial2of5 – Create Industrial2of5 barcode image with GD</p> <h2>SYNOPSIS</h2>
<p>ex. CGI</p><pre><code>  use GD::Barcode::Industrial2of5;
  binmode(STDOUT);
  print "Content-Type: image/png\n\n";
  print GD::Barcode::Industrial2of5-&gt;new('1234567890')-&gt;plot-&gt;png;</code></pre><p>with Error Check</p><pre><code>  my $oGdBar = GD::Barcode::Industrial2of5-&gt;new('A12345678');
  die $GD::Barcode::Industrial2of5::errStr unless($oGdBar);     #Invalid Characters
  $oGdBar-&gt;plot-&gt;png;</code></pre><h2>DESCRIPTION</h2>
<p>GD::Barcode::Industrial2of5 is a subclass of GD::Barcode and allows you to create Industrial2of5 barcode image with GD.</p> <h3>new</h3>
<p><i>$oGdBar</i><i></i> = GD::Barcode::Industrial2of5-&gt;new(<i></i><i>$sTxt</i><i></i>);</p>
<p>Constructor. Creates a GD::Barcode::Industrial2of5 object for <i>$sTxt</i><i></i>. <i></i><i>$sTxt</i><i></i> has numeric characters([0-9]).</p> <h3><b>plot()</b></h3>
<p><i>$oGd</i><i></i> = $oGdBar-&gt;plot([Height =&gt; <i></i><i>$iHeight</i><i></i>, NoText =&gt; <i>0 | 1</i>]);</p>
<p>creates GD object with barcode image for the <i>$sTxt</i><i></i> specified at new method. <i></i><i>$iHeight</i><i></i> is height of the image. If <i>NoText</i> is 1, the image has no text image of <i></i><i>$sTxt</i><i></i>.</p>

<pre> ex.
  my $oGdB = GD::Barcode::Industrial2of5-&gt;new('12345678');
  my $oGD = $oGdB-&gt;plot(NoText=&gt;1, Height =&gt; 20);
  # $sGD is a GD image with Height=&gt;20 pixels, with no text.
</pre> <h3><b>barcode()</b></h3>
<p><i>$sPtn</i><i></i> = $oGdBar-&gt;<b>barcode()</b>;</p>
<p>returns a barcode pattern in string with '1' and '0'. '1' means black, '0' means white.</p>

<pre> ex.
  my $oGdB = GD::Barcode::Industrial2of5-&gt;new('12345678');
  my $sPtn = $oGdB-&gt;barcode();
</pre> <h3>$errStr</h3>
<p>$GD::Barcode::Industrial2of5::errStr</p>
<p>has error message.</p> <h3>$text</h3>
<p>$oGdBar-&gt;{$text}</p>
<p>has barcode text based on <i>$sTxt</i><i></i> specified in new method.</p> <h2>AUTHOR</h2>
<p>Kawai Takanori GCD00051@nifty.ne.jp</p> <h2>COPYRIGHT</h2>
<p>The GD::Barocde::Industrial2of5 module is Copyright (c) 2000 Kawai Takanori. Japan. All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>GD::Barcode</p>
