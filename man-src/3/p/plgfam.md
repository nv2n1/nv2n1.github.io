---
title: "plgfam(3)"
name: "plgfam"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgfam/"
description: "plgfam – Get family file parameters"
---

<p><b>plgfam</b> - Get family file parameters</p> <h2>SYNOPSIS</h2>
<pre><code>plgfam(p_fam, p_num, p_bmax)</code></pre><h2>DESCRIPTION</h2>
<p>Gets information about current family file, if familying is enabled. See the PLplot documentation for more information.</p>
<p>Redacted form: <b>plgfam(p_fam, p_num, p_bmax)</b></p>
<p>This function is used in examples 14 and 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_fam</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the current family flag value. If nonzero, familying is enabled for the current device.</dd> 
<dt><i>p_num</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the current family file number.</dd> 
<dt><i>p_bmax</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the maximum file size (in bytes) for a family file.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
