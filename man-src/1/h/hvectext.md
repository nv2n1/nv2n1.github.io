---
title: "hvectext(1)"
name: "hvectext"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hvectext/"
description: "hvectext – construct Geomview VECT text object from Hershey fonts"
---

<p>hvectext – construct Geomview VECT text object from Hershey fonts</p> <h2>SYNOPSIS</h2>
<pre><code>hvectext [-w totallength] [-s textheight] [-plane xy|xz|yz] [-at X Y Z] [-align n|s|e|w|ne|nw|se|sw|c] [-hershey fontfile.gsf] [--] text string ...</code></pre><h2>DESCRIPTION</h2>
<p><b>Hvectext</b> generates a Geomview/OOGL vector-text object, of given height or total length (default <b>-s .25</b>). It aligns the given 3-D point (default <b>-at 0 0 0</b>) with the given corner of the text (default <b>-align c</b>). Alignment specs are like geographic directions; <b>-align sw</b> puts the ``at'' point at the ``southwest'' corner of the text, so that its lower left corner is at that coordinate.</p>
<p>The corresponding VECT object is written to standard output. If no non-blank text characters are given, <b>hvectext</b> produces a null geom object (&quot;{ }&quot;) as output.</p>
<p>The special option <b>--</b> marks the end of options; it's useful in case the text itself begins with a hyphen.</p>
<p><b>Hvectext</b> accepts Ghostscript Hershey fonts; the built-in default is Hershey-Plain-Simplex a.k.a. hrpl_s.gsf. Others of interest: hrsy_r.gsf (Symbol), hrpl_t.gsf (Triplex). For a complete list, see all the Ghostscript font files of nontrivial size whose names begin with &quot;hr&quot;.</p>
<p>Although there's no way to switch fonts within the string, the first line of output from hvectext is an OOGL comment resembling:</p>
<pre># Continue with: -align sw -plane xy -s 0.25 -at 1.24378 0 0</pre><p>giving options for hvectext to continue the string where it left off.</p><h2>ENVIRONMENT</h2>
<p>GS_FONTPATH, if present, is a colon-separated list of directories in which Hershey font files are sought.</p> <h2>FILES</h2>
<p><b>perl</b> (either version 4 or 5) must be installed.</p>
<p><b>/usr/local/lib/ghostscript/fonts</b> is searched if <b>-hershey</b> is given and <b>GS_FONTPATH</b> isn't set.</p>
