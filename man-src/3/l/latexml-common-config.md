---
title: "LaTeXML::Common::Config(3)"
name: "latexml-common-config"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-common-config/"
description: "\"LaTeXML::Common::Config\" – Configuration logic for LaTeXML"
---

<p>&quot;LaTeXML::Common::Config&quot; – Configuration logic for LaTeXML</p> <h2>SYNPOSIS</h2>
<pre>    use LaTeXML::Common::Config;
    my $config = LaTeXML::Common::Config-&gt;new(
              profile=&gt;'name',
              timeout=&gt;60,
              ... );
    $config-&gt;read(\@ARGV);
    $config-&gt;check;
    my $value = $config-&gt;get($name);
    $config-&gt;set($name,$value);
    $config-&gt;delete($name);
    my $bool = $config-&gt;exists($name);
    my @keys = $config-&gt;keys;
    my $options_hashref = $config-&gt;options;
    my $config_clone = $config-&gt;clone;
</pre> <h2>DESCRIPTION</h2>
<p>Configuration management class for LaTeXML options. <br/> * Responsible for defining the options interface <br/> and parsing the usual Perl command-line options syntax <br/> * Provides the intuitive getters, setters, as well as <br/> hash methods for manipulating the option values. <br/> * Also supports cloning into new configuration objects.</p> <h3>METHODS</h3>
<dl> 
<dt>&quot;my $config = LaTeXML::Common::Config-&gt;new(%options);&quot;</dt> 
<dd>Creates a new configuration object. Note that you should try <br/> not to provide your own %options hash but rather create an empty <br/> configuration and use $config-&gt;read to read in the options.</dd> 
<dt>&quot;$config-&gt;read(\@ARGV);&quot;</dt> 
<dd>This is the main method for parsing in LaTeXML options. <br/> The input array should either be @ARGV, e.g. when the <br/> options were provided from the command line using the <br/> classic Getopt::Long syntax, <br/> or any other array reference that conforms to that setup.</dd> 
<dt>&quot;$config-&gt;check;&quot;</dt> 
<dd>Ensures that the configuration obeys the given profile and <br/> performs a set of assignments of meaningful defaults <br/> (when needed) and normalizations (for relative paths, etc).</dd> 
<dt>&quot;my $value = $config-&gt;get($name);&quot;</dt> 
<dd>Classic getter for the $value of an option $name.</dd> 
<dt>&quot;$config-&gt;set($name,$value);&quot;</dt> 
<dd>Classic setter for the $value of an option $name.</dd> 
<dt>&quot;$config-&gt;delete($name);&quot;</dt> 
<dd>Deletes option $name from the configuration.</dd> 
<dt>&quot;my $bool = $config-&gt;exists($name);&quot;</dt> 
<dd>Checks whether the key $name exists in the options hash of the configuration. <br/> Similarly to Perl's &quot;exist&quot; for hashes, it returns true even when <br/> the option's value is undefined.</dd> 
<dt>&quot;my @keys = $config-&gt;keys;&quot;</dt> 
<dd>Similar to &quot;keys %hash&quot; in Perl. Returns an array of all option names.</dd> 
<dt>&quot;my $options_hashref = $config-&gt;options;&quot;</dt> 
<dd>Returns the actual hash reference that holds all options within the configuration object.</dd> 
<dt>&quot;my $config_clone = $config-&gt;clone;&quot;</dt> 
<dd>Clones $config into a new LaTeXML::Common::Config object, $config_clone.</dd>
</dl> <h2>OPTION SYNOPSIS</h2>
<p>latexmlc [options]</p>

