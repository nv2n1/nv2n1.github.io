---

title: "cefconv(1)"
name: "cefconv"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cefconv/"
description: "cefconv – convert a TeX document containing CEF macros into `preprocessed' form."
---

<p>cefconv – convert a TeX document containing CEF macros into `preprocessed' form.</p> <h2>SYNOPSIS</h2>
<pre><code>cefconv &lt; infile &gt; outfile</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Chinese Encoding Framework</b> (<b>CEF</b>) developed by Christian Wittern &lt;cwittern@conline.central.de&gt; makes it possible to include CJK characters in various encodings using the SGML macros <b>&amp;CX-aabb;</b> for Big 5 and CNS encoding and <b>&amp;U-aabb;</b> for Unicode (<b>X</b> denotes a number between 0 and 7; 0 represents Big 5 encoding, 1-7 CNS encoding planes 1-7. <b>aabb</b> is either a decimal or hexadecimal number)</p>
<p><b>cefconv</b> converts the CEF macros into a form which can directly processed with LaTeX 2e.</p>
<p>This filter is part of the <b>CJK</b> macro package for LaTeX 2e.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sjisconv/">sjisconv</a></b>(1), <b><a href="/docs/linux/man/1-bg5conv/">bg5conv</a></b>(1), <b><a href="/docs/linux/man/1-cef5conv/">cef5conv</a></b>(1), <b><a href="/docs/linux/man/1-cefsconv/">cefsconv</a></b>(1), <b><a href="/docs/linux/man/1-extconv/">extconv</a></b>(1), <br/> the <b>CJK</b> documentation files.</p> <h2>AUTHOR</h2>
<p>Werner Lemberg &lt;wl@gnu.org&gt;</p>
