---
title: "sunxi-nand-part(1)"
name: "sunxi-nand-part"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sunxi-nand-part/"
description: "sunxi-nand-part – repartition the internal NAND on sunxi devices"
---

<p>sunxi-nand-part – repartition the internal NAND on sunxi devices</p> <h2>SYNOPSIS</h2>
<pre><code>sunxi-nand-part [ -f a10|a20 ] nand-device
sunxi-nand-part nand-device 'name2 len2 [usertype2]' [ 'name3 len3 [usertype3]' ] ...
sunxi-nand-part [ -f a10|a20 ] nand-device start1 'name1 len1 [usertype1]' [ 'name2 len2 [usertype2]' ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>sunxi-nand-part</b> can be used to repartition the internal NAND on sunxi devices <b>boot0</b> and <b>boot1</b> files.</p> <h2>SEE ALSO</h2>
<p><a href="https://linux-sunxi.org/Sunxi-tools#sunxi-nand-part">https://linux-sunxi.org/Sunxi-tools#sunxi-nand-part</a></p> <h2>AUTHOR</h2>
<p>Ian Campbell &lt;ijc@debian.org&gt;</p>
