---

title: "tv_count(1)"
name: "tv_count"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_count/"
description: "tv_count – Count (and print) the number of channels and programmes in an XMLTV file."
---

<p>tv_count – Count (and print) the number of channels and programmes in an XMLTV file.</p> <h2>SYNOPSIS</h2>
<pre><code>tv_count -i FILE</code></pre><h2>DESCRIPTION</h2>
<p>Read XMLTV listings and print a count of the number of channels and number of programmes in the file.</p> <h2>EXAMPLE</h2>
<p>To print counts of all channels and programmes in the file called <i>listings.xml</i>:</p>

<pre>  tv_count -i listings.xml
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmltv/">XMLTV</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Copyright Geoff Westcott, February 2013.</p>
<p>This code is distributed under the GNU General Public License v2 (GPLv2) .</p>
