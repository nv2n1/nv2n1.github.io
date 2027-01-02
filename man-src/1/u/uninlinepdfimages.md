---
title: "uninlinepdfimages(1)"
name: "uninlinepdfimages"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uninlinepdfimages/"
description: "uninlinepdfimages – Save copies of all PDF JPG images to a directory"
---

<p>uninlinepdfimages – Save copies of all PDF JPG images to a directory</p> <h2>SYNOPSIS</h2>
<pre><code> uninlinepdfimages [options] infile.pdf [outfile.pdf]
 Options:
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><h2>DESCRIPTION</h2>
<p>Searches the PDF for images and lists them on STDOUT in one of the following formats:</p>

<pre>  Image &lt;n&gt; page &lt;p&gt;, (w,h)=(&lt;w&gt;,&lt;h&gt;), ref &lt;label&gt; = object &lt;objnum&gt;, length &lt;l&gt;\n&quot;;
  Image &lt;n&gt; page &lt;p&gt;, (w,h)=(&lt;w&gt;,&lt;h&gt;), inline
</pre> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p><i>crunchjpgs</i></p>
<p><i>extractallimages</i></p>
<p><i>extractjpgs</i></p>
<p><i>listimages</i></p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