<pre> Options:
 --VERSION               show version number.
 --help                  shows this help message.
 --destination=file      specifies destination file.
 --output=file           [obsolete synonym for --destination]
 --preload=module        requests loading of an optional module;
                         can be repeated
 --preamble=file         loads a tex file containing document
                         frontmatter. MUST include \begin{document}
                         or equivalent
 --postamble=file        loads a tex file containing document
                         backmatter. MUST include \end{document}
                         or equivalent
 --includestyles         allows latexml to load raw *.sty file;
                         by default it avoids this.
 --base=dir              sets the current working directory
 --path=dir              adds dir to the paths searched for files,
                         modules, etc;
 --log=file              specifies log file (default: STDERR)
 --autoflush=count       Automatically restart the daemon after
                         &quot;count&quot; inputs. Good practice for vast
                         batch jobs. (default: 100)
 --timeout=secs          Timecap for conversions (default 600)
 --expire=secs           Timecap for server inactivity (default 600)
 --address=URL           Specify server address (default: localhost)
 --port=number           Specify server port (default: 3354)
 --documentid=id         assign an id to the document root.
 --quiet                 suppress messages (can repeat)
 --verbose               more informative output (can repeat)
 --strict                makes latexml less forgiving of errors
 --bibtex                processes a BibTeX bibliography.
 --xml                   requests xml output (default).
 --tex                   requests TeX output after expansion.
 --box                   requests box output after expansion
                         and digestion.
 --format=name           requests &quot;name&quot; as the output format.
                         Supported: tex,box,xml,html4,html5,xhtml
                         html implies html5
 --noparse               suppresses parsing math (default: off)
 --parse=name            enables parsing math (default: on)
                         and selects parser framework &quot;name&quot;.
                         Supported: RecDescent, no
 --profile=name          specify profile as defined in
                         LaTeXML::Common::Config
                         Supported: standard|math|fragment|...
                         (default: standard)
 --mode=name             Alias for profile
 --cache_key=name        Provides a name for the current option set,
                         to enable daemonized conversions without
                         needing re-initializing
 --whatsin=chunk         Defines the provided input chunk,
                         choose from document (default), fragment
                         and formula
 --whatsout=chunk        Defines the expected output chunk,
                         choose from document (default), fragment
                         and formula
 --post                  requests a followup post-processing
 --nopost                forbids followup post-processing
 --validate, --novalidate Enables (the default) or disables
                         validation of the source xml.
 --omitdoctype           omits the Doctype declaration,
 --noomitdoctype         disables the omission (the default)
 --numbersections        enables (the default) the inclusion of
                         section numbers in titles, crossrefs.
 --nonumbersections      disables the above
 --timestamp             provides a timestamp (typically a time and date)
                         to be embedded in the comments
 --embed                 requests an embeddable XHTML snippet
                         (requires: --post,--profile=fragment)
                         DEPRECATED: Use --whatsout=fragment
                         TODO: Remove completely
 --stylesheet            specifies a stylesheet,
                         to be used by the post-processor.
 --css=cssfile           adds a css stylesheet to html/xhtml
                         (can be repeated)
 --nodefaultresources    disables processing built-in resources
 --javascript=jsfile     adds a link to a javascript file into
                         html/html5/xhtml (can be repeated)
 --icon=iconfile         specify a file to use as a &quot;favicon&quot;
 --xsltparameter=name:value passes parameters to the XSLT.
 --split                 requests splitting each document
 --nosplit               disables the above (default)
 --splitat               sets level to split the document
 --splitpath=xpath       sets xpath expression to use for
                         splitting (default splits at
                         sections, if splitting is enabled)
 --splitnaming=(id|idrelative|label|labelrelative) specifies
                         how to name split files (idrelative).
 --scan                  scans documents to extract ids,
                         labels, etc.
                         section titles, etc. (default)
 --noscan                disables the above
 --crossref              fills in crossreferences (default)
 --nocrossref            disables the above
 --urlstyle=(server|negotiated|file) format to use for urls
                         (default server).
 --navigationtoc=(context|none) generates a table of contents
                         in navigation bar
 --index                 requests creating an index (default)
 --noindex               disables the above
 --splitindex            Splits index into pages per initial.
 --nosplitindex          disables the above (default)
 --permutedindex         permutes index phrases in the index
 --nopermutedindex       disables the above (default)
 --bibliography=file     sets a bibliography file
 --splitbibliography     splits the bibliography into pages per
                         initial.
 --nosplitbibliography   disables the above (default)
 --prescan               carries out only the split (if
                         enabled) and scan, storing
                         cross-referencing data in dbfile
                         (default is complete processing)
 --dbfile=dbfile         sets file to store crossreferences
 --sitedirectory=dir     sets the base directory of the site
 --sourcedirectory=dir   sets the base directory of the
                         original TeX source
 --source=input          as an alternative to passing the input as
                         the last argument, after the option set
                         you can also specify it as the value here.
                         useful for predictable API calls
 --mathimages            converts math to images
                         (default for html4 format)
 --nomathimages          disables the above
 --mathimagemagnification=mag specifies magnification factor
 --presentationmathml    converts math to Presentation MathML
                         (default for xhtml &amp; html5 formats)
 --pmml                  alias for --presentationmathml
 --nopresentationmathml  disables the above
 --linelength=n          formats presentation mathml to a
                         linelength max of n characters
 --contentmathml         converts math to Content MathML
 --nocontentmathml       disables the above (default)
 --cmml                  alias for --contentmathml
 --openmath              converts math to OpenMath
 --noopenmath            disables the above (default)
 --om                    alias for --openmath
 --keepXMath             preserves the intermediate XMath
                         representation (default is to remove)
 --mathtex               adds TeX annotation to parallel markup
 --nomathtex             disables the above (default)
 --unicodemath           adds UnicodeMath annotation to parallel markup
 --nounicodemath         disables the above (default)
 --parallelmath          use parallel math annotations (default)
 --noparallelmath        disable parallel math annotations
 --plane1                use plane-1 unicode for symbols
                         (default, if needed)
 --noplane1              do not use plane-1 unicode
 --graphicimages         converts graphics to images (default)
 --nographicimages       disables the above
 --graphicsmap=type.type specifies a graphics file mapping
 --pictureimages         converts picture environments to
                         images (default)
 --nopictureimages       disables the above
 --svg                   converts picture environments to SVG
 --nosvg                 disables the above (default)
 --nocomments            omit comments from the output
 --inputencoding=enc     specify the input encoding.
 --debug=package         enables debugging output for the named
                         package
