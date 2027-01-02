---
title: "c2bimport(1)"
name: "c2bimport"
section: "1"
letter: "c"
url: "/docs/linux/man/1-c2bimport/"
description: "cb2bib – software to extract bibliographic references from various sources"
---

<p>cb2bib – software to extract bibliographic references from various sources</p>
 <h2>SYNOPSIS</h2>
<p>cb2bib</p><p>cb2bib [--conf [filename.conf]] [action] [filename1 [filename2 ... ]]</p><p>c2bimport &lt;imported reference file&gt;</p><p>c2bciter [space-separated list of BibTeX files or directories]</p><h2>DESCRIPTION</h2>
<p><b>cb2bib</b> is a software to extract bibliographic references from unformatted and non standard sources, like, for example 1) email alerts; 2) journal Web pages; 3) PDF files.</p>
<p>Captured references are provided to the user for inspection in a graphical form. Once validated, the references are transformed into BibTeX records which might be appended to a user-defined BibTeX bib file.</p>
<p>The software allows one to peruse a BibTeX file and to send to the clipboard a citation of all the records currently selected. A pipe is also setup with the LyX LaTeX editor.</p>
<p>When invoked with the <b>-h</b> | <b>--help</b> option, <b>cb2bib</b> lists all the options that are available on the command line.</p>
 <h2>VARIANTS</h2>
<p><b>cb2bib<b> is the main program.</b></b></p>
<p><b>c2bimport<b> is equivalent to using </b><b>cb2bib --import</b> (this</b> variant takes only <b>one</b> file name as parameter).</p>
<p><b>c2bciter<b> is equivalent to using </b><b>cb2bib --citer</b>.</b></p>

 <h2>OPTION</h2>
<dl> 
<dt><b>--conf [filename.conf]<b>	Use configuration file</b></b></dt> 

</dl> <h2>ACTIONS</h2>
<dl> 
<dt><b>--configure [filename.conf]<b>					Edit configuration</b></b></dt> 

</dl>
<p><b>--bibedit [filename1.bib [filename2.bib ... ]]<b>	Edit/browse BibTeX files</b></b></p>
<p><b>--citer [filename1.bib [filename2.bib ... ]]<b>		Start cb2Bib citer</b></b></p>
<p><b>--import &lt;tmp_reference_filename&gt;<b>				Imports reference, usually from ad hoc websites</b></b></p>
<p><b>--doc2bib fn1.doc [fn2.doc ... ] reference.bib<b>	Extract reference from document file</b></b></p>
<p><b>--txt2bib fn1.txt [fn2.txt ... ] reference.bib<b>	Extract reference from text file</b></b></p>
<p><b>--html-annote filename.tex<b>					Convert annote file to HTML</b></b></p>
<p><b>--view-annote filename.tex<b>					Convert and visualize annote file</b></b></p>
<p><b>--view-annote filename.tex.html<b>				Visualize annote file</b></b></p>

 <h2>KEY SHORTCUTS</h2>
<p><b>Key:</b> Description</p>
<p><b>Alt A:</b> Open cb2Bib Annote</p>
<p><b>Alt B:</b> Edit Bookmarks</p>
<p><b>Alt C:</b> Preparses cb2Bib's clipboard</p>
<p><b>Alt D:</b> Deletes temporary BibTeX output file</p>
<p><b>Alt E:</b> Edit Regular Expressions</p>
<p><b>Alt F:</b> Select File source filename</p>
<p><b>Alt I:</b> Insert Regular Expression</p>
<p><b>Alt J:</b> Edit Journal Abbreviations</p>
<p><b>Alt O:</b> Open File Document</p>
<p><b>Alt P:</b> Postprocess BibTeX</p>
<p><b>Alt R:</b> Restarts automatic recognition</p>
<p><b>Esc:</b> Quits cb2Bib popup menu</p>
<p><b>Right:</b> Click Editor popup menu</p>
 <h2>EXAMPLES</h2>
<p>cb2bib Starts cb2Bib extraction program</p>
<p>cb2bib --import tmp_reference_filename Imports a reference from a file</p>
<p>cb2bib --bibedit filename.bib Edits BibTeX filename.bib</p>
<p>cb2bib --conf Starts cb2Bib in USB mode</p>
<p>cb2bib --doc2bib *.pdf references.bib Extracts references from PDF title pages</p> <h2>NOTES</h2>
<p>The file cb2bib.conf must be readable and writable. If it does not exist, the cb2Bib will create one based on predefined defaults.</p>
<p>Use switch --conf to particularize specific settings for specific actions.</p>
<p>If starting the cb2Bib from a removable media use the command 'cb2bib --conf' without configuration filename. Settings will be read from and written to /cb2bib/full/path/cb2bib.conf, being therefore independent of the mounting address that the host computer will provide.</p>
<p>To import references from a browser select when asked c2bimport, which expands to 'cb2bib --import %f'. The browser will provide the temporary reference filename. The temporary file is deleted once imported.</p>
<p>A number of factors influence the reliability of automatic extractions. Consider writing customized regular expressions and network queries, and use metadata when available.</p>
<dl> 
<dt><b>Important</b></dt> 

</dl>
<p>The commands --doc2bib and --txt2bib do not append the references to the references.bib. They create a new file, or silently overwrites it if already exists.</p>
<p>The website http://www.molspaces.com/d_cb2bib-overview.php has detailed instructions corresponding to different use cases.</p>

 <h2>BIBLIOGRAPHICAL REFERENCES TO BE CITED</h2>
<p>P. Constans (2009) &quot;A simple extraction procedure for bibliographical author field&quot;, arXiv:0902.0755.</p>
<p>P. Constans (2007) &quot;Approximate textual retrieval&quot;, arXiv:0705.0751.</p>
 <h2>SEE ALSO</h2>
<p><b>bib2pdf</b>(1), <b>med2bib</b>(1), <b>isi2bib</b>(1), <b>ris2bib</b>(1)</p>
 <h2>AUTHORS</h2>
<p><b>Pere Constans</b> &lt;constans@molspaces.com&gt;</p>

<dl> 
 
<dd>Program author.</dd>
</dl>
<p><b>Filippo Rusconi</b> &lt;lopippo@debian.org&gt;</p>

<dl> 
 
<dd>Man-page author for the Debian distribution.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2008 Pere Constans <br/> Copyright © 2009,2017 Filippo Rusconi</p>
<p>This manual page was written for the Debian system by Filippo Rusconi &lt;lopippo@debian.org&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3, published by the Free Software Foundation.</p>
<p> <br/> On a Debian system the complete text of the GNU General Public License version 3 can be found in the file `<i>/usr/share/common-licenses/GPL-3</i>'.</p>
