---
title: "latexmlmath(1)"
name: "latexmlmath"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latexmlmath/"
description: "\"latexmlmath\" – transforms a TeX/LaTeX math expression into various formats."
---

<p>&quot;latexmlmath&quot; – transforms a TeX/LaTeX math expression into various formats.</p> <h2>SYNOPSIS</h2>
<p>latexmlmath [options] texmath</p><pre><code> Options:
 --mathimage=file           converts to image in file
 --mathsvg=file             converts to svg image in file
 --magnification=mag        specifies magnification factor
 --presentationmathml=file  converts to Presentation MathML
 --pmml=file                alias for --presentationmathml
 --linelength=n             do linewrapping of pMML
 --contentmathml=file       convert to Content MathML
 --cmml=file                alias for --contentmathml
 --openmath=file            convert to OpenMath
 --om=file                  alias for --openmath
 --unicodemath=file         convert to UnicodeMath
 --XMath=file               output LaTeXML's internal format
 --noparse                  disables parsing of math
                            (not useful for cMML or openmath)
 --preload=file             loads a style file.
 --includestyles            allows processing raw *.sty files
                            (normally it avoids this)
 --path=dir                 adds a search path for style files.
 --quiet                    reduces verbosity (can repeat)
 --verbose                  increases verbosity (can repeat)
 --strict                   be more strict about errors.
 --documentid=id            assign an id to the document root.
 --debug=package            enables debugging output for the
                            named package
 --inputencoding=enc specify the input encoding.
 --VERSION                  show version number and exit.
 --help                     shows this help message.
 --                         ends options</code></pre><p>If texmath is '-', "latexmlmath" reads the TeX from standard input. If any of the output files are '-', the result is printed on standard output.</p><h3>Input notes</h3><p>Note that, unless you are reading texmath from standard input, the texmath string will be processed by whatever shell you are using before "latexmlmath" even sees it. This means that many so-called meta characters, such as backslash and star, may confuse the shell or be changed. Consequently, you will need to quote and/or slashify the input appropriately. Most particularly, "\" will need to be doubled to "\\" for "latexmlmath" to see it as a control sequence.</p><p>Using "--" to explicitly end the option list is useful for cases when the math starts with a minus (and would otherwise be interpreted as an option, probably an unrecognized one). Alternatively, wrapping the texmath with {} will hide the minus.</p><p>Simple examples:</p><pre><code>  latexmlmath \\frac{-b\\pm\\sqrt{b^2-4ac}}{2a}
  echo "\\sqrt{b^2-4ac}" | latexmlmath --pmml=quad.mml -</code></pre><h2>OPTIONS AND ARGUMENTS</h2> <h3>Conversion Options</h3>
<p>These options specify what formats the math should be converted to. In each case, the destination file is given. Except for mathimage, the file can be given as '-', in which case the result is printed to standard output.</p>
<p>If no conversion option is specified, the default is to output presentation MathML to standard output.</p>
<dl> 
<dt>&quot;--mathimage&quot;=<i>file</i></dt> 
<dd>Requests conversion to png images.</dd> 
<dt>&quot;--mathsvg&quot;=<i>file</i></dt> 
<dd>Requests conversion to svg images.</dd> 
<dt>&quot;--magnification=&quot;<i>factor</i></dt> 
<dd>Specifies the magnification used for math image. Default is 1.75.</dd> 
<dt>&quot;--presentationmathml&quot;=<i>file</i></dt> 
<dd>Requests conversion to Presentation MathML.</dd> 
<dt>&quot;--linelength&quot;<i>=number</i></dt> 
<dd>(Experimental) Line-breaks the generated Presentation MathML so that it is no longer than <i>number</i> `characters'.</dd> 
<dt>&quot;--plane1&quot;</dt> 
<dd>Converts the content of Presentation MathML token elements to the appropriate Unicode Plane-1 codepoints according to the selected font, when applicable.</dd> 
<dt>&quot;--hackplane1&quot;</dt> 
<dd>Converts the content of Presentation MathML token elements to the appropriate Unicode Plane-1 codepoints according to the selected font, but only for the mathvariants double-struck, fraktur and script. This gives support for current (as of August 2009) versions of Firefox and MathPlayer, provided a sufficient set of fonts is available (eg. STIX).</dd> 
<dt>&quot;--contentmathml&quot;=<i>file</i></dt> 
<dd>Requests conversion to Content MathML. <b>Note</b> that this conversion is only partially implemented.</dd> 
<dt>&quot;--openmath&quot;=<i>file</i></dt> 
<dd>Requests conversion to OpenMath. <b>Note</b> that this conversion is only partially implemented.</dd> 
<dt>&quot;--unicodemath&quot;=<i>file</i></dt> 
<dd>Requests conversion to UnicodeMath (an unstructured Unicode string).</dd> 
<dt>&quot;--XMath&quot;=<i>file</i></dt> 
<dd>Requests conversion to LaTeXML's internal format.</dd>
</dl> <h2>Other Options</h2>
<dl> 
<dt>&quot;--preload&quot;=<i>module</i></dt> 
<dd>Requests the loading of an optional module or package. This may be useful if the TeX code does not specifically require the module (eg. through input or usepackage). For example, use &quot;--preload=LaTeX.pool&quot; to force LaTeX mode.</dd> 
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
<dt>&quot;--inputencoding=&quot;<i>encoding</i></dt> 
<dd>Specify the input encoding, eg. &quot;--inputencoding=iso-8859-1&quot;. The encoding must be one known to Perl's Encode package. Note that this only enables the translation of the input bytes to UTF-8 used internally by LaTeXML, but does not affect catcodes. It is usually better to use LaTeX's inputenc package. Note that this does not affect the output encoding, which is always UTF-8.</dd> 
<dt>&quot;--VERSION&quot;</dt> 
<dd>Shows the version number of the LaTeXML package..</dd> 
<dt>&quot;--debug&quot;=<i>package</i></dt> 
<dd>Enables debugging output for the named package. The package is given without the leading LaTeXML::.</dd> 
<dt>&quot;--help&quot;</dt> 
<dd>Shows this help message.</dd>
</dl> <h2>BUGS</h2>
<p>This program runs much slower than would seem justified. This is a result of the relatively slow initialization including loading TeX and LaTeX macros and the schema. Normally, this cost would be ammortized over large documents, whereas, in this case, we're processing a single math expression.</p> <h2>SEE ALSO</h2>
<p>latexml, latexmlpost, LaTeXML</p>
