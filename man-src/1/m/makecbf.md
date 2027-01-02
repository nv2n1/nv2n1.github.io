---
title: "makecbf(1)"
name: "makecbf"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makecbf/"
description: "makecbf – convert detector images to CBF format"
---

<p>makecbf – convert detector images to CBF format</p> <h2>SYNOPSIS</h2>
<pre><code>makecbf imagefile cbffile</code></pre><h2>DESCRIPTION</h2>
<p><b>makecbf</b> is a program to convert certain detector images to CBF format. Currently, the program knows how to convert images from the following detector types:</p>
<dl> 
<dt>MAR180, MAR300, MAR345 and ADSC quantum.</dt> 

</dl>
<p><b>makecbf</b> writes the CBF-format image to disk, reads it in again, and then compares it to the original. <b>makecbf</b> works only from stated files on disk, so that random I/O can be used.</p>
 <h2>SEE ALSO</h2>
<p><b>cif2cbf</b>(1), <b>convert_image</b>(1), <b>img2cif</b>(1).</p>
 <h2>AUTHOR</h2>
<p><b>makecbf</b> was written by Herbert J. Bernstein.</p>
<p>This manual page was written by Morten Kjeldgaard &lt;mok@bioxray.au.dk&gt;, for the Debian project (but may be used by others).</p>
