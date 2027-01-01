---
title: "ofx2qif(1)"
name: "ofx2qif"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ofx2qif/"
description: "ofx2qif – convert OFX files to QIF format"
---

<p>ofx2qif – convert OFX files to QIF format</p> <h2>SYNOPSIS</h2>
<pre><code>ofx2qif path_to_ofx_file/ofx_filename &gt; output_filename.qif</code></pre><h2>DESCRIPTION</h2>
<p><b>ofx2qif</b> is a OFX &quot;file&quot; to QIF (Quicken Interchange Format) converter. It was written as a second code example, and as a way for LibOFX to immediately provide something useful, and to give people a reason to try the library. It is not recommended that financial software use the output of this utility for OFX support. The QIF file format is very primitive, and much information is lost. The utility currently supports every transaction tags of the QIF format except the address lines, and supports many of the !Account tags. It should generate QIF files that will import successfully in just about every software with QIF support.</p> <h2>OPTIONS</h2>
<p>This program does not accept any command-line options.</p> <h2>CAVEATS</h2>
<p>The libofx maintainer does not plan on improving this utility much further, but contributions and patches are gladly accepted. If you are interested in hacking on <b>ofx2qif</b>, links to QIF documentation are available on the LibOFX home page.</p>
<p>Note that all error output is disabled by default.</p> <h2>AUTHOR</h2>
<p>Benoit Grégoire &lt;benoitg@coeus.ca&gt;</p> <h2>HISTORY</h2>
<p><b>ofx2qif</b> is meant to be the C code example and demo of the libofx library. It uses many of the functions and structures of the LibOFX API.</p> <h2>COPYRIGHT</h2>
<p><b>ofx2qif</b> is Copyright 2002 by Benoit Grégoire &lt;benoitg@coeus.ca&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p>This manual page was written by Bryan Donlan &lt;bdonlan@gmail.com&gt;, for the Debian GNU/Linux system (but may be used by others). As portions of this manual page are derived from source code comments, this manual page is also licensed under the terms above.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ofxdump/">ofxdump</a></b>(1), <b><a href="/docs/linux/man/1-ofxconnect/">ofxconnect</a></b>(1)</p>
<p>&lt;http://libofx.sourceforge.net/&gt;</p>