</pre>
<p>If you want to provide a TeX snippet directly on input, rather than supply a filename, use the &quot;literal:&quot; protocol to prefix your snippet.</p> <h2>OPTIONS AND ARGUMENTS</h2> <h3>General Options</h3>
<dl> 
<dt>&quot;--verbose&quot;</dt> 
<dd>Increases the verbosity of output during processing, used twice is pretty chatty. <br/> Can be useful for getting more details when errors occur.</dd> 
<dt>&quot;--quiet&quot;</dt> 
<dd>Reduces the verbosity of output during processing, used twice is pretty silent.</dd> 
<dt>&quot;--VERSION&quot;</dt> 
<dd>Shows the version number of the LaTeXML package..</dd> 
<dt>&quot;--debug&quot;=<i>package</i></dt> 
<dd>Enables debugging output for the named package. The package is given without the leading LaTeXML::.</dd> 
<dt>&quot;--base&quot;=<i>dir</i></dt> 
<dd>Specifies the base working directory for the conversion server. <br/> Useful when converting sets of documents that use relative paths.</dd> 
<dt>&quot;--log&quot;=<i>file</i></dt> 
<dd>Specifies the log file; be default any conversion messages are printed to STDERR.</dd> 
<dt>&quot;--help&quot;</dt> 
<dd>Shows this help message.</dd>
</dl> <h3>Source Options</h3>
<dl> 
<dt>&quot;--destination&quot;=<i>file</i></dt> 
<dd>Specifies the destination file; by default the XML is written to STDOUT.</dd> 
<dt>&quot;--preload&quot;=<i>module</i></dt> 
<dd>Requests the loading of an optional module or package. This may be useful if the TeX code <br/> does not specifically require the module (eg. through input or usepackage). <br/> For example, use &quot;--preload=LaTeX.pool&quot; to force LaTeX mode.</dd> 
<dt>&quot;--preamble&quot;=<i>file</i></dt> 
<dd>Requests the loading of a tex file with document frontmatter, to be read in before the converted document, <br/> but after all --preload entries. <p>Note that the given file MUST contain \begin{document} or an equivalent environment start, <br/> when processing LaTeX documents.</p> <p>If the file does not contain content to appear in the final document, but only macro definitions and <br/> setting of internal counters, it is more appropriate to use --preload instead.</p> </dd> 
<dt>&quot;--postamble&quot;=<i>file</i></dt> 
<dd>Requests the loading of a tex file with document backmatter, to be read in after the converted document. <p>Note that the given file MUST contain \end{document} or an equivalent environment end, <br/> when processing LaTeX documents.</p> </dd> 
<dt>&quot;--sourcedirectory&quot;=<i>source</i></dt> 
<dd>Specifies the directory where the original latex source is located. Unless LaTeXML is run from that directory, or it can be determined from the xml filename, it may be necessary to specify this option in order to find graphics and style files.</dd> 
<dt>&quot;--path&quot;=<i>dir</i></dt> 
<dd>Add <i>dir</i> to the search paths used when searching for files, modules, style files, etc; <br/> somewhat like TEXINPUTS. This option can be repeated.</dd> 
<dt>&quot;--validate&quot;, &quot;--novalidate&quot;</dt> 
<dd>Enables (or disables) the validation of the source XML document (the default).</dd> 
<dt>&quot;--bibtex&quot;</dt> 
<dd>Forces latexml to treat the file as a BibTeX bibliography. <br/> Note that the timing is slightly different than the usual <br/> case with BibTeX and LaTeX. In the latter case, BibTeX simply <br/> selects and formats a subset of the bibliographic entries; the <br/> actual TeX expansion is carried out when the result is included <br/> in a LaTeX document. In contrast, latexml processes and expands <br/> the entire bibliography; the selection of entries is done <br/> during post-processing. This also means that any packages <br/> that define macros used in the bibliography must be <br/> specified using the &quot;--preload&quot; option.</dd> 
<dt>&quot;--inputencoding=&quot;<i>encoding</i></dt> 
<dd>Specify the input encoding, eg. &quot;--inputencoding=iso-8859-1&quot;. <br/> The encoding must be one known to Perl's Encode package. <br/> Note that this only enables the translation of the input bytes to <br/> UTF-8 used internally by LaTeXML, but does not affect catcodes. <br/> In such cases, you should be using the inputenc package. <br/> Note also that this does not affect the output encoding, which is <br/> always UTF-8.</dd>
</dl> <h3>TeX Conversion Options</h3>
<dl> 
<dt>&quot;--includestyles&quot;</dt> 
<dd>This optional allows processing of style files (files with extensions &quot;sty&quot;, <br/> &quot;cls&quot;, &quot;clo&quot;, &quot;cnf&quot;). By default, these files are ignored unless a latexml <br/> implementation of them is found (with an extension of &quot;ltxml&quot;). <p>These style files generally fall into two classes: Those <br/> that merely affect document style are ignorable in the XML. <br/> Others define new markup and document structure, often using <br/> deeper LaTeX macros to achieve their ends. Although the omission <br/> will lead to other errors (missing macro definitions), it is <br/> unlikely that processing the TeX code in the style file will <br/> lead to a correct document.</p> </dd> 
<dt>&quot;--timeout&quot;=<i>secs</i></dt> 
<dd>Set time cap for conversion jobs, in seconds. Any job failing to convert in the <br/> time range would return with a Fatal error of timing out. <br/> Default value is 600, set to 0 to disable.</dd> 
<dt>&quot;--nocomments&quot;</dt> 
<dd>Normally latexml preserves comments from the source file, and adds a comment every 25 lines as <br/> an aid in tracking the source. The option --nocomments discards such comments.</dd> 
<dt>&quot;--documentid&quot;=<i>id</i></dt> 
<dd>Assigns an ID to the root element of the XML document. This ID is generally <br/> inherited as the prefix of ID's on all other elements within the document. <br/> This is useful when constructing a site of multiple documents so that <br/> all nodes have unique IDs.</dd> 
<dt>&quot;--strict&quot;</dt> 
<dd>Specifies a strict processing mode. By default, undefined control sequences and <br/> invalid document constructs (that violate the DTD) give warning messages, but attempt <br/> to continue processing. Using &quot;--strict&quot; makes them generate fatal errors.</dd> 
<dt>&quot;--post&quot;</dt> 
<dd>Request post-processing, auto-enabled by any requested post-processor. Disabled by default. <br/> If post-processing is enabled, the graphics and cross-referencing processors are on by default.</dd>
</dl> <h3>Format Options</h3>
<dl> 
<dt>&quot;--format&quot;=&quot;(html|html5|html4|xhtml|xml|epub)&quot;</dt> 
<dd>Specifies the output format for post processing. By default, it will be guessed from the file extension of the destination (if given), with html implying &quot;html5&quot;, xhtml implying &quot;xhtml&quot; and the default being &quot;xml&quot;, which you probably don't want. <p>The &quot;html5&quot; format converts the material to html5 form with mathematics as MathML; &quot;html5&quot; supports SVG. &quot;html4&quot; format converts the material to the earlier html form, version 4, and the mathematics to png images. &quot;xhtml&quot; format converts to xhtml and uses presentation MathML (after attempting to parse the mathematics) for representing the math. &quot;html5&quot; similarly converts math to presentation MathML. In these cases, any graphics will be converted to web-friendly formats and/or copied to the destination directory. If you simply specify &quot;html&quot;, it will treat that as &quot;html5&quot;.</p> <p>For the default, &quot;xml&quot;, the output is left in LaTeXML's internal xml, although the math can be converted by enabling one of the math postprocessors, such as --pmml to obtain presentation MathML. For html, html5 and xhtml, a default stylesheet is provided, but see the &quot;--stylesheet&quot; option.</p> </dd> 
<dt>&quot;--xml&quot;</dt> 
<dd>Requests XML output; this is the default. <br/> DEPRECATED: use --format=xml instead</dd> 
<dt>&quot;--tex&quot;</dt> 
<dd>Requests TeX output for debugging purposes; <br/> processing is only carried out through expansion and digestion. <br/> This may not be quite valid TeX, since Unicode may be introduced.</dd> 
<dt>&quot;--box&quot;</dt> 
<dd>Requests Box output for debugging purposes; <br/> processing is carried out through expansion and digestions, <br/> and the result is printed.</dd> 
<dt>&quot;--profile&quot;</dt> 
<dd>Variety of shorthand profiles. <br/> Note that the profiles come with a variety of preset options. <br/> You can examine any of them in their &quot;resources/Profiles/name.opt&quot; <br/> file. <p>Example: &quot;latexmlc --profile=math 'literal:1+2=3'&quot;</p> </dd> 
<dt>&quot;--omitdoctype&quot;, &quot;--noomitdoctype&quot;</dt> 
<dd>Omits (or includes) the document type declaration. The default is to include it if the document model was based on a DTD.</dd> 
<dt>&quot;--numbersections&quot;, &quot;--nonumbersections&quot;</dt> 
<dd>Includes (default), or disables the inclusion of section, equation, etc, numbers in the formatted document and crossreference links.</dd> 
<dt>&quot;--stylesheet&quot;=<i>xslfile</i></dt> 
<dd>Requests the XSL transformation of the document using the given xslfile as stylesheet. If the stylesheet is omitted, a `standard' one appropriate for the format (html4, html5 or xhtml) will be used.</dd> 
<dt>&quot;--css&quot;=<i>cssfile</i></dt> 
<dd>Adds <i>cssfile</i> as a css stylesheet to be used in the transformed html/html5/xhtml. Multiple stylesheets can be used; they are included in the html in the order given, following the default &quot;ltx-LaTeXML.css&quot; (unless &quot;--nodefaultcss&quot;). The stylesheet is copied to the destination directory, unless it is an absolute url. <p>Some stylesheets included in the distribution are <br/> --css=navbar-left Puts a navigation bar on the left. <br/> (default omits navbar) <br/> --css=navbar-right Puts a navigation bar on the left. <br/> --css=theme-blue A blue coloring theme for headings. <br/> --css=amsart A style suitable for journal articles.</p> </dd> 
<dt>&quot;--javascript&quot;=<i>jsfile</i></dt> 
<dd>Includes a link to the javascript file <i>jsfile</i>, to be used in the transformed html/html5/xhtml. Multiple javascript files can be included; they are linked in the html in the order given. The javascript file is copied to the destination directory, unless it is an absolute url.</dd> 
<dt>&quot;--icon&quot;=<i>iconfile</i></dt> 
<dd>Copies <i>iconfile</i> to the destination directory and sets up the linkage in the transformed html/html5/xhtml to use that as the &quot;favicon&quot;.</dd> 
<dt>&quot;--nodefaultresources&quot;</dt> 
<dd>Disables the copying and inclusion of resources added by the binding files; This includes CSS, javascript or other files. This does not affect resources explicitly requested by the &quot;--css&quot; or &quot;--javascript&quot; options.</dd> 
<dt>&quot;--timestamp&quot;=<i>timestamp</i></dt> 
<dd>Provides a timestamp (typically a time and date) to be embedded in the comments by the stock XSLT stylesheets. If you don't supply a timestamp, the current time and date will be used. (You can use &quot;--timestamp=0&quot; to omit the timestamp).</dd> 
<dt>&quot;--xsltparameter&quot;=<i>name</i>:<i>value</i></dt> 
<dd>Passes parameters to the XSLT stylesheet. See the manual or the stylesheet itself for available parameters.</dd>
</dl> <h3>Site &amp; Crossreferencing Options</h3>
<dl> 
<dt>&quot;--split&quot;, &quot;--nosplit&quot;</dt> 
<dd>Enables or disables (default) the splitting of documents into multiple `pages'. If enabled, the the document will be split into sections, bibliography, index and appendices (if any) by default, unless &quot;--splitpath&quot; is specified.</dd> 
<dt>&quot;--splitat=&quot;<i>unit</i></dt> 
<dd>Specifies what level of the document to split at. Should be one of &quot;chapter&quot;, &quot;section&quot; (the default), &quot;subsection&quot; or &quot;subsubsection&quot;. For more control, see &quot;--splitpath&quot;.</dd> 
<dt>&quot;--splitpath=&quot;<i>xpath</i></dt> 
<dd>Specifies an XPath expression to select nodes that will generate separate pages. The default splitpath is <br/> //ltx:section | //ltx:bibliography | //ltx:appendix | //ltx:index <p>Specifying</p>  <pre>  --splitpath=&quot;//ltx:section | //ltx:subsection
         | //ltx:bibliography | //ltx:appendix | //ltx:index&quot;
    </pre> <p>would split the document at subsections as well as sections.</p> </dd> 
