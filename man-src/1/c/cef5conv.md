---

title: "cef5conv(1)"
name: "cef5conv"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cef5conv/"
description: "cef5conv – convert a TeX document in Big 5 encoding containing CEF macros into `preprocessed' form."
---

<p>cef5conv – convert a TeX document in Big 5 encoding containing CEF macros into `preprocessed' form.</p> <h2>SYNOPSIS</h2>
<pre><code>cef5conv &lt; infile &gt; outfile</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Chinese Encoding Framework</b> (<b>CEF</b>) developed by Christian Wittern &lt;cwittern@conline.central.de&gt; makes it possible to include CJK characters in various encodings using the SGML macros <b>&amp;CX-aabb;</b> for Big 5 and CNS encoding and <b>&amp;U-aabb;</b> for Unicode (<b>X</b> denotes a number between 0 and 7; 0 represents Big 5 encoding, 1-7 CNS encoding planes 1-7. <b>aabb</b> is either a decimal or hexadecimal number).</p>
<p><b>cef5conv</b> converts the CEF macros of a Big 5 encoded document together with the Big5 encoding itself into a form which can directly processed with LaTeX 2e. It is identical to</p>
<dl> 
 
<dd><b>bg5conv</b> &lt; <i>infile</i> | <b>cefconv</b> &gt; <i>outfile</i></dd>
</dl>
<p>This filter is part of the <b>CJK</b> macro package for LaTeX 2e.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sjisconv/">sjisconv</a></b>(1), <b><a href="/docs/linux/man/1-bg5conv/">bg5conv</a></b>(1), <b><a href="/docs/linux/man/1-cefconv/">cefconv</a></b>(1), <b><a href="/docs/linux/man/1-cefsconv/">cefsconv</a></b>(1), <b><a href="/docs/linux/man/1-extconv/">extconv</a></b>(1), <br/> the <b>CJK</b> documentation files.</p> <h2>AUTHOR</h2>
<p>Werner Lemberg &lt;wl@gnu.org&gt;</p>
