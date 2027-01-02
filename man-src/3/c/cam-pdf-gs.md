---
title: "CAM::PDF::GS(3)"
name: "cam-pdf-gs"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cam-pdf-gs/"
description: "CAM::PDF::GS – PDF graphic state"
---

<p>CAM::PDF::GS – PDF graphic state</p> <h2>LICENSE</h2>
<p>See CAM::PDF.</p> <h2>SYNOPSIS</h2>
<pre><code>    use CAM::PDF;
    my $pdf = CAM::PDF-&gt;new($filename);
    my $contentTree = $pdf-&gt;getPageContentTree(4);
    my $gs = $contentTree-&gt;computeGS();</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to represent the graphic state at a point in the rendering flow of a PDF page. Much of the functionality is actually based in the parent class, CAM::PDF::GS::NoText.</p>
<p>Subclasses that want to do something useful with text should override the <b>renderText()</b> method.</p> <h2>CONVERSION FUNCTIONS</h2>
<dl> 
<dt>$self-&gt;getCoords($node)</dt> 
<dd>Computes device coordinates for the specified node. This implementation handles text-printing nodes, and hands all other types to the superclass.</dd> 
<dt>$self-&gt;textToUser($x, $y)</dt> 
<dd>Convert text coordinates (&quot;Tm&quot;) to user coordinates. Returns the converted X and Y.</dd> 
<dt>$self-&gt;textToDevice($x, $y)</dt> 
<dd>Convert text coordinates (&quot;Tm&quot;) to device coordinates. Returns the converted X and Y.</dd> 
<dt>$self-&gt;textLineToUser($x, $y)</dt> 
<dd>Convert text coordinates (&quot;Tlm&quot;) to user coordinates. Returns the converted X and Y.</dd> 
<dt>$self-&gt;textLineToDevice($x, $y)</dt> 
<dd>Convert text coordinates (&quot;Tlm&quot;) to device coordinates. Returns the converted X and Y.</dd> 
<dt>$self-&gt;renderText($string, $width)</dt> 
<dd>A general method for rendering strings, from &quot;Tj&quot; or &quot;TJ&quot;. This is a no-op, but subclasses may override.</dd> 
<dt>$self-&gt;Tadvance($width)</dt> 
<dd>Move the text cursor.</dd>
</dl> <h2>DATA FUNCTIONS</h2>
<dl> 
<dt>$self-&gt;<b>BT()</b></dt> 
 
<dt>$self-&gt;Tf($fontname, $fontsize)</dt> 
 
<dt>$self-&gt;<b>Tstar()</b></dt> 
 
<dt>$self-&gt;Tz($scale)</dt> 
 
<dt>$self-&gt;Td($x, $y)</dt> 
 
<dt>$self-&gt;TD($x, $y)</dt> 
 
<dt>$self-&gt;Tj($string)</dt> 
 
<dt>$self-&gt;TJ($arrayref)</dt> 
 
<dt>$self-&gt;quote($string)</dt> 
 
<dt>$self-&gt;doublequote($tw, $tc, $string)</dt> 
 
<dt>$self-&gt;Tm($m1, $m2, $m3, $m4, $m5, $m6)</dt> 

</dl> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
