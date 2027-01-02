---
title: "make_db(1)"
name: "make_db"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make_db/"
description: "make_db – Create the image database needed by pixelize"
---

<p>make_db – Create the image database needed by pixelize</p> <h2>SYNOPSIS</h2>
<pre><code>make_db [OPTIONS] [image_files]</code></pre><h2>DESCRIPTION</h2>
<p><b>make_db</b> is a program that scans pictures and creates a file called <b>pic_db.dat</b> in the current directory. This file is used by <b>pixelize</b> when &quot;rendering&quot; images.</p>
<p>Unless the &quot;reset&quot; command line option is given, <b>make_db</b> will add provided files to the existing <b>pic_db.dat</b> file if they are not already referenced in this file.</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<p>Application options : <br/> -r, --reset Reinitialize database</p> <h2>FILES</h2>
<p><b>pic_db.dat</b> <br/> File containing a database of all pictures <b>pixelise</b> is going to use to match and replace against areas of the processed image.</p> <h2>BUGS</h2>
<p>Please report any bugs you find to Paul Wilkins &lt;pwilkins@lashwhip.com&gt;.</p> <h2>LICENCE</h2>
<p><b>make_db</b> is covered by the GNU General Public License (GPL), version 2 or later.</p> <h2>SEE ALSO</h2>
<p><b>pixelize</b> (1).</p> <h2>AUTHOR</h2>
<p>Paul Wilkins &lt;pwilkins@lashwhip.com&gt;</p>
