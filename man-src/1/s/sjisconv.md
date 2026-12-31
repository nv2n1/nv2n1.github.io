---

title: "sjisconv(1)"
name: "sjisconv"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sjisconv/"
description: "sjisconv – convert a TeX document in SJIS encoding into `preprocessed' form."
---

<p>sjisconv – convert a TeX document in SJIS encoding into `preprocessed' form.</p> <h2>SYNOPSIS</h2>
<pre><code>sjisconv &lt; infile &gt; outfile</code></pre><h2>DESCRIPTION</h2>
<p>SJIS encoding for Japanese uses the characters {, }, and \ which have special meanings in TeX documents.</p>
<p>After processing a LaTeX 2e document which contains SJIS characters with <b>sjisconv</b> you need not care about these special characters.</p>
<p>This filter is part of the <b>CJK</b> macro package for LaTeX 2e.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bg5conv/">bg5conv</a></b>(1), <b><a href="/docs/linux/man/1-cefconv/">cefconv</a></b>(1), <b><a href="/docs/linux/man/1-cef5conv/">cef5conv</a></b>(1), <b><a href="/docs/linux/man/1-cefsconv/">cefsconv</a></b>(1), <b><a href="/docs/linux/man/1-extconv/">extconv</a></b>(1), <br/> the <b>CJK</b> documentation files.</p> <h2>AUTHOR</h2>
<p>Werner Lemberg &lt;wl@gnu.org&gt;</p>
