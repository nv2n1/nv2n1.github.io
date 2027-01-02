---
title: "wml::des::preload(3)"
name: "wml-des-preload"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-des-preload/"
description: "wml::des::preload – Preload Images"
---

<p>wml::des::preload – Preload Images</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::des::preload
 &lt;preload src=&lt;image filename&gt; via=&lt;trick&gt;&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This include file provides the &quot;&lt;preload&gt;&quot; tag which can be used to preload images. Such preloading is usually done to speedup access for following pages. Currently there are only a few tricks how this can be done.</p>
<p>The following combinations are currently supported:</p>
<dl> 
<dt>&quot;src=&quot;<i>anyimage</i> &quot;via=size&quot;</dt> 
<dd>Preloads the image <i>anyimage</i> by using an &quot;&lt;img&gt;&quot; tag with the attributes &quot;width=1 height=1&quot; which leads to the loading of the image but only to a 1 pixel in display. <p>Advantage: Works for all browsers.</p> <p>Disadvantage: This approach has the nasty side-effect of an occurring 1 pixel in display because &quot;width=0 height=0&quot; does not work as expected in most browsers (especially in Netscape 4.x). So, position your &quot;&lt;preload&gt;&quot; tag somewhere it does not destroy the look and feel of your page.</p> </dd> 
<dt>&quot;src=&quot;<i>anyimage</i> &quot;via=js&quot;</dt> 
<dd>Preloads the image <i>anyimage</i> by using a JavaScript snippet which loads the image by declaring an unused &quot;Image&quot; object. <p>Advantage: Silently preloads the image without displaying anything.</p> <p>Disadvantage: Only works for browsers with a JavaScript implementation and only for those who support the &quot;Image&quot; object (currently NS/3, NS/4, IE/4).</p> </dd>
</dl> <h2>AUTHORS</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
 Denis Barbier
 barbier@engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2
 External: --
</pre> <h2>SEE ALSO</h2>
<p><b>wml::std::tags</b>(3) HTML 3.2 &quot;&lt;img&gt;&quot; tag.</p>
