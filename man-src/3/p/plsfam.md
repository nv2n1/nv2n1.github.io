---
title: "plsfam(3)"
name: "plsfam"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsfam/"
description: "plsfam – Set family file parameters"
---

<p><b>plsfam</b> - Set family file parameters</p> <h2>SYNOPSIS</h2>
<pre><code>plsfam(fam, num, bmax)</code></pre><h2>DESCRIPTION</h2>
<p>Sets variables dealing with output file familying. Does nothing if familying not supported by the driver. This routine, if used, must be called before initializing PLplot. See the PLplot documentation for more information.</p>
<p>Redacted form: <b>plsfam(fam, num, bmax)</b></p>
<p>This function is used in examples 14 and 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>fam</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Family flag (Boolean). If nonzero, familying is enabled.</dd> 
<dt><i>num</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Current family file number.</dd> 
<dt><i>bmax</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Maximum file size (in bytes) for a family file.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
