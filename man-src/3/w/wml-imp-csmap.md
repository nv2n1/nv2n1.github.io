---
title: "wml::imp::csmap(3)"
name: "wml-imp-csmap"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-imp-csmap/"
description: "wml::imp::csmap – Import External Server-Side Map as Inlined Client-Side Map"
---

<p>wml::imp::csmap – Import External Server-Side Map as Inlined Client-Side Map</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::imp::csmap
 &lt;a href="foo.map"&gt;
 &lt;img src="foo.gif" alt="test" ismap usemap="#foo.cmap" border=0&gt;&lt;/a&gt;
 &lt;csmap from="foo.map" type="ncsa" name="foo.cmap"&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This tag converts a externally stored server-side map (either NCSA or CERN format) to an inlined client-side map. This is done via the external program <b>wml_aux_map2html</b>(3).</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P3
 External: wml_aux_map2html (PATH)
</pre> <h2>SEE ALSO</h2>
<p><b>wml_aux_map2html</b>(3)</p>
