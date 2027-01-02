---
title: "latexml(1)"
name: "latexml"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latexml/"
description: "\"latexml\" – transforms a TeX/LaTeX file into XML."
---

<p>&quot;latexml&quot; – transforms a TeX/LaTeX file into XML.</p> <h2>SYNOPSIS</h2>
<p>latexml [options] texfile</p><pre><code> Options:
 --destination=file sets destination file (default stdout).
 --output=file      [obsolete synonym for --destination]
 --preload=module   requests loading of an optional module;
                    can be repeated
 --preamble=file    sets a preamble file which will
                    effectively be prepended to the main file.
 --postamble=file   sets a postamble file which will
                    effectively be appended to the main file.
 --includestyles    allows latexml to load raw *.sty file;
                    by default it avoids this.
 --path=dir         adds to the paths searched for files,
                    modules, etc;
 --log=file         specifies log file (default is file named after job name)
 --documentid=id    assign an id to the document root.
 --quiet            suppress messages (can repeat)
 --verbose          more informative output (can repeat)
 --strict           makes latexml less forgiving of errors
 --bibtex           processes as a BibTeX bibliography.
 --xml              requests xml output (default).
 --tex              requests TeX output after expansion.
 --box              requests box output after expansion
                    and digestion.
 --noparse          suppresses parsing math
 --nocomments       omit comments from the output
 --inputencoding=enc specify the input encoding.
 --VERSION          show version number.
 --debug=package    enables debugging output for the named
                    package
 --help             shows this help message.</code></pre><p>If texfile is '-', latexml reads the TeX source from standard input. If texfile has an explicit extension of ".bib", it is processed as a BibTeX bibliography.</p><h2>OPTIONS AND ARGUMENTS</h2>
<dl> 
<dt>&quot;--destination&quot;=<i>file</i></dt> 
<dd>Specifies the destination file; by default the XML is written to stdout.</dd> 
<dt>&quot;--preload&quot;=<i>module</i></dt> 
<dd>Requests the loading of an optional module or package. This may be useful if the TeX code does not specifically require the module (eg. through input or usepackage). For example, use &quot;--preload=LaTeX.pool&quot; to force LaTeX mode.</dd> 
<dt>&quot;--preamble&quot;=<i>file</i>, &quot;--postamble&quot;=<i>file</i></dt> 
<dd>Specifies a file whose contents will effectively be prepended or appended to the main document file's content. This can be useful when processing TeX fragments, in which case the preamble would contain documentclass and begindocument control sequences. This option is not used when processing BibTeX files.</dd> 
<dt>&quot;--includestyles&quot;</dt> 
<dd>This optional allows processing of style files (files with extensions &quot;sty&quot;, &quot;cls&quot;, &quot;clo&quot;, &quot;cnf&quot;). By default, these files are ignored unless a latexml implementation of them is found (with an extension of &quot;ltxml&quot;). <p>These style files generally fall into two classes: Those that merely affect document style are ignorable in the XML. Others define new markup and document structure, often using deeper LaTeX macros to achieve their ends. Although the omission will lead to other errors (missing macro definitions), it is unlikely that processing the TeX code in the style file will lead to a correct document.</p> </dd> 
<dt>&quot;--path&quot;=<i>dir</i></dt> 
<dd>Add <i>dir</i> to the search paths used when searching for files, modules, style files, etc; somewhat like TEXINPUTS. This option can be repeated.</dd> 
<dt>&quot;--documentid&quot;=<i>id</i></dt> 
<dd>Assigns an ID to the root element of the XML document. This ID is generally inherited as the prefix of ID's on all other elements within the document. This is useful when constructing a site of multiple documents so that all nodes have unique IDs.</dd> 
<dt>&quot;--quiet&quot;</dt> 
<dd>Reduces the verbosity of output during processing, used twice is pretty silent.</dd> 
<dt>&quot;--verbose&quot;</dt> 
<dd>Increases the verbosity of output during processing, used twice is pretty chatty. Can be useful for getting more details when errors occur.</dd> 
<dt>&quot;--strict&quot;</dt> 
<dd>Specifies a strict processing mode. By default, undefined control sequences and invalid document constructs (that violate the DTD) give warning messages, but attempt to continue processing. Using --strict makes them generate fatal errors.</dd> 
<dt>&quot;--bibtex&quot;</dt> 
<dd>Forces latexml to treat the file as a BibTeX bibliography. Note that the timing is slightly different than the usual case with BibTeX and LaTeX. In the latter case, BibTeX simply selects and formats a subset of the bibliographic entries; the actual TeX expansion is carried out when the result is included in a LaTeX document. In contrast, latexml processes and expands the entire bibliography; the selection of entries is done during postprocessing. This also means that any packages that define macros used in the bibliography must be specified using the &quot;--preload&quot; option.</dd> 
<dt>&quot;--xml&quot;</dt> 
<dd>Requests XML output; this is the default.</dd> 
<dt>&quot;--tex&quot;</dt> 
<dd>Requests TeX output for debugging purposes; processing is only carried out through expansion and digestion. This may not be quite valid TeX, since Unicode may be introduced.</dd> 
<dt>&quot;--box&quot;</dt> 
<dd>Requests Box output for debugging purposes; processing is carried out through expansion and digestions, and the result is printed.</dd> 
<dt>&quot;--nocomments&quot;</dt> 
<dd>Normally latexml preserves comments from the source file, and adds a comment every 25 lines as an aid in tracking the source. The option --nocomments discards such comments.</dd> 
<dt>&quot;--inputencoding=&quot;<i>encoding</i></dt> 
<dd>Specify the input encoding, eg. &quot;--inputencoding=iso-8859-1&quot;. The encoding must be one known to Perl's Encode package. Note that this only enables the translation of the input bytes to UTF-8 used internally by LaTeXML, but does not affect catcodes. It is usually better to use LaTeX's inputenc package. Note that this does not affect the output encoding, which is always UTF-8.</dd> 
<dt>&quot;--VERSION&quot;</dt> 
<dd>Shows the version number of the LaTeXML package..</dd> 
<dt>&quot;--debug&quot;=<i>package</i></dt> 
<dd>Enables debugging output for the named package. The package is given without the leading LaTeXML::.</dd> 
<dt>&quot;--help&quot;</dt> 
<dd>Shows this help message.</dd>
</dl> <h2>SEE ALSO</h2>
<p>latexmlpost, latexmlmath, LaTeXML</p>
