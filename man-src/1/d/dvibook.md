---

title: "dvibook(1)"
name: "dvibook"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvibook/"
description: "dvibook – rearrange pages in DVI file into signatures"
---

<p>dvibook – rearrange pages in DVI file into signatures</p> <h2>SYNOPSIS</h2>
<pre><code>dvibook [ -q ] [ -s&lt;num&gt; ]
    [ -r ] [ -i infile ] [ -o outfile ] [
    infile [ outfile ] ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Dvibook</i> rearranges pages from a DVI file produced by TeX into ``signatures'' for printing books or booklets, creating a new DVI file usable by any of the TeX conversion programs.</p>
<p>The <i>-s</i> option selects the size of signature which will be used. The signature size is the number of sides which will be folded and bound together; the number given should be a multiple of four. The default is to use one signature for the whole file. Extra blank sides will be added if the file does not contain a multiple of four pages.</p>
<p>By default, dvibook rearranges the pages into left-hand side binding signatures; the <i>-r</i> option switches to right-hand side binding signatures. This might be useful for pTeX vertical writing (tate-kumi) documents.</p>
<p>Dvibook normally prints the page numbers of the pages rearranged; the <i>-q</i> option suppresses this.</p> <h2>AUTHOR</h2>
<p>Angus Duggan, from <a href="/docs/linux/man/1-dviselect/">dviselect</a>(1), by Chris Torek, University of Maryland. Currently maintained as part of TeX Live (https://tug.org/texlive).</p> <h2>SEE ALSO</h2>
<p>dvitodvi(1), <a href="/docs/linux/man/1-dviconcat/">dviconcat</a>(1), <a href="/docs/linux/man/1-dviselect/">dviselect</a>(1), <a href="/docs/linux/man/1-latex/">latex</a>(1), <a href="/docs/linux/man/1-tex/">tex</a>(1) <br/> <i>MC-TeX User's Guide</i></p> <h2>BUGS</h2>
<p><i>Dvibook</i> does not adjust the parameters in the postamble; however, since these values are normally used only to size certain structures in the output conversion programs, and the parameters never need to be adjusted upward, this has not proven to be a problem.</p>
