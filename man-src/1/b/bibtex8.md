---

title: "bibtex8(1)"
name: "bibtex8"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bibtex8/"
description: "bibtex8 – 8-bit Big BibTeX"
---

<p>bibtex8 – 8-bit Big BibTeX</p> <h2>SYNOPSIS</h2>
<pre><code>bibtex8 [options] aux-file</code></pre><h2>DESCRIPTION</h2>
<p><b>BibTeX8</b> is an 8-bit implementation of BibTeX written in C. It has been enhanced by adding the following features:</p>
<p>- &quot;big&quot; (32-bit) and customisable capacity</p>
<p>- flexible support for non-English languages using 8-bit character sets</p>
<p><b>BibTeX8</b> accepts 8-bit characters in its input files, and writes 8-bit characters to its output files. The character set is defined by an external configuration file --- the Codepage and Sort order (&quot;CS&quot;) file. By default, it reads a specific CS file &quot;88591lat.csf&quot;, which defines ISO 8859-1 character set and its alphabetical sorting order including accented characters.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b> <b>--help</b></dt> 
<dd>display some brief help text.</dd> 
<dt><b>-7</b> <b>--traditional</b></dt> 
<dd>operate in the original 7-bit mode, no CS file used. Only 7-bit ASCII characters are supported, and they are sorted by ASCII code value.</dd> 
<dt><b>-8</b> <b>--8bit</b></dt> 
<dd>force 8-bit mode, no CS file used. All 8-bit characters (code &gt; 127) are treated as letters, and they are sorted by their code value.</dd> 
<dt><b>-c</b> <b>--csfile</b> FILE</dt> 
<dd>read FILE as the BibTeX character set and sort definition file. Note that options <b>-7</b>, <b>-8</b> and <b>-c</b> are exclusive.</dd> 
<dt><b>-d</b> <b>--debug</b> TYPE</dt> 
<dd>report debugging information. TYPE is one or more of all, csf, io, mem, misc, search.</dd> 
<dt><b>-s</b> <b>--statistics</b></dt> 
<dd>report internal statistics.</dd> 
<dt><b>-t</b> <b>--trace</b></dt> 
<dd>report execution tracing.</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>report BibTeX version.</dd> 
<dt><b>-B</b> <b>--big</b></dt> 
<dd>set large BibTeX capacity.</dd> 
<dt><b>-H</b> <b>--huge</b></dt> 
<dd>set huge BibTeX capacity.</dd> 
<dt><b>-W</b> <b>--wolfgang</b></dt> 
<dd>set really huge BibTeX capacity for Wolfgang.</dd> 
<dt><b>-M</b> <b>--min_crossrefs</b> ##</dt> 
<dd>set min_crossrefs to ##.</dd> 
<dt><b>--mcites</b> ##</dt> 
<dd>allow ## \cites in the .aux files (deprecated).</dd> 
<dt><b>--mentints</b> ##</dt> 
<dd>allow ## integer entries in the .bib databases (deprecated).</dd> 
<dt><b>--mentstrs</b> ##</dt> 
<dd>allow ## string entries in the .bib databases (deprecated).</dd> 
<dt><b>--mfields</b> ##</dt> 
<dd>allow ## fields in the .bib databases (deprecated).</dd> 
<dt><b>--mpool</b> ##</dt> 
<dd>set the string pool to ## bytes (deprecated).</dd> 
<dt><b>--mstrings</b> ##</dt> 
<dd>allow ## unique strings.</dd> 
<dt><b>--mwizfuns</b> ##</dt> 
<dd>allow ## wizard functions (deprecated).  </dd>
</dl> <h2>8BIT LATIN LETTERS SUPPORT</h2>
<p><b>BibTeX8</b> supports extended features to handle 8bit latin letters. Several built-in functions in bibliography styles are enhanced as follows.</p>
<dl> 
<dt><b>&amp;</b></dt> 
<dd>Pops the top two (integer) literals and pushes their bitwise AND.</dd> 
<dt><b>|</b></dt> 
<dd>Pops the top two (integer) literals and pushes their bitwise OR.</dd> 
<dt><b>chr.to.int$</b>, <b>int.to.chr$</b></dt> 
<dd>The function is the same as original BibTeX but 8bit characters are accepted.</dd> 
<dt><b>width$</b></dt> 
<dd>The function is the same as original BibTeX but letters of Latin-1 are supported.</dd>
</dl> <h2>SEE ALSO</h2>
<p>More detailed description of <b>BibTeX8</b> is available at $TEXMFDIST/doc/bibtex8/00readme.txt. The syntax of Codepage and Sort order (CS) File can be found at $TEXMFDIST/doc/bibtex8/csfile.txt.</p> <h2>AUTHORS</h2>
<p><b>BibTeX8</b> was written by Niel Kempson and Alejandro Aguilar-Sierra. It is currently maintained as part of TeX Live.</p>
<p>This manpage was written for TeX Live, based on the work by Norbert Preining for Debian GNU/Linux.</p>
