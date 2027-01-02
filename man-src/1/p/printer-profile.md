---
title: "printer-profile(1)"
name: "printer-profile"
section: "1"
letter: "p"
url: "/docs/linux/man/1-printer-profile/"
description: "printer-profile – Profile using X-Rite ColorMunki and Argyll CMS"
---

<p>printer-profile – Profile using X-Rite ColorMunki and Argyll CMS</p> <h2>SYNOPSIS</h2>
<pre><code>printer-profile [options] manuf model [rgb|cmyk] [patches] [ink-limit]</code></pre><h2>DESCRIPTION</h2>
<p><b>printer-profile</b> prints a test chart, uses the ColorMunki instrument to scan it in, then computes an ICM profile using the Argyll Color Management System.</p>
<p>Manuf is &quot;sam&quot;. Model is &quot;clp-300&quot;, &quot;clp-315&quot;, &quot;clp-325&quot; or &quot;clp-365&quot;. <br/> Manuf is &quot;hp&quot;. Model is &quot;2600&quot; or &quot;cp1215&quot;. <br/> Manuf is &quot;km&quot;. Model is &quot;2300&quot; or &quot;2530&quot;. <br/> Manuf is &quot;dell&quot;. Model is &quot;1355&quot;.</p>
<p>&quot;rgb&quot; is the usual setting. &quot;patches&quot; is a multiple 196 per page.</p>
<p>Edit the script for additional models.</p>
 <h2>OPTIONS</h2><p> -b 1|2 Bits per pixel (1) <br/> -r XRESxYRES Resolution. Default=''. () <br/> -P rem-print Remote print (64-bit) machine, or none (amd) <br/> -S rem-scan Remote scan (ColorMunki) machine, or none (mac) <br/> -D lvl Debug level</p>
 <h2>EXAMPLES</h2>
<p>Profile the Samsung clp-315:</p>

<pre>$ printer-profile sam 315 rgb 196
</pre>
 <h2>BUGS</h2>
<p>gs 8.64 and before has problems with 32-bit machines and color profile data. Don't use!</p>
<p>You need Argyll_V1.5.1 or later.</p> <h2>FILES</h2>
<p><b>/usr/bin/printer-profile,</b> <b>/usr/share/foo2*/icm/testing.icm</b></p> <h2>SEE ALSO</h2>
<p>firefox http://www.xritephoto.com/html/colormunkisplash.htm <br/> firefox http://www.argyllcms.com/ <br/> firefox http://www.argyllcms.com/Argyll_V1.5.1_src.zip</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> http://foo2zjs.rkkda.com/</p>
