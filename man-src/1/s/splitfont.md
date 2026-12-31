---

title: "splitfont(1)"
name: "splitfont"
section: "1"
letter: "s"
url: "/docs/linux/man/1-splitfont/"
description: "splitfont – extract characters from an ISO-type font."
---

<p>splitfont – extract characters from an ISO-type font.</p>
 <h2>SYNOPSIS</h2>
<pre><code>splitfont fontfile &lt;character range&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>The command <b>splitfont</b> removes characters from a given font file; it removes all the specified characters from the named font file.</p>
<p>This works for Linux console fonts, without PSF headers, and containing just 256 characters.</p>
<p>The character range is of the form</p>

<p>17,23-30,</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-setfont/">setfont</a></b>(8)</p>
