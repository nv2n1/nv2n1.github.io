---

title: "geteltorito(1)"
name: "geteltorito"
section: "1"
letter: "g"
url: "/docs/linux/man/1-geteltorito/"
description: "geteltorito – an El Torito boot image extractor"
---

<p>geteltorito – an El Torito boot image extractor</p> <h2>SYNOPSIS</h2>
<pre><code>geteltorito &lt;image|device&gt; [-o outputfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>geteltorito</b> is a Perl script which extracts the initial/default <b>El Torito</b> boot image from a CD if one exists. It will not extract any of other boot images that are allowed by the El Torito standard.</p>
<p>The boot image file is written to <b>stdout</b> and all other information (e.g., image type and size) is written to <b>stderr</b>. To write the image to a file instead of <b>stdout</b>, specify the output filename using <b>-o</b> <i>filename</i>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-genisoimage/">genisoimage</a></b>(1), <b><a href="/docs/linux/man/1-isoinfo/">isoinfo</a></b>(1).</p> <h2>AUTHOR</h2>
<p>geteltorito was written by Rainer Krienke &lt;krienke@uni-koblenz.de&gt;.</p>
<p>This manual page was written by Eduard Bloch &lt;blade@debian.org&gt; based on README.geteltorito from geteltorito-0.4 package.</p>
