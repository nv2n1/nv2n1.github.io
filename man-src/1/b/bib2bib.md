---

title: "bib2bib(1)"
name: "bib2bib"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bib2bib/"
description: "BibX2bib – Filter BibTeX data bases"
---

<p>BibX2bib – Filter BibTeX data bases</p>
 <h2>SYNOPSIS</h2>
<pre><code>bib2bib [options] &lt;filename&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p><b>bib2bib</b> is a filter tool that reads one or several bibliography files, filters the entries with respect to a given criterion, and outputs the list of selected keys together with a new bibliography file containing only the selected entries. If no input file is given then input is taken from the standard input.</p>
<p>Additionally, <b>bib2bib</b> may output a file containing all the keys of entries that satisfy the condition. This second file is suitable for input as option <b>-citefile</b> to <b>bibtex2html</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-ob</b><i> filename</i></dt> 
<dd>specify the filename where the selected entries are output. If not given, it defaults to standard output.</dd> 
<dt><b>-oc</b><i> filename</i></dt> 
<dd>specify the filename where the list of selected keys is output. If not given, this file is not created.</dd> 
<dt><b>-c</b><i> condition</i></dt> 
<dd>specify a condition for selecting the entries. The output will retain only the entries that satisfy this condition. If several such condition are given, then only the entries that satisfy all the conditions are selected. The syntax of conditions is described in the complete documentation, notice that it is better to escape shell expansions in that conditions, in other words, you should write conditions between quotes.</dd> 
<dt><b>-expand</b></dt> 
<dd>expand all abbreviations in the output file. Notice that there is no way to ask for expansion of cross-references, since the meaning of such an expansion is unclear: it's better to let bibtex (via bibtex2html) handle the cross-references himself, depending on the style considered.</dd> 
<dt><b>-s</b><i> field</i></dt> 
<dd>sorts the entries of the bibliography with respect to the given field, which may be $key or $type to refer to the key or to the entry type, as for filter conditions. This options may be used several times to specify a lexicographic order, such as by year, then by keys. When the field is <i>$date</i> then entries are sorted chronologically. <p>When sorting, the resulting bibliography will always contain the comments first, then the preambles, then the abbreviations, and finally the regular entries. Be warned that such a sort may put cross-references before entries that refer to them, so be cautious.</p> </dd> 
<dt><b>-r</b></dt> 
<dd>reverses the sort</dd> 
<dt><b>-q , --quiet</b></dt> 
<dd>be quiet.</dd> 
<dt><b>-w , --warn-error</b></dt> 
<dd>stop at the first warning.  </dd>
</dl> <h2>USAGE WITH BIBTEX2HTML</h2>
<p>Notice that the two output files are suitable for use with bibtex2html. A typical use would be</p>
<p> <br/> bib2bib -oc citefile -ob bibfile.bib -c condition file1.bib file2.bib ... <br/> bibtex2html -citefile citefile bibfile.bib</p>
<p>which will produce exactly the HTML file for the selected references. Notice finally that bibtex2html will expand the strings (by default, unless you specify the -noexpand option) but not the cross-references.</p>

 <h2>AUTHOR</h2>
<p>Bib2bib has been written by Jean-Christophe Filliâtre and Claude Marché. This manpage has been compiled by Ralf Treinen from the original bib2bib documentation.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bibtex2html/">bibtex2html</a></b>(1),<b><a href="/docs/linux/man/1-bibtex/">bibtex</a></b>(1),<b>hevea</b>(1) <br/> <i>http://www.lri.fr/~filliatr/bibtex2html/</i></p>
<p>For complete documentation, please check the bibtex2html manual. On a Debian system the manual can be found at <i>/usr/share/doc/bibtex2html</i> both in the formats postscript and HTML, or via the Debian help system.</p>
