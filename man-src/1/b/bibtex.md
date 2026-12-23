---

title: "bibtex(1)"
name: "bibtex"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bibtex/"
description: "bibtex – make a bibliography for (La)TeX"
---

<p>bibtex – make a bibliography for (La)TeX</p> <h2>SYNOPSIS</h2>
<pre><code>bibtex [-min-crossrefs=number]
    [-terse] auxname[.aux]</code></pre><h2>DESCRIPTION</h2>
<p>BibTeX reads the top-level auxiliary (<b>.aux</b>) file <i>auxname</i> that was output during (typically) the running of <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1) or <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1), and creates a bibliography (<b>.bbl</b>) file that will be incorporated into the document on subsequent runs of LaTeX or TeX.</p>
<p>BibTeX looks up, in bibliographic database (<b>.bib</b>) files specified by the \bibliography command, the entries specified by the \cite and \nocite commands in the LaTeX or TeX source file. It formats the information from those entries according to instructions in a bibliography style (<b>.bst</b>) file (specified by the \bibliographystyle command), and it outputs the results to the <b>.bbl</b> file.</p>
<p>The LaTeX manual explains what a LaTeX source file must contain to work with BibTeX. Appendix B of the manual describes the format of the <b>.bib</b> files.</p>
<p>The short `BibTeXing' (``btxdoc'') document describes extensions and details of this format, and gives other useful hints for using BibTeX.</p>
<p>BibTeX can also be used with plain TeX, via \input btxmac; the interface is essentially the same as LaTeX. The support is included in <b><a href="/docs/linux/man/1-eplain/">eplain</a></b>(1), and the Eplain manual explains the usage, which is essentially the same as in LaTeX: https://tug.org/eplain/doc/eplain.html#Citations</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<p>The <b>-min-crossrefs</b> option defines the minimum number of <b>crossref</b> required for automatic inclusion of the crossref base entry in the citation list; the default is two. To avoid these automatic inclusions altogether, give this option a sufficiently large number, and be sure to remove any previous <b>.aux</b> and <b>.bbl</b> files. Otherwise the option may appear to have no effect, since BibTeX will have added the citation for the base entry to the <b>.aux</b> file, and nothing will remove it.</p>
<p>With the <b>-terse</b> option, BibTeX operates silently. Without it, a banner and progress reports are printed on stdout.</p>
<p>The standard <b>-help</b> and <b>-version</b> options are also supported.</p> <h2>ENVIRONMENT</h2>
<p>BibTeX searches the directories in the path defined by the BSTINPUTS environment variable for <b>.bst</b> files. If BSTINPUTS is not set, it uses the system default. For <b>.bib</b> files, it uses the BIBINPUTS environment variable if that is set, otherwise the default. See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for the details of the searching.</p>
<p>If the environment variable TEXMFOUTPUT is set, BibTeX attempts to put its output files in it, if they cannot be put in the current directory. Again, see <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1). No special searching is done for the <b>.aux</b> file.</p> <h2>FILES</h2>
<dl> 
<dt><i>*.bst</i></dt> 
<dd>Bibliography style files.</dd> 
<dt><i>btxdoc.tex</i></dt> 
<dd>``BibTeXing'' - documentation for BibTeX users</dd> 
<dt><i>btxhak.tex</i></dt> 
<dd>``Designing BibTeX Styles'' - documentation for .bst writers</dd> 
<dt><i>btxdoc.bib</i></dt> 
<dd>database file for those two documents</dd> 
<dt><i>xampl.bib</i></dt> 
<dd>database file giving examples of all standard entry types</dd> 
<dt><i>btxbst.doc</i></dt> 
<dd>template file and documentation for the standard styles</dd> 
<dt><i>btxmac.tex</i></dt> 
<dd>BibTeX for plain TeX</dd>
</dl>
<p>All those files should be available somewhere on your system. Running <i>texdoc btxdoc</i> (or <i>btxhak</i>) may display the above documents.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b><a href="/docs/linux/man/1-eplain/">eplain</a></b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p>
<p>BibTeX home page: https://tug.org/bibtex <br/> Bib-related CTAN topics: https://ctan.org/topic/:B <br/> BibTeX package page on CTAN: https://ctan.org/pkg/bibtex <br/> (which has links to the above documents, among others).</p>
<p>Leslie Lamport, <i>LaTeX: A Document Preparation System</i>, Addison-Wesley.</p>
<p>Bibliography support in plain TeX: https://tug.org/eplain/doc/eplain.html#Citations</p>
<p>BibTeX chapter in the Web2c manual: https://tug.org/texinfohtml/web2c.html#BibTeX</p>
<p>Typeset source code for BibTeX: https://ctan.org/pkg/knuth-pdf</p>
<p>Thanks to Nelson Beebe, the University of Utah has a vast collection of <i>.bib</i> files available, including entries for all the standard TeX books and a complete bibliography for <i>TUGboat</i>. Nelson also provides this information page on BibTeX: <br/> https://ftp.math.utah.edu/pub/bibnet/bibtex-info.html <br/> and a large collection of BibTeX-related tools: <br/> https://www.math.utah.edu/~beebe/software/bibtex-bibliography-tools.html</p> <h2>AUTHOR</h2>
<p>Oren Patashnik, Stanford University. This man page describes the Web2c (TeX Live) version of BibTeX. Other ports of BibTeX do not have the same path searching implementation or the same command-line options.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/biblio</p>
