---

title: "susa2(1)"
name: "susa2"
section: "1"
letter: "s"
url: "/docs/linux/man/1-susa2/"
description: "susa2 – Find USNO-SA2.0 Catalog stars in a square on the sky"
---

<p>susa2 - Find USNO-SA2.0 Catalog stars in a square on the sky</p> <h2>Synopsis</h2>
<pre><code>susac [options] [-b or -j] ra dec</code></pre><h2>Description</h2>
<p><i>suac</i> finds all of the U.S. Naval Observatory SA2.0 Catalog objects in a specified region of the sky and lists their sky positions and magnitudes in order of brightness. Output is to standard out, unless the -w flag is set, in which case it goes to objectname.uac or search.uac. It is a link to scat.</p> <h2>Options</h2>
<p><b>-a</b> list single closest catalog source <b>-b &lt;RA&gt; &lt;Dec&gt;</b> Output B1950 (FK4) coordinates around this center <b>-d</b> Sort by distance from center instead of flux <b>-h</b> Print heading, else do not <b>-j &lt;RA&gt; &lt;Dec&gt;</b> Output J2000 (FK5) coordinates around this center <b>-m [&lt;bright magnitude&gt;] &lt;faint magnitude&gt;</b> Limiting catalog magnitude(s) (default none, bright -2 if only faint is given) <b>-n &lt;num&gt;</b> Number of brightest stars to print <b>-o &lt;name&gt;</b> Object name used to name output file <b>-r &lt;radius&gt;</b> Search radius in arcsec (default 10) <b>-s</b> Sort by right ascension instead of flux <b>-t</b> Tab table to standard output as well as file <b>-u &lt;num&gt;</b> Plate number for catalog sources (0=all) <b>-v</b> Verbose listing of processing intermediate results <b>-w</b> Write tab table output file imagename.uac</p> <h2>See Also</h2>
<p><a href="/docs/linux/man/1-scat/">scat</a>(1), <a href="/docs/linux/man/1-sua2/">sua2</a>(1), <a href="/docs/linux/man/1-imusa2/">imusa2</a>(1), <a href="/docs/linux/man/1-sgsc/">sgsc</a>(1)</p> <h2>Author</h2>
<p>Jessica Mink, SAO (jmink@cfa.harvard.edu)</p>
