---

title: "otangle(1)"
name: "otangle"
section: "1"
letter: "o"
url: "/docs/linux/man/1-otangle/"
description: "tangle, otangle – translate a literate programming WEB to Pascal"
---

<p>tangle, otangle – translate a literate programming WEB to Pascal</p> <h2>SYNOPSIS</h2>
<pre><code>tangle [options] webfile[.web]
    [{changefile[.ch]|-} [outfile[.p]]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tangle</b> program converts a WEB literate programming source document into a Pascal program. In addition to being processed with a Pascal compiler, nowadays, the Pascal output is often translated to C; this is how the TeX family of programs are compiled in TeX Live.</p>
<p>The WEB language allows you to prepare a single document containing all the information that is needed to produce both a compilable Pascal program and a well-formatted document describing the program in as much detail as the writer may desire. The user of WEB must be familiar with both TeX and Pascal. WEB also provides a relatively simple, although adequate, macro facility that permits a Pascal program to be written in small modules, written in an arbitrary order.</p>
<p>The command line should have one, two or three filenames on it. The first is taken as the WEB file; &quot;.web&quot; is added if there is no extension.</p>
<p>If a second filename is given, it is taken as a change file, and &quot;.ch&quot; is added if there is no extension. The change file overrides parts of the WEB file, as described in the WEB system documentation. If no second filename, there is no change file.</p>
<p>If a third filename is given, it is taken as the Pascal output file, and &quot;.p&quot; is added if there is no extension. To specify an output file with no change, you can use &quot;-&quot; for the second argument, meaning an empty change file (not stdin). If no third filename is given, the name of the Pascal file is formed by adding &quot;.p&quot; to the root of the WEB file name.</p>
<p>The output file is packed into lines of 72 characters or less, with the only concession to readability being the termination of lines at semicolons when this can be done conveniently.</p>
<p>If the WEB program uses the built-in string handling feature (double-quoted strings), a second output file is a string pool file, whose name is always formed by adding &quot;.pool&quot; to the root of the Pascal file name.</p>
<p>The <b>otangle</b> variant supports a larger character range. It was written for the Omega project, the first TeX supporting Unicode, now provided as the <b><a href="/docs/linux/man/1-aleph/">aleph</a></b>(1) descendant program.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<p>Some of these options may render the output unsuitable for processing by a Pascal compiler.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>--length</b><i> number</i></dt> 
<dd>Compare only the first <i>number</i> characters of identifiers when checking for collisions. The default is 32; the original <b>tangle</b> used 7.</dd> 
<dt><b>--loose</b></dt> 
<dd>When checking for collisions between identifiers, honor the settings of the <b>--lowercase</b>, <b>--mixedcase</b>, <b>--uppercase</b>, and <b>--underline</b> options. This is the default.</dd> 
<dt><b>--lowercase</b></dt> 
<dd>Convert all identifiers to lowercase.</dd> 
<dt><b>--mixedcase</b></dt> 
<dd>Retain the case of identifiers. This is the default.</dd> 
<dt><b>--strict</b></dt> 
<dd>When checking for collisions between identifiers, strip underlines and convert all identifiers to uppercase first.</dd> 
<dt><b>--underline</b></dt> 
<dd>Retain underlines (also known as underscores) in identifiers.</dd> 
<dt><b>--uppercase</b></dt> 
<dd>Convert all identifiers to uppercase. This is the behaviour of the original <b>tangle</b>.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl>
<p><b>otangle</b> supports only the <b>--help</b> and <b>--version</b> options,</p> <h2>ENVIRONMENT</h2>
<p>The programs look for the input files using the environment variable WEBINPUTS. If it is not set, it uses the system default. See the Kpathsea manual at https://tug.org/kpathsea for the details of the searching.</p> <h2>SEE ALSO</h2>
<p>Donald E. Knuth, <i>The WEB System of Structured Documentation</i>. <br/> https://mirrors.ctan.org/info/knuth-pdf/web/webman.pdf</p>
<p>Donald E. Knuth, <i>Literate</i>Programming, CSLI Lecture Notes, no. 27. <br/> https://www-cs-faculty.stanford.edu/~knuth/lp.html</p>
<p>Donald E. Knuth, <i>TeX: The Program</i> (Volume B of <i>Computers &amp; Typesetting</i>). <br/> Donald E. Knuth, <i>Metafont: The Program</i> (Volume D of <i>Computers &amp; Typesetting</i>). <br/> These latter two are by far the largest extant examples of WEB programs.</p>
<p>Literate programming topic on CTAN: https://ctan.org/topic/litprog <br/> Package page on CTAN: https://ctan.org/pkg/tangle <br/> Section in the Web2c manual: https://tug.org/texinfohtml/web2c.html#tangle-invocation <br/> Typeset source code for all the original Stanford WEB programs: https://ctan.org/pkg/knuth-pdf</p> <h2>AUTHORS</h2>
<p>WEB was designed by Donald E. Knuth, based on an earlier system called DOC (implemented by Ignacio Zabala), inspired by considerable earlier work, notably Pierre-Arnoul de Marneffe's concept of ``holon programming'' (https://github.com/holon-scribe/holon-programming).</p>
<p>The updates for Omega were written by John Plaice and Yannis Haralambous.</p>
<p>The <b>tangle</b> and <b>weave</b> programs are themselves written in WEB. The system was originally ported to Unix at Stanford by Howard Trickey, and at Cornell by Pavel Curtis.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
