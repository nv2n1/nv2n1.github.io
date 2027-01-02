---
title: "wml::des::lowsrc(3)"
name: "wml-des-lowsrc"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-des-lowsrc/"
description: "wml::des::lowsrc – Create Image and LOWSRC-Attribute for IMG-Tag"
---

<p>wml::des::lowsrc – Create Image and LOWSRC-Attribute for IMG-Tag</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::des::lowsrc
 &lt;img ...src="image.ANY" &lt;lowsrc "image.ANY"&gt; ...&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This creates an <i>image.lowsrc.ANY</i> file out of the <i>image.ANY</i> one containing only a monochrome bitmap (black/white) of the image's content and prints out the corresponding &quot;lowsrc=&quot;image.lowsrc.gif&quot;&quot; string.</p>
<p>This include file needs the external program <i>convert</i> from the <i>ImageMagick</i> package which can be found on http://www.wizards.dupont.com/cristy/.</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P3
 External: convert (PATH)
</pre> <h2>SEE ALSO</h2>
<p>ImageMagick</p>
