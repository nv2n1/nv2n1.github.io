---
title: "update-publicfile-contenttype(1)"
name: "update-publicfile-contenttype"
section: "1"
letter: "u"
url: "/docs/linux/man/1-update-publicfile-contenttype/"
description: "update-publicfile-contenttype – generate a CT-style envdir from mime.types formatted input"
---

<p>update-publicfile-contenttype – generate a CT-style envdir from mime.types formatted input</p> <h2>SYNOPSIS</h2>
<pre><code>update-publicfile-contenttype directory</code></pre><h2>DESCRIPTION</h2>
<p><b>update-publicfile-contentype</b> generates a CT-style envdir under <i>directory</i> from <i>/etc/mime.types</i> formatted input on stdin. The file <i>/etc/mime.types</i> is described by Brian White and others, development started in the late 1990s. If <i>/etc/mime.types</i> contains e.g. a line <b>image/jpeg jpeg jpg</b>, then this script would create the files <i>CT_jpeg</i>, <i>CT_jpg</i>, <i>CT_JPEG</i> and <i>CT_JPG</i> in <i>directory</i>, all containing image/jpeg as the first line.</p>
<p>If <b>publicfile</b> with Uwe Ohse's filetype patch, e.g. as shipped with the publicfile package for Debian, finds an unknown file extension <i>.ext</i>, <b>envdir</b> looks for a file called CT_ext. If this file exists, <b>publicfile</b> will use its first line as the MIME type.</p> <h2>USAGE</h2>
<p>Call this script as e.g.</p> 
<pre>update-publicfile-contenttype /etc/publicfile/mime \
 &lt;/etc/mime.type</pre> <p>Make publicfile use the generated envdir under <i>/etc/publicfile/mime</i> by adjusting <i>/etc/publicfile/httpd/run</i>: replace the last two words (likely &quot;httpd /etc/publicfile/file&quot;) by &quot;envdir /etc/publicfile/mime httpd /etc/publicfile/file&quot;. The complete file <i>/etc/publicfile/httpd/run</i> could e.g. be</p> 
<pre>#!/bin/sh
exec 2&gt;&amp;1
exec envuidgid www-data softlimit -o20 -d100000 \
 tcpserver -vDRHl0 -b50 -c100 0 80 \
 envdir /etc/publicfile/mime httpd /etc/publicfile/file</pre> <h2>BUGS</h2>
<p>The script does does not do any error checking. If needed permissions are lacking, behaviour is undefined. The script ignores and possibly overwrites any already CT_ext files present.</p> <h2>AUTHOR</h2>
<p>Written by Joost van Baal-Ilić.</p>
<p>No copyright is claimed. The <b>update-publicfile-contenttype</b> code and this manpage are in the public domain; do with it what you wish.</p> <h2>SEE ALSO</h2>
<p>A description of Uwe Ohse's filetype patch ⟨URL: https://cliffle.com/blog/publicfile-patches/ ⟩ by Cliff L. Biffle. The authors publicfile website ⟨URL: http://mdcc.cx/publicfile/ ⟩.</p>
