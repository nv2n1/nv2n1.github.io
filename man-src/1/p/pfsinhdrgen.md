---
title: "pfsinhdrgen(1)"
name: "pfsinhdrgen"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsinhdrgen/"
description: "pfsinhdrgen – Create a pfs stream with different exposures defined by hdrgen script."
---

<p>pfsinhdrgen – Create a pfs stream with different exposures defined by hdrgen script.</p>
 <h2>SYNOPSIS</h2>
<pre><code>pfsinhdrgen &lt;sample.hdrgen&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This program reads files defined in given hdrgen script and outputs them in a PFS stream. Each frame has a tag BV with corresponding brightness value (APEX standard). Larger BV corresponds to less exposure (darker image), necessary to capture a bright scene.</p>
<p>The generated PFS stream is to be used with photo-metric calibration software and with generators of HDR images.</p>
<p>HDRGEN script file is a plain text file in which each line contains: &lt;path_to_an_image&gt; &lt;inverse_of_exposure_time_in_seconds&gt; &lt;aperture_size&gt; &lt;iso_speed&gt; 0</p>
<p>In most cases it is convenient to use the jpeg2hdrgen program to create such a file automatically. In case it could not parse the exif information from jpeg files, it is necessary to create this file by hand. Below are the sample contents of such file:</p>
<p>&lt;--- cut here: sample.hdrgen /var/tmp/images/img08.jpg 4 2.8 100 0 /var/tmp/images/img09.jpg 58.8235 2.8 100 0 /var/tmp/images/img10.jpg 76.9231 2.8 100 0 /var/tmp/images/img11.jpg 322.581 2.8 100 0 /var/tmp/images/img12.jpg 400 2.8 100 0 &lt;--- cut here: sample.hdrgen</p>

 <h2>EXAMPLES</h2>
<dl> 
<dt>pfsinhdrgen sample.hdrgen | pfsview</dt> 
<dd> <p>View exposures defined in sample.hdrgen script.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>jpeg2hdrgen</b>(1) <b>pfshdrcalibrate</b>(1) <b>pfsinme</b>(1)</p> <h2>BUGS</h2>
<p>The command cannot handle files with a space in the name.</p>
<p>Please report bugs and comments on implementation to Grzegorz Krawczyk &lt;gkrawczyk@users.sourceforge.net&gt;.</p>
