---
title: "GD::Barcode::NW7(3)"
name: "gd-barcode-nw7"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-barcode-nw7/"
description: "GD::Barcode::NW7 – Create NW7 barcode image with GD"
---

<p>GD::Barcode::NW7 – Create NW7 barcode image with GD</p> <h2>SYNOPSIS</h2>
<p>ex. CGI</p><pre><code>  use GD::Barcode::NW7;
  binmode(STDOUT);
  print "Content-Type: image/png\n\n";
  print GD::Barcode::NW7-&gt;new('123456789012')-&gt;plot-&gt;png;</code></pre><p>with Error Check</p><pre><code>  my $oGdBar = GD::Barcode::NW7-&gt;new('123456789E');
  die $GD::Barcode::NW7::errStr unless($oGdBar);        #Invalid Characters</code></pre><h2>DESCRIPTION</h2>
<p>GD::Barcode::NW7 is a subclass of GD::Barcode and allows you to create NW7 barcode image with GD. This module based on &quot;Generate Barcode Ver 1.02 By Shisei Hanai 97/08/22&quot;.</p> <h3>new</h3>
<p><i>$oGdBar</i><i></i> = GD::Barcode::NW7-&gt;new(<i></i><i>$sTxt</i><i></i>);</p>
<p>Constructor. Creates a GD::Barcode::NW7 object for <i>$sTxt</i><i></i>. <i></i><i>$sTxt</i><i></i> has variable length string with (0-9, - $ / . + ABCD).</p> <h3><b>plot()</b></h3>
<p><i>$oGd</i><i></i> = $oGdBar-&gt;plot([Height =&gt; <i></i><i>$iHeight</i><i></i>, NoText =&gt; <i>0 | 1</i>]);</p>
<p>creates GD object with barcode image for the <i>$sTxt</i><i></i> specified at new method. <i></i><i>$iHeight</i><i></i> is height of the image. If <i>NoText</i> is 1, the image has no text image of <i></i><i>$sTxt</i><i></i>.</p>

<pre> ex.
  my $oGdB = GD::Barcode::NW7-&gt;new('123456789012');
  my $oGD = $oGdB-&gt;plot(NoText=&gt;1, Height =&gt; 20);
  # $sGD is a GD image with Height=&gt;20 pixels, with no text.
</pre> <h3><b>barcode()</b></h3>
<p><i>$sPtn</i><i></i> = $oGdBar-&gt;<b>barcode()</b>;</p>
<p>returns a barcode pattern in string with '1' and '0'. '1' means black, '0' means white.</p>

<pre> ex.
  my $oGdB = GD::Barcode::NW7-&gt;new('123456789012');
  my $sPtn = $oGdB-&gt;barcode();
  # $sPtn = '';
</pre> <h3>$errStr</h3>
<p>$GD::Barcode::NW7::errStr</p>
<p>has error message.</p> <h3>$text</h3>
<p>$oGdBar-&gt;{$text}</p>
<p>has barcode text based on <i>$sTxt</i><i></i> specified in new method.</p> <h2>AUTHOR</h2>
<p>Kawai Takanori GCD00051@nifty.ne.jp</p> <h2>COPYRIGHT</h2>
<p>The GD::Barocde::NW7 module is Copyright (c) 2000 Kawai Takanori. Japan. All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>GD::Barcode</p>
