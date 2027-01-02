---
title: "CAM::PDF::GS::NoText(3)"
name: "cam-pdf-gs-notext"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cam-pdf-gs-notext/"
description: "CAM::PDF::GS::NoText – PDF graphic state"
---

<p>CAM::PDF::GS::NoText – PDF graphic state</p> <h2>LICENSE</h2>
<p>See CAM::PDF.</p> <h2>SYNOPSIS</h2>
<pre><code>    use CAM::PDF;
    my $pdf = CAM::PDF-&gt;new($filename);
    my $contentTree = $pdf-&gt;getPageContentTree(4);
    my $gs = $contentTree-&gt;computeGS(1);</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to represent the graphic state at a point in the rendering flow of a PDF page. This does not include the graphics state for text blocks. That functionality is in the subclass, CAM::PDF::GS.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$pkg-&gt;new($hashref)</dt> 
<dd>Create a new instance, setting all state values to their defaults. Stores a reference to $hashref and sets the property &quot;$hashref-&quot;{fm}&gt; to &quot;undef&quot;.</dd> 
<dt>$self-&gt;<b>clone()</b></dt> 
<dd>Duplicate the instance.</dd>
</dl> <h2>CONVERSION FUNCTIONS</h2>
<dl> 
<dt>$self-&gt;applyMatrix($m1, $m2)</dt> 
<dd>Apply $m1 to $m2, save in $m2.</dd> 
<dt>$self-&gt;dot($matrix, $x, $y)</dt> 
<dd>Compute the dot product of a position against the coordinate matrix.</dd> 
<dt>$self-&gt;userToDevice($x, $y)</dt> 
<dd>Convert user coordinates to device coordinates.</dd> 
<dt>$self-&gt;getCoords($node)</dt> 
<dd>Computes device coordinates for the specified node. This implementation handles line-drawing nodes.</dd> 
<dt>$self-&gt;nodeType($node)</dt> 
<dd>Returns one of &quot;block&quot;, &quot;path&quot;, &quot;paint&quot;, &quot;text&quot; or (the fallback case) &quot;op&quot; for the type of the specified node.</dd>
</dl> <h2>DATA FUNCTIONS</h2>
<dl> 
<dt>$self-&gt;i($flatness)</dt> 
 
<dt>$self-&gt;j($linejoin)</dt> 
 
<dt>$self-&gt;J($linecap)</dt> 
 
<dt>$self-&gt;ri($rendering_intent)</dt> 
 
<dt>$self-&gt;Tc($charspace)</dt> 
 
<dt>$self-&gt;TL($leading)</dt> 
 
<dt>$self-&gt;Tr($rendering_mode)</dt> 
 
<dt>$self-&gt;Ts($rise)</dt> 
 
<dt>$self-&gt;Tw($wordspace)</dt> 
 
<dt>$self-&gt;w($linewidth)</dt> 
 
<dt>$self-&gt;g($gray)</dt> 
 
<dt>$self-&gt;G($gray)</dt> 
 
<dt>$self-&gt;rg($red, $green, $blue)</dt> 
 
<dt>$self-&gt;RG($red, $green, $blue)</dt> 
 
<dt>$self-&gt;k($cyan, $magenta, $yellow, $black)</dt> 
 
<dt>$self-&gt;K($cyan, $magenta, $yellow, $black)</dt> 
 
<dt>$self-&gt;<b>gs()</b></dt> 
<dd>(Not implemented...)</dd> 
<dt>$self-&gt;cm M1, M2, M3, M4, M5, M6</dt> 
 
<dt>$self-&gt;d($arrayref, $scalar)</dt> 
 
<dt>$self-&gt;m($x, $y)</dt> 
<dd>Move path.</dd> 
<dt>$self-&gt;l($x, $y)</dt> 
<dd>Line path.</dd> 
<dt>$self-&gt;h()</dt> 
 
<dt>$self-&gt;c($x1, $y1, $x2, $y2, $x3, $y3)</dt> 
 
<dt>$self-&gt;v($x1, $y1, $x2, $y2)</dt> 
 
<dt>$self-&gt;y($x1, $y1, $x2, $y2)</dt> 
 
<dt>$self-&gt;re($x, $y, $width, $height)</dt> 
<dd>Rectangle path.</dd>
</dl> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