<dt>&quot;--splitnaming&quot;=&quot;(id|idrelative|label|labelrelative)&quot;</dt> 
<dd>Specifies how to name the files for subdocuments created by splitting. The values &quot;id&quot; and &quot;label&quot; simply use the id or label of the subdocument's root node for it's filename. &quot;idrelative&quot; and &quot;labelrelative&quot; use the portion of the id or label that follows the parent document's id or label. Furthermore, to impose structure and uniqueness, if a split document has children that are also split, that document (and it's children) will be in a separate subdirectory with the name index.</dd> 
<dt>&quot;--scan&quot;, &quot;--noscan&quot;</dt> 
<dd>Enables (default) or disables the scanning of documents for ids, labels, references, indexmarks, etc, for use in filling in refs, cites, index and so on. It may be useful to disable when generating documents not based on the LaTeXML doctype.</dd> 
<dt>&quot;--crossref&quot;, &quot;--nocrossref&quot;</dt> 
<dd>Enables (default) or disables the filling in of references, hrefs, etc based on a previous scan (either from &quot;--scan&quot;, or &quot;--dbfile&quot;) It may be useful to disable when generating documents not based on the LaTeXML doctype.</dd> 
<dt>&quot;--urlstyle&quot;=&quot;(server|negotiated|file)&quot;</dt> 
<dd>This option determines the way that URLs within the documents are formatted, depending on the way they are intended to be served. The default, &quot;server&quot;, eliminates unnecessary trailing &quot;index.html&quot;. With &quot;negotiated&quot;, the trailing file extension (typically &quot;html&quot; or &quot;xhtml&quot;) are eliminated. The scheme &quot;file&quot; preserves complete (but relative) urls so that the site can be browsed as files without any server.</dd> 
<dt>&quot;--navigationtoc&quot;=&quot;(context|none)&quot;</dt> 
<dd>Generates a table of contents in the navigation bar; default is &quot;none&quot;. The `context' style of TOC, is somewhat verbose and reveals more detail near the current page; it is most suitable for navigation bars placed on the left or right. Other styles of TOC should be developed and added here, such as a short form.</dd> 
<dt>&quot;--index&quot;, &quot;--noindex&quot;</dt> 
<dd>Enables (default) or disables the generation of an index from indexmarks embedded within the document. Enabling this has no effect unless there is an index element in the document (generated by \printindex).</dd> 
<dt>&quot;--splitindex&quot;, &quot;--nosplitindex&quot;</dt> 
<dd>Enables or disables (default) the splitting of generated indexes into separate pages per initial letter.</dd> 
<dt>&quot;--bibliography=&quot;<i>pathname</i></dt> 
<dd>Specifies a bibliography generated from a BibTeX file to be used to fill in a bibliography element. Hand-written bibliographies placed in a &quot;thebibliography&quot; environment do not need this. The option has no effect unless there is an bibliography element in the document (generated by \bibliography). <p>Note that this option provides the bibliography to be used to fill in the bibliography element (generated by &quot;\bibliography&quot;); latexmlpost does not (currently) directly process and format such a bibliography.</p> </dd> 
<dt>&quot;--splitbibliography&quot;, &quot;--nosplitbibliography&quot;</dt> 
<dd>Enables or disables (default) the splitting of generated bibliographies into separate pages per initial letter.</dd> 
<dt>&quot;--prescan&quot;</dt> 
<dd>By default &quot;latexmlpost&quot; processes a single document into one (or more; see &quot;--split&quot;) destination files in a single pass. When generating a complicated site consisting of several documents it may be advantageous to first scan through the documents to extract and store (in &quot;dbfile&quot;) cross-referencing data (such as ids, titles, urls, and so on). A later pass then has complete information allowing all documents to reference each other, and also constructs an index and bibliography that reflects the entire document set. The same effect (though less efficient) can be achieved by running &quot;latexmlpost&quot; twice, provided a &quot;dbfile&quot; is specified.</dd> 
<dt>&quot;--dbfile&quot;<i>=file</i></dt> 
<dd>Specifies a filename to use for the crossreferencing data when using two-pass processing. This file may reside in the intermediate destination directory.</dd> 
<dt>&quot;--sitedirectory=&quot;<i>dir</i></dt> 
<dd>Specifies the base directory of the overall web site. Pathnames in the database are stored in a form relative to this directory to make it more portable.</dd> 
<dt>&quot;--embed&quot;</dt> 
<dd>TODO: Deprecated, use --whatsout=fragment Requests an embeddable XHTML div (requires: --post --format=xhtml), <br/> respectively the top division of the document's body. <br/> Caveat: This experimental mode is enabled only for fragment profile and post-processed <br/> documents (to XHTML).</dd>
</dl> <h3>Math Options</h3>
<p>These options specify how math should be converted into other formats. Multiple formats can be requested; how they will be combined depends on the format and other options.</p>
<dl> 
<dt>&quot;--noparse&quot;</dt> 
<dd>Suppresses parsing math (default: parsing is on)</dd> 
<dt>&quot;--parse=name&quot;</dt> 
<dd>Enables parsing math (default: parsing is on) <br/> and selects parser framework &quot;name&quot;. <br/> Supported: RecDescent, no <br/> Tip: --parse=no is equivalent to --noparse</dd> 
<dt>&quot;--mathimages&quot;, &quot;--nomathimages&quot;</dt> 
<dd>Requests or disables the conversion of math to images (png by default). Conversion is the default for html4 format.</dd> 
<dt>&quot;--mathsvg&quot;, &quot;--nomathsvg&quot;</dt> 
<dd>Requests or disables the conversion of math to svg images.</dd> 
<dt>&quot;--mathimagemagnification=&quot;<i>factor</i></dt> 
<dd>Specifies the magnification used for math images (both png and svg), if they are made. Default is 1.75.</dd> 
<dt>&quot;--presentationmathml&quot;, &quot;--nopresentationmathml&quot;</dt> 
<dd>Requests or disables conversion of math to Presentation MathML. Conversion is the default for xhtml and html5 formats.</dd> 
<dt>&quot;--linelength&quot;<i>=number</i></dt> 
<dd>(Experimental) Line-breaks the generated Presentation MathML so that it is no longer than <i>number</i> `characters'.</dd> 
<dt>&quot;--plane1&quot;</dt> 
<dd>Converts the content of Presentation MathML token elements to the appropriate Unicode Plane-1 codepoints according to the selected font, when applicable (the default).</dd> 
<dt>&quot;--hackplane1&quot;</dt> 
<dd>Converts the content of Presentation MathML token elements to the appropriate Unicode Plane-1 codepoints according to the selected font, but only for the mathvariants double-struck, fraktur and script. This gives support for current (as of August 2009) versions of Firefox and MathPlayer, provided a sufficient set of fonts is available (eg. STIX).</dd> 
<dt>&quot;--contentmathml&quot;, &quot;--nocontentmathml&quot;</dt> 
<dd>Requests or disables conversion of math to Content MathML. Conversion is disabled by default. <b>Note</b> that this conversion is only partially implemented.</dd> 
<dt>&quot;--openmath&quot;</dt> 
<dd>Requests or disables conversion of math to OpenMath. Conversion is disabled by default. <b>Note</b> that this conversion is only partially implemented.</dd> 
<dt>&quot;--keepXMath&quot;, &quot;--xmath&quot;</dt> 
<dd>By default, when any of the MathML or OpenMath conversions are used, the intermediate math representation will be removed; this option preserves it; it will be used as secondary parallel markup, when it follows the options for other math representations.</dd>
</dl> <h3>Graphics Options</h3>
<dl> 
<dt>&quot;--graphicimages&quot;, &quot;--nographicimages&quot;</dt> 
<dd>Enables (default) or disables the conversion of graphics to web-appropriate format (png).</dd> 
<dt>&quot;--graphicsmap=&quot;<i>sourcetype.desttype</i></dt> 
<dd>Specifies a mapping of graphics file types. Typically, graphics elements specify a graphics file that will be converted to a more appropriate file target format; for example, postscript files used for graphics with LaTeX will be converted to png format for use on the web. As with LaTeX, when a graphics file is specified without a file type, the system will search for the most appropriate target type file. <p>When this option is used, it overrides <i>and replaces</i> the defaults and provides a mapping of <i>sourcetype</i> to <i>desttype</i>. The option can be repeated to provide several mappings, with the earlier formats preferred. If the <i>desttype</i> is omitted, it specifies copying files of type <i>sourcetype</i>, unchanged.</p> <p>The default settings is equivalent to having supplied the options: <br/> svg png gif jpg jpeg eps.png ps.png ai.png pdf.png</p> <p>The first formats are preferred and used unchanged, while the latter ones are converted to png.</p> </dd> 
<dt>&quot;--pictureimages&quot;, &quot;--nopictureimages&quot;</dt> 
<dd>Enables (default) or disables the conversion of picture environments and pstricks material into images.</dd> 
<dt>&quot;--svg&quot;, &quot;--nosvg&quot;</dt> 
<dd>Enables or disables (default) the conversion of picture environments and pstricks material to SVG.</dd>
</dl> <h3>Daemon, Server and Client Options</h3>
<p>Options used only for daemonized conversions, e.g. talking to a remote server via latexmlc, or local processing via the &quot;LaTeXML::Plugin::latexmls&quot; plugin.</p>
<p>For reliable communication and a stable conversion experience, invoke latexmls only through the latexmlc client (you need to set --expire to a positive value, in order to request auto-spawning of a dedicated conversion server).</p>
<dl> 
<dt>&quot;--autoflush&quot;=<i>count</i></dt> 
<dd>Automatically restart the daemon after converting &quot;count&quot; inputs. <br/> Good practice for vast batch jobs. (default: 100)</dd> 
<dt>&quot;--expire&quot;=<i>secs</i></dt> 
<dd>Set an inactivity timeout value in seconds. <br/> If the server process is not given any input for the specified duration, <br/> it will automatically terminate. <br/> The default value is 600 seconds, set to 0 to never expire, <br/> -1 to entirely opt out of using an independent server.</dd> 
<dt>&quot;--address&quot;=<i>URL</i></dt> 
<dd>Specify server address (default: localhost)</dd> 
<dt>&quot;--port&quot;=<i>number</i></dt> 
<dd>Specify server port (default: 3334 for math, 3344 for fragment and 3354 for standard)</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt; Deyan Ginev &lt;deyan.ginev@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
