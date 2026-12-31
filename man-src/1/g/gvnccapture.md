---

title: "gvnccapture(1)"
name: "gvnccapture"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gvnccapture/"
description: "gvnccapture – VNC screenshot capture"
---

<p>gvnccapture – VNC screenshot capture</p> <h2>SYNOPSIS</h2>
<pre><code>gvnccapture [OPTION]... [HOST][:DISPLAY] FILENAME</code></pre><h2>DESCRIPTION</h2>
<p>Capture a screenshot of the VNC desktop at HOST:DISPLAY saving to the image file FILENAME. If HOST is omitted it defaults to &quot;localhost&quot;, if :DISPLAY is omitted, it defaults to &quot;:1&quot;. FILENAME must end in a known image format extension (eg &quot;.png&quot;, &quot;.jpeg&quot;). Supported options are</p>
<dl> 
<dt>--help, -?</dt> 
<dd>Display command line help information</dd> 
<dt>--quiet, -q</dt> 
<dd>Do not display information on the console when capturing the screenshot, with the exception of any password prompt.</dd> 
<dt>--debug, -d</dt> 
<dd>Display verbose debugging information on the console</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 upon successful screen capture, otherwise it is a non-zero integer</p> <h2>EXAMPLES</h2>
<pre> # gvnccapture localhost:1 desktop.png
 Password:
 Connected to localhost:1
 Saved display to desktop.png
</pre> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;dan@berrange.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Daniel P. Berrange &lt;dan@berrange.com&gt;.</p>
<p>License LGPLv2+: GNU Lesser GPL version 2 or later &lt;http://gnu.org/licenses/gpl.html&gt;.</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-vinagre/">vinagre</a></b>(1)</p>
