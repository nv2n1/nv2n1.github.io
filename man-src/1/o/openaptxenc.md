---
title: "openaptxenc(1)"
name: "openaptxenc"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openaptxenc/"
description: "openaptxenc – aptX encoder utility 0.2.0 (using libopenaptx 0.2.0)"
---

<p>openaptxenc – aptX encoder utility 0.2.0 (using libopenaptx 0.2.0)</p> <h2>DESCRIPTION</h2>
<p>aptX encoder utility 0.2.0 (using libopenaptx 0.2.0)</p>
<p>This utility encodes a raw 24 bit signed stereo samples from stdin to aptX or aptX HD on stdout</p> <h3>Usage:</h3>
<dl> 
 
<dd>openaptxenc [options]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help</dd> 
<dt><b>--hd</b></dt> 
<dd>Encode to aptX HD</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>openaptxenc &lt; sample.s24le &gt; sample.aptx</dd> 
 
<dd>openaptxenc --hd &lt; sample.s24le &gt; sample.aptxhd</dd> 
 
<dd>sox sample.wav -t raw -r 44.1k -L -e s -b 24 -c 2 - | openaptxenc &gt; sample.aptx</dd>
</dl>
