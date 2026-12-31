---

title: "extconv(1)"
name: "extconv"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extconv/"
description: "extconv – convert a TeX document in either Big 5+ or GBK encoding into `preprocessed' form."
---

<p>extconv – convert a TeX document in either Big 5+ or GBK encoding into `preprocessed' form.</p> <h2>SYNOPSIS</h2>
<pre><code>extconv &lt; infile &gt; outfile</code></pre><h2>DESCRIPTION</h2>
<p>Big 5+ and GBK encodings use the characters {, }, and \ which have special meanings in TeX documents.</p>
<p>After processing a LaTeX 2e document which contains such characters with <b>extconv</b> you need not care about these special characters.</p>
<p>This filter is part of the <b>CJK</b> macro package for LaTeX 2e.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bg5conv/">bg5conv</a></b>(1), <b><a href="/docs/linux/man/1-sjisconv/">sjisconv</a></b>(1), <b><a href="/docs/linux/man/1-cefconv/">cefconv</a></b>(1), <b><a href="/docs/linux/man/1-cef5conv/">cef5conv</a></b>(1), <b><a href="/docs/linux/man/1-cefsconv/">cefsconv</a></b>(1), <br/> the <b>CJK</b> documentation files.</p> <h2>AUTHOR</h2>
<p>Werner Lemberg &lt;wl@gnu.org&gt;</p>
