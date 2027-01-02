---
title: "iv2toiv1(1)"
name: "iv2toiv1"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iv2toiv1/"
description: "iv2toiv1 – converts Inventor 2.0 files to the Inventor 1.0 format"
---

<p>iv2toiv1 – converts Inventor 2.0 files to the Inventor 1.0 format</p> <h2>SYNOPSIS</h2>
<pre><code>iv2toiv1 infile outfile</code></pre><h2>DESCRIPTION</h2>
<p><i>iv2toiv1</i> reads the input file <i>infile</i> and writes it to the output file <i>outfile</i> in Inventor 1.0 format.</p> <h2>NOTES</h2>
<p>Because of differences between the 1.0 and 2.0 file formats, some data may be lost during the conversion to 1.0. For instance, the 2.0 file format for <i>SoSeparator</i> contains fields for caching and culling, but the 1.0 format for <i>SoSeparator</i> has no fields. This information is lost during the conversion process.</p> <h2>FILES</h2>
<p>/usr/share/data/models/* - Sample Inventor 2.0 data files</p> <h2>SEE ALSO</h2>
<p>inventor, ivdowngrade, ivcat</p>
