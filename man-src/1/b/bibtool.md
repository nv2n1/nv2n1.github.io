---

title: "bibtool(1)"
name: "bibtool"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bibtool/"
description: "BibTool – BibTeX file manipulation tool"
---

<p>BibTool – BibTeX file manipulation tool</p> <h2>SYNOPSIS</h2>
<pre><code>bibtool [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>This manual is not meant to be exhaustive. The complete documentation for <b>BibTool</b> can be found in the <i>BibTool Manual</i>. BibTeX provides an easy to use means to integrate citations and bibliographies into LaTeX documents. But the user is left alone with the management of the BibTeX files. <b>BibTool</b> is intended to fill this gap. <b>BibTool</b> allows the manipulation of BibTeX files which goes beyond the possibilities - and intentions - of BibTeX.</p>
<p><b>BibTool</b> manipulates BibTeX database files through the command line front-end <b>bibtool</b> which accepts numerous options. Modifications are performed through resource instructions that allow the modification of the various internal parameters determining the behavior of <b>BibTool</b>; resource instructions can be grouped in resource files. The original <b>BibTool</b> distribution contains a sufficient set of resource file samples to perform basic, relevant manipulations.</p> <h2>OPTIONS</h2>
<p><b>bibtool</b> accepts the following options.</p> <h3>Resource files</h3>
<dl> 
<dt><b>-R</b></dt> 
<dd>Immediately evaluate the instructions from the default resource file.</dd> 
<dt><b><b>-r </b></b><i><b>rsc_file</b></i></dt> 
<dd>Immediately evaluate the instructions from the resource file <i>rsc_file</i>.</dd> 
<dt><b><b>-- </b></b><i><b>rsc_cmd</b></i></dt> 
<dd>Evaluate the resource instruction <i>rsc_cmd</i>.</dd>
</dl> <h3>Input file</h3>
<dl> 
<dt><b><b>-i </b></b><i><b>bib_file</b></i></dt> 
<dd>Add the BibTeX database file <i>bib_file</i> to the list of input files. If <b>-i</b> omitted the file name may not start with a -. If absent stdin is taken to read from. Input files should follow the <b><a href="/docs/linux/man/1-bibtex/">bibtex</a></b>(1) conventions.</dd>
</dl> <h3>Output file</h3>
<dl> 
<dt><b><b>-o </b></b><i><b>output_file</b></i></dt> 
<dd>Direct output to the file <i>output_file</i>. If absent the output is directed to stdout.</dd>
</dl> <h3>Status reporting</h3>
<dl> 
<dt><b>-q</b></dt> 
<dd>Suppress warnings. Errors can not be suppressed.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable informative messages on the activities of BibTool.</dd>
</dl> <h3>Sorting</h3>
<dl> 
<dt><b>-s</b></dt> 
<dd>Enable sorting of entries.</dd> 
<dt><b>-S</b></dt> 
<dd>Enable sorting of entries in reverse order.</dd> 
<dt><b><b>-A </b></b><i><b>type</b></i></dt> 
<dd>Determine key disambuguation; <i>type</i> in 0, a, A.</dd>
</dl> <h3>Selecting items</h3>
<dl> 
<dt><b><b>-x </b></b><i><b>aux_file</b></i></dt> 
<dd>Extract the entries from the auxiliary (<i>.aux</i>) LaTeX <i>aux_file</i> file.</dd> 
<dt><b><b>-X </b></b><i><b>regex</b></i></dt> 
<dd>Select certain entries according to the regular expression <i>regex</i>.</dd> 
<dt><b>-c</b></dt> 
<dd>Turn on the additional selection of crossreferenced entries.</dd>
</dl> <h3>Key generation</h3>
<dl> 
<dt><b><b>-f </b></b><i><b>key_format</b></i></dt> 
<dd>Set the specification for key generation to <i>key_format</i>.</dd> 
<dt><b>-F</b></dt> 
<dd>Turn on key generation.</dd> 
<dt><b>-k</b></dt> 
<dd>Generate short format keys.</dd> 
<dt><b>-K</b></dt> 
<dd>Generate long format keys.</dd>
</dl> <h3>Semantic checks</h3>
<dl> 
<dt><b>-d</b></dt> 
<dd>Find and mark (or delete) entries with identical sort keys.</dd>
</dl> <h3>Strings/Macros</h3>
<dl> 
<dt><b><b>-m </b></b><i><b>mac_file</b></i></dt> 
<dd>Write the macro definitions to the file <i>mac_file</i> (- is stdout).</dd> 
<dt><b><b>-M </b></b><i><b>mac_file</b></i></dt> 
<dd>Write the used macro definitions to the file <i>mac_file</i> (- is stdout).</dd>
</dl> <h3>Getting help</h3>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print short help and exit.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version and exit.</dd>
</dl> <h3>Statistics</h3>
<dl> 
<dt><b>-#</b></dt> 
<dd>Print statistics about all known entry types (long).</dd> 
<dt><b>-@</b></dt> 
<dd>Print statistics about the used entry types only (short).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>BIBINPUTS</b></dt> 
<dd>Search path for BibTeX database (<i>.bib</i>) files.</dd> 
<dt><b>BIBTOOL</b></dt> 
<dd>Search path for BibTool resource (<i>.rsc</i>) files.</dd> 
<dt><b>BIBTOOLRSC</b></dt> 
<dd>List of resource file names separated by colon.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>./.bibtoolrsc</i></dt> 
<dd>The default current directory BibTool resource file.</dd> 
<dt><i>~/.bibtoolrsc</i></dt> 
<dd>The default individual BibTool resource file.</dd> 
<dt><i>/usr/share/bibtool/*.rsc</i></dt> 
<dd>The BibTool resource files included in the original distribution.</dd> 
<dt><i>/usr/share/doc/bibtool/bibtool.pdf</i></dt> 
<dd>The <i>BibTool Manual</i>.</dd> 
<dt><i>/usr/share/doc/bibtool/ref_card.pdf</i></dt> 
<dd>The <i>BibTool Quick Reference Card</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bibtex/">bibtex</a></b>(1), <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) <br/> The <i>BibTool Manual</i>.</p> <h2>BUGS</h2>
<p>Some arrays are allocated statically which may result in an overflow. <br/> Most memory is allocated but not returned to the OS: A garbage collection algorithm might be integrated in a future release. <br/> This man page is updated only occasionally, so it is very likely out of date. For complete, current documentation, refer to the <i>BibTool Manual</i> which is distributed as LaTeX source file (<b>bibtool.tex</b>) in the original <b>BibTool</b> source distribution.</p> <h2>AUTHOR</h2>
<p>BibTool is designed and maintained by Gerd Neugebauer.</p>
