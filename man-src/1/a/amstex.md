---

title: "amstex(1)"
name: "amstex"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amstex/"
description: "amstex – structured mathematical text formatting and typesetting"
---

<p>amstex – structured mathematical text formatting and typesetting</p> <h2>SYNOPSIS</h2>
<pre><code>amstex [first-line]</code></pre><h2>DESCRIPTION</h2>
<p>The AmSTeX language is described in the book <i>The Joy of TeX</i>, available from https://ctan.org/pkg/joy-of-tex.</p>
<p>AmSTeX is a TeX format (macro package), not a modification to the TeX source program, so all the capabilities described in <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) are present; see <a href="/docs/linux/man/1-tex/">tex</a>(1) for details of command-line parsing, etc.</p>
<p>AmSTeX was developed by the American Mathematical Society, and used in their publishing program for many years. However, it is no longer developed or used by them. Instead, authors are encouraged to use LaTeX, likely with the <i>amsmath</i> package among others, which provides many useful mathematical features. The AmSTeX format is still provided for the sake of supporting existing documents.</p>
<p>In the past, there were also formats named <i>amslatex</i> and <i>lamstex</i> which combined AmSTeX and LaTeX in various ways. These are no longer distributed; standard LaTeX is now what's recommended.</p>
<p>The AmSTeX macros have extensive support for math typesetting. In general, like LaTeX, they encourage writers to think about the content of their documents, rather than the form. The ideal, not always realized, is to have no formatting commands (like “switch to italic” or “skip 2 picas”) in the document at all; instead, everything is done by generic markup instructions: “emphasize”, “start a section”.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p> <h2>ENVIRONMENT</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p> <h2>BUGS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p>
<p>Michael Spivak, <i>The Joy of TeX</i>, 2nd edition, American Mathematical Society, 1990, ISBN 0-8218-2997-1. <br/> https://ctan.org/pkg/joy-of-tex <br/> amsguide: Documentation for AmSTeX. <br/> amsmath package page on CTAN: https://ctan.org/pkg/amsmath <br/> AmSTeX package page on CTAN: https://ctan.org/pkg/amstex</p>
