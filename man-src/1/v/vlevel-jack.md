---
title: "vlevel-jack(1)"
name: "vlevel-jack"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vlevel-jack/"
description: "vlevel – Levelling Filter"
---

<p>vlevel – Levelling Filter</p> <h2>DESCRIPTION</h2>
<p>VLevel v0.5.2</p> <h3>usage:</h3>
<dl> 
 
<dd>debian/vlevel/usr/bin/vlevel [options] &lt; infile.cdda &gt; outfile.cdda</dd>
</dl>
<p>options: (abbreviations also work)</p>
<p><b>--length</b> num</p>
<dl> 
 
<dd>Sets the buffer to num samples long Default is 132300 (three seconds at 44.1kHz)</dd>
</dl>
<p><b>--channels</b> num</p>
<dl> 
 
<dd>Each sample has num channels Default is 2</dd>
</dl>
<p><b>--strength</b> num</p>
<dl> 
 
<dd>Effect strength, 1 is max, 0 is no effect. Default is .8</dd>
</dl>
<p><b>--max-multiplier</b> num</p>
<dl> 
 
<dd>Sets the maximum amount a sample will be multiplied Default is 20</dd>
</dl>
<p><b>--undo</b></p>
<dl> 
 
<dd>Reverses the effect of a previous VLevel</dd>
</dl>
