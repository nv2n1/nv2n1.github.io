---
title: "dcfujigreen(1)"
name: "dcfujigreen"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcfujigreen/"
description: "dcfujigreen – Alternative processing for Fuji RAW images"
---

<p>dcfujigreen – Alternative processing for Fuji RAW images</p> <h2>SYNOPSIS</h2>
<pre><code>dcfujigreen file1 file2</code></pre><h2>DESCRIPTION</h2>
<p>Fuji RAW green channel output alternative to dcraw. <br/> Fuji digital cameras use a sum/difference encoding for the colour data. This means that the green channel is roughly equivalent to a black and white image. <br/> This utility can be used in place of <b><a href="/docs/linux/man/1-dcraw/">dcraw</a>(1)</b> to retrieve a black and white image. It is much quicker than dcraw, but is doing a lot less.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dcraw/">dcraw</a>(1), dcfujiturn(1)</p> <h2>AUTHOR</h2>
<p>Written by Steve King for debian.</p>
