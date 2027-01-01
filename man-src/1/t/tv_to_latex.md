---

title: "tv_to_latex(1)"
name: "tv_to_latex"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_to_latex/"
description: "tv_to_latex – Convert XMLTV listings to LaTeX source."
---

<p>tv_to_latex – Convert XMLTV listings to LaTeX source.</p> <h2>SYNOPSIS</h2>
<pre><code>tv_to_latex [--help] [--with-desc] [--output FILE] [FILE...]</code></pre><h2>DESCRIPTION</h2>
<p>Read XMLTV data and output LaTeX source for a summary of listings. The programme titles, subtitles, times and channels are shown.</p>
<p><b>--with-desc</b> include programme description in output</p>
<p><b>--output FILE</b> write to FILE rather than standard output</p> <h2>SEE ALSO</h2>
<p><b>xmltv</b>(5).</p> <h2>AUTHOR</h2>
<p>Ed Avis, ed@membled.com</p> <h2>BUGS</h2>
<p>The LaTeX source generated is not perfect, it sometimes produces spurious blank lines in the output.</p>
