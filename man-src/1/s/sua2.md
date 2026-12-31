---

title: "sua2(1)"
name: "sua2"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sua2/"
description: "sua2 – Find USNO-A2.0 Catalog stars in a square on the sky"
---

<p>sua2 - Find USNO-A2.0 Catalog stars in a square on the sky</p> <h2>Synopsis</h2>
<pre><code>sua2 [options] ra dec system</code></pre><h2>Description</h2>
<p><i>suac</i> finds all of the U.S. Naval Observatory A2.0 Catalog objects in a specified region of the sky and lists their sky positions and magnitudes in order of brightness. Output is to standard out, unless the -w flag is set, in which case it goes to objectname.uac or search.uac. It is a link to scat.</p> <h2>Options</h2>
<p><b>-a</b> list single closest catalog source <b>-b</b> Output B1950 (FK4) coordinates <b>-d</b> Sort by distance from center instead of flux <b>-e</b> Output ecliptic coordinates <b>-f</b> Output search center for other programs <b>-g</b> Output galactic coordinates <b>-h</b> Print heading, else do not <b>-i</b> Print catalog object name, not catalog number (=ua2_region_number) <b>-j</b> Output J2000 (FK5) coordinates <b>-l</b> Print center and closest star on one line <b>-m [&lt;bright magnitude&gt;] &lt;faint magnitude&gt;</b> Limiting catalog magnitude(s) (default none, bright -2 if only faint is given) <b>-n &lt;num&gt;</b> Number of brightest stars to print <b>-o &lt;name&gt;</b> Object name used to name output file <b>-p</b> Sort by distance from search center instead of brightness <b>-q &lt;years&gt;</b> Equinox of output positions in years <b>-r &lt;radius&gt;</b> Search box half-width in arcsec or dd:mm:ss If negative, this is a radius; if two numbers, first is in right ascension, second is in declination. (default is 10, that is a 20x20 arcsec box) <b>-s</b> Sort by right ascension instead of flux <b>-t</b> Tab table output <b>-u &lt;num&gt;</b> Print X Y instead of number in front of non-tab entry <b>-v</b> Verbose listing of processing intermediate results <b>-w</b> Write tab table output file imagename.uac <b>-y</b> Epoch of output positions in years</p> <h2>See Also</h2>
<p><a href="/docs/linux/man/1-scat/">scat</a>(1), susac(1), imuac(1), <a href="/docs/linux/man/1-sgsc/">sgsc</a>(1)</p> <h2>Author</h2>
<p>Jessica Mink, SAO (jmink@cfa.harvard.edu)</p>
