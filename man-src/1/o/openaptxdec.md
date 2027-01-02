---
title: "openaptxdec(1)"
name: "openaptxdec"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openaptxdec/"
description: "openaptxdec – aptX decoder utility 0.2.0 (using libopenaptx 0.2.0)"
---

<p>openaptxdec – aptX decoder utility 0.2.0 (using libopenaptx 0.2.0)</p> <h2>DESCRIPTION</h2>
<p>aptX decoder utility 0.2.0 (using libopenaptx 0.2.0)</p>
<p>This utility decodes aptX or aptX HD audio stream from stdin to a raw 24 bit signed stereo on stdout</p>
<p>When input is damaged it tries to synchronize and recover</p>
<p>Non-zero return value indicates that input was damaged and some bytes from input aptX audio stream were dropped</p> <h3>Usage:</h3>
<dl> 
 
<dd>openaptxdec [options]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help</dd> 
<dt><b>--hd</b></dt> 
<dd>Decode from aptX HD</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>openaptxdec &lt; sample.aptx &gt; sample.s24le</dd> 
 
<dd>openaptxdec --hd &lt; sample.aptxhd &gt; sample.s24le</dd> 
 
<dd>openaptxdec &lt; sample.aptx | play -t raw -r 44.1k -L -e s -b 24 -c 2 -</dd>
</dl>
