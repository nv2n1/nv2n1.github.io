---

title: "pandoc(1)"
name: "pandoc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pandoc/"
description: "pandoc – general markup converter"
---

<p>pandoc – general markup converter</p> <h2>SYNOPSIS</h2>
<pre><code>pandoc [options]
    [input-file]...</code></pre><h2>DESCRIPTION</h2>
<p>Pandoc is a Haskell library for converting from one markup format to another, and a command-line tool that uses this library.</p>
<p>Pandoc can convert between numerous markup and word processing formats, including, but not limited to, various flavors of Markdown, HTML, LaTeX and Word docx. For the full lists of input and output formats, see the --from and --to options below. Pandoc can also produce PDF output: see creating a PDF, below.</p>
<p>Pandoc’s enhanced version of Markdown includes syntax for tables, definition lists, metadata blocks, footnotes, citations, math, and much more. See below under Pandoc’s Markdown.</p>
<p>Pandoc has a modular design: it consists of a set of readers, which parse text in a given format and produce a native representation of the document (an <i>abstract syntax tree</i> or AST), and a set of writers, which convert this native representation into a target format. Thus, adding an input or output format requires only adding a reader or writer. Users can also run custom pandoc filters to modify the intermediate AST.</p>
<p>Because pandoc’s intermediate representation of a document is less expressive than many of the formats it converts between, one should not expect perfect conversions between every format and every other. Pandoc attempts to preserve the structural elements of a document, but not formatting details such as margin size. And some document elements, such as complex tables, may not fit into pandoc’s simple document model. While conversions from pandoc’s Markdown to all formats aspire to be perfect, conversions from formats more expressive than pandoc’s Markdown can be expected to be lossy.</p> <h3>Using pandoc</h3>
<p>If no <i>input-files</i> are specified, input is read from <i>stdin</i>. Output goes to <i>stdout</i> by default. For output to a file, use the -o/--output option:</p>
<dl> 
 
<dd> <pre>pandoc -o output.html input.txt
    </pre> </dd>
</dl>
<p>By default, pandoc produces a document fragment. To produce a standalone document (e.g. a valid HTML file including &lt;head&gt; and &lt;body&gt;), use the -s or --standalone flag:</p>
<dl> 
 
<dd> <pre>pandoc -s -o output.html input.txt
    </pre> </dd>
</dl>
<p>For more information on how standalone documents are produced, see Templates below.</p>
<p>If multiple input files are given, pandoc will concatenate them all (with blank lines between them) before parsing. (Use --file-scope to parse files individually.)</p> <h3>Specifying formats</h3>
<p>The format of the input and output can be specified explicitly using command-line options. The input format can be specified using the -f/--from option, the output format using the -t/--to option. Thus, to convert hello.txt from Markdown to LaTeX, you could type:</p>
<dl> 
 
<dd> <pre>pandoc -f markdown -t latex hello.txt
    </pre> </dd>
</dl>
<p>To convert hello.html from HTML to Markdown:</p>
<dl> 
 
<dd> <pre>pandoc -f html -t markdown hello.html
    </pre> </dd>
</dl>
<p>Supported input and output formats are listed below under Options (see -f for input formats and -t for output formats). You can also use pandoc --list-input-formats and pandoc --list-output-formats to print lists of supported formats.</p>
<p>If the input or output format is not specified explicitly, pandoc will attempt to guess it from the extensions of the filenames. Thus, for example,</p>
<dl> 
 
<dd> <pre>pandoc -o hello.tex hello.txt
    </pre> </dd>
</dl>
<p>will convert hello.txt from Markdown to LaTeX. If no output file is specified (so that output goes to <i>stdout</i>), or if the output file’s extension is unknown, the output format will default to HTML. If no input file is specified (so that input comes from <i>stdin</i>), or if the input files’ extensions are unknown, the input format will be assumed to be Markdown.</p> <h3>Character encoding</h3>
<p>Pandoc uses the UTF-8 character encoding for both input and output. If your local character encoding is not UTF-8, you should pipe input and output through iconv:</p>
<dl> 
 
<dd> <pre>iconv -t utf-8 input.txt | pandoc | iconv -f utf-8
    </pre> </dd>
</dl>
<p>Note that in some output formats (such as HTML, LaTeX, ConTeXt, RTF, OPML, DocBook, and Texinfo), information about the character encoding is included in the document header, which will only be included if you use the -s/--standalone option.</p> <h3>Creating a PDF</h3>
<p>To produce a PDF, specify an output file with a .pdf extension:</p>
<dl> 
 
<dd> <pre>pandoc test.txt -o test.pdf
    </pre> </dd>
</dl>
<p>By default, pandoc will use LaTeX to create the PDF, which requires that a LaTeX engine be installed (see --pdf-engine below). Alternatively, pandoc can use ConTeXt, roff ms, or HTML as an intermediate format. To do this, specify an output file with a .pdf extension, as before, but add the --pdf-engine option or -t context, -t html, or -t ms to the command line. The tool used to generate the PDF from the intermediate format may be specified using --pdf-engine.</p>
<p>You can control the PDF style using variables, depending on the intermediate format used: see variables for LaTeX, variables for ConTeXt, variables for wkhtmltopdf, variables for ms. When HTML is used as an intermediate format, the output can be styled using --css.</p>
<p>To debug the PDF creation, it can be useful to look at the intermediate representation: instead of -o test.pdf, use for example -s -o test.tex to output the generated LaTeX. You can then test it with pdflatex test.tex.</p>
<p>When using LaTeX, the following packages need to be available (they are included with all recent versions of TeX Live): amsfonts, amsmath, lm, unicode-math, iftex, listings (if the --listings option is used), fancyvrb, longtable, caption, booktabs, multirow (if the document contains a table with cells that cross multiple rows), graphicx (if the document contains images), bookmark, xcolor, soul, geometry (with the geometry variable set), setspace (with linestretch), and babel (with lang). If CJKmainfont is set, xeCJK is needed if xelatex is used, else luatexja is needed if lualatex is used. framed is required if code is highlighted in a scheme that use a colored background. The use of xelatex or lualatex as the PDF engine requires fontspec. lualatex uses selnolig and lua-ul. xelatex uses bidi (with the dir variable set). If the mathspec variable is set, xelatex will use mathspec instead of unicode-math. The csquotes package will be used for typography if the csquotes variable or metadata field is set to a true value. The natbib, biblatex, bibtex, and biber packages can optionally be used for citation rendering. If math with \cancel, \bcancel, or \xcancel is used, the cancel package is needed. The following packages will be used to improve output quality if present, but pandoc does not require them to be present: upquote (for straight quotes in verbatim environments), microtype (for better spacing adjustments), parskip (for better inter-paragraph spaces), xurl (for better line breaks in URLs), and footnotehyper or footnote (to allow footnotes in tables).</p> <h3>Reading from the Web</h3>
<p>Instead of an input file, an absolute URI may be given. In this case pandoc will fetch the content using HTTP:</p>
<dl> 
 
<dd> <pre>pandoc -f html -t markdown https://www.fsf.org
    </pre> </dd>
</dl>
<p>It is possible to supply a custom User-Agent string or other header when requesting a document from a URL:</p>
<dl> 
 
<dd> <pre>pandoc -f html -t markdown --request-header User-Agent:&quot;Mozilla/5.0&quot; \
  https://www.fsf.org
    </pre> </dd>
</dl> <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt>-f <i>FORMAT</i>, -r <i>FORMAT</i>, --from=<i>FORMAT</i>, --read=<i>FORMAT</i></dt> 
<dd>Specify input format. <i>FORMAT</i> can be:</dd>
</dl> <ul> <li>asciidoc (AsciiDoc markup)</li> <li>bibtex (BibTeX bibliography)</li> <li>biblatex (BibLaTeX bibliography)</li> <li>bits (BITS XML, alias for jats)</li> <li>commonmark (CommonMark Markdown)</li> <li>commonmark_x (CommonMark Markdown with extensions)</li> <li>creole (Creole 1.0)</li> <li>csljson (CSL JSON bibliography)</li> <li>csv (CSV table)</li> <li>tsv (TSV table)</li> <li>djot (Djot markup)</li> <li>docbook (DocBook)</li> <li>docx (Word docx)</li> <li>dokuwiki (DokuWiki markup)</li> <li>endnotexml (EndNote XML bibliography)</li> <li>epub (EPUB)</li> <li>fb2 (FictionBook2 e-book)</li> <li>gfm (GitHub-Flavored Markdown), or the deprecated and less accurate markdown_github; use markdown_github only if you need extensions not supported in gfm.</li> <li>haddock (Haddock markup)</li> <li>html (HTML)</li> <li>ipynb (Jupyter notebook)</li> <li>jats (JATS XML)</li> <li>jira (Jira/Confluence wiki markup)</li> <li>json (JSON version of native AST)</li> <li>latex (LaTeX)</li> <li>markdown (Pandoc’s Markdown)</li> <li>markdown_mmd (MultiMarkdown)</li> <li>markdown_phpextra (PHP Markdown Extra)</li> <li>markdown_strict (original unextended Markdown)</li> <li>mediawiki (MediaWiki markup)</li> <li>man (roff man)</li> <li>mdoc (mdoc manual page markup)</li> <li>muse (Muse)</li> <li>native (native Haskell)</li> <li>odt (OpenDocument text document)</li> <li>opml (OPML)</li> <li>org (Emacs Org mode)</li> <li>pod (Perl’s Plain Old Documentation)</li> <li>pptx (PowerPoint)</li> <li>ris (RIS bibliography)</li> <li>rtf (Rich Text Format)</li> <li>rst (reStructuredText)</li> <li>t2t (txt2tags)</li> <li>textile (Textile)</li> <li>tikiwiki (TikiWiki markup)</li> <li>twiki (TWiki markup)</li> <li>typst (typst)</li> <li>vimwiki (Vimwiki)</li> <li>xlsx (Excel spreadsheet)</li> <li>xml (XML version of native AST)</li> <li>the path of a custom Lua reader, see Custom readers and writers below</li>
</ul>
<p>Extensions can be individually enabled or disabled by appending +EXTENSION or -EXTENSION to the format name. See Extensions below, for a list of extensions and their names. See --list-input-formats and --list-extensions, below.</p> <dl> 
<dt>-t <i>FORMAT</i>, -w <i>FORMAT</i>, --to=<i>FORMAT</i>, --write=<i>FORMAT</i></dt> 
<dd>Specify output format. <i>FORMAT</i> can be:</dd>
</dl> <ul> <li>ansi (text with ANSI escape codes, for terminal viewing)</li> <li>asciidoc (modern AsciiDoc as interpreted by Asciidoctor)</li> <li>asciidoc_legacy (AsciiDoc as interpreted by asciidoc-py).</li> <li>asciidoctor (deprecated synonym for asciidoc)</li> <li>bbcode BBCode</li> <li>bbcode_fluxbb BBCode (FluxBB)</li> <li>bbcode_phpbb BBCode (phpBB)</li> <li>bbcode_steam BBCode (Steam)</li> <li>bbcode_hubzilla BBCode (Hubzilla)</li> <li>bbcode_xenforo BBCode (xenForo)</li> <li>beamer (LaTeX beamer slide show)</li> <li>bibtex (BibTeX bibliography)</li> <li>biblatex (BibLaTeX bibliography)</li> <li>chunkedhtml (zip archive of multiple linked HTML files)</li> <li>commonmark (CommonMark Markdown)</li> <li>commonmark_x (CommonMark Markdown with extensions)</li> <li>context (ConTeXt)</li> <li>csljson (CSL JSON bibliography)</li> <li>djot (Djot markup)</li> <li>docbook or docbook4 (DocBook 4)</li> <li>docbook5 (DocBook 5)</li> <li>docx (Word docx)</li> <li>dokuwiki (DokuWiki markup)</li> <li>epub or epub3 (EPUB v3 book)</li> <li>epub2 (EPUB v2)</li> <li>fb2 (FictionBook2 e-book)</li> <li>gfm (GitHub-Flavored Markdown), or the deprecated and less accurate markdown_github; use markdown_github only if you need extensions not supported in gfm.</li> <li>haddock (Haddock markup)</li> <li>html or html5 (HTML, i.e. HTML5/XHTML polyglot markup)</li> <li>html4 (XHTML 1.0 Transitional)</li> <li>icml (InDesign ICML)</li> <li>ipynb (Jupyter notebook)</li> <li>jats_archiving (JATS XML, Archiving and Interchange Tag Set)</li> <li>jats_articleauthoring (JATS XML, Article Authoring Tag Set)</li> <li>jats_publishing (JATS XML, Journal Publishing Tag Set)</li> <li>jats (alias for jats_archiving)</li> <li>jira (Jira/Confluence wiki markup)</li> <li>json (JSON version of native AST)</li> <li>latex (LaTeX)</li> <li>man (roff man)</li> <li>markdown (Pandoc’s Markdown)</li> <li>markdown_mmd (MultiMarkdown)</li> <li>markdown_phpextra (PHP Markdown Extra)</li> <li>markdown_strict (original unextended Markdown)</li> <li>markua (Markua)</li> <li>mediawiki (MediaWiki markup)</li> <li>ms (roff ms)</li> <li>muse (Muse)</li> <li>native (native Haskell)</li> <li>odt (OpenDocument text document)</li> <li>opml (OPML)</li> <li>opendocument (OpenDocument XML)</li> <li>org (Emacs Org mode)</li> <li>pdf (PDF)</li> <li>plain (plain text)</li> <li>pptx (PowerPoint slide show)</li> <li>rst (reStructuredText)</li> <li>rtf (Rich Text Format)</li> <li>texinfo (GNU Texinfo)</li> <li>textile (Textile)</li> <li>t2t (txt2tags)</li> <li>slideous (Slideous HTML and JavaScript slide show)</li> <li>slidy (Slidy HTML and JavaScript slide show)</li> <li>dzslides (DZSlides HTML5 + JavaScript slide show)</li> <li>revealjs (reveal.js HTML5 + JavaScript slide show)</li> <li>s5 (S5 HTML and JavaScript slide show)</li> <li>tei (TEI Simple)</li> <li>typst (typst)</li> <li>vimdoc (Vimdoc)</li> <li>xml (XML version of native AST)</li> <li>xwiki (XWiki markup)</li> <li>zimwiki (ZimWiki markup)</li> <li>the path of a custom Lua writer, see Custom readers and writers below</li>
</ul>
<p>Note that odt, docx, epub, and pdf output will not be directed to <i>stdout</i> unless forced with -o -.</p>
<p>Extensions can be individually enabled or disabled by appending +EXTENSION or -EXTENSION to the format name. See Extensions below, for a list of extensions and their names. See --list-output-formats and --list-extensions, below.</p> <dl> 
<dt>-o <i>FILE</i>, --output=<i>FILE</i></dt> 
<dd>Write output to <i>FILE</i> instead of <i>stdout</i>. If <i>FILE</i> is -, output will go to <i>stdout</i>, even if a non-textual format (docx, odt, epub2, epub3) is specified. If the output format is chunkedhtml and <i>FILE</i> has no extension, then instead of producing a .zip file pandoc will create a directory <i>FILE</i> and unpack the zip archive there (unless <i>FILE</i> already exists, in which case an error will be raised).</dd> 
<dt>--data-dir=<i>DIRECTORY</i></dt> 
<dd>Specify the user data directory to search for pandoc data files. If this option is not specified, the default user data directory will be used. On *nix and macOS systems this will be the pandoc subdirectory of the XDG data directory (by default, $HOME/.local/share, overridable by setting the XDG_DATA_HOME environment variable). If that directory does not exist and $HOME/.pandoc exists, it will be used (for backwards compatibility). On Windows the default user data directory is %APPDATA%\pandoc. You can find the default user data directory on your system by looking at the output of pandoc --version. Data files placed in this directory (for example, reference.odt, reference.docx, epub.css, templates) will override pandoc’s normal defaults. (Note that the user data directory is not created by pandoc, so you will need to create it yourself if you want to make use of it.)</dd> 
<dt>-d <i>FILE</i>, --defaults=<i>FILE</i></dt> 
<dd>Specify a set of default option settings. <i>FILE</i> is a YAML or JSON file whose fields correspond to command-line option settings. All options for document conversion, including input and output files, can be set using a defaults file. The file will be searched for first in the working directory, and then in the defaults subdirectory of the user data directory (see --data-dir). If <i>FILE</i> lacks an extension, pandoc will also try adding the .yaml extension if <i>FILE</i> is not found. See the section Defaults files for more information on the file format. Settings from the defaults file may be overridden or extended by subsequent options on the command line.</dd> 
<dt>--completion=<i>SHELL</i></dt> 
<dd>Generate a shell completion script for the given shell, one of bash, zsh, or fish. To enable completion with pandoc, evaluate the output of this command in your shell’s startup file. For example, for bash, add this to your .bashrc:</dd>
<dd> <pre>eval &quot;$(pandoc --completion=bash)&quot;
    </pre> </dd></dl>
<p>For zsh, you will need to create a directory to store zsh completions (e.g., ~/.local/share/zsh/site-functions) or use one of the existing directories listed by zsh --pathdirs. Create the pandoc completion script in that directory:</p>
<dl> 
 
<dd> <pre>pandoc --completion=zsh &gt; ~/.local/share/zsh/site-functions/_pandoc
    </pre> </dd>
</dl>
<p>Then add these lines to your .zshrc:</p>
<dl> 
 
<dd> <pre>fpath=(~/.local/share/zsh $fpath)
autoload -Uz compinit &amp;&amp; compinit
    </pre> </dd>
</dl> <dl> 
<dt>--bash-completion</dt> 
<dd><i>Deprecated.</i> <i>Use </i><i>--completion=bash</i><i> instead.</i></dd> 
<dt>--sandbox[=true|false]</dt> 
<dd>Run pandoc in a sandbox, limiting IO operations in readers and writers to reading the files specified on the command line. Note that this option does not limit IO operations by filters or in the production of PDF documents. But it does offer security against, for example, disclosure of files through the use of include directives. Anyone using pandoc on untrusted user input should use this option.</dd>
</dl> <p>Note: some readers and writers (e.g., docx) need access to data files. If these are stored on the file system, then pandoc will not be able to find them when run in --sandbox mode and will raise an error. For these applications, we recommend using a pandoc binary compiled with the embed_data_files option, which causes the data files to be baked into the binary instead of being stored on the file system.</p> <dl> 
<dt>--verbose</dt> 
<dd>Give verbose debugging output.</dd> 
<dt>--quiet</dt> 
<dd>Suppress warning messages.</dd> 
<dt>--fail-if-warnings[=true|false]</dt> 
<dd>Exit with error status if there are any warnings.</dd> 
<dt>--log=<i>FILE</i></dt> 
<dd>Write log messages in machine-readable JSON format to <i>FILE</i>. All messages above DEBUG level will be written, regardless of verbosity settings (--verbose, --quiet).</dd> 
<dt>--list-input-formats</dt> 
<dd>List supported input formats, one per line.</dd> 
<dt>--list-output-formats</dt> 
<dd>List supported output formats, one per line.</dd> 
<dt>--list-extensions[=<i>FORMAT</i>]</dt> 
<dd>List supported extensions for <i>FORMAT</i>, one per line, preceded by a + or - indicating whether it is enabled by default in <i>FORMAT</i>. If <i>FORMAT</i> is not specified, defaults for pandoc’s Markdown are given.</dd> 
<dt>--list-highlight-languages</dt> 
<dd>List supported languages for syntax highlighting, one per line.</dd> 
<dt>--list-highlight-styles</dt> 
<dd>List supported styles for syntax highlighting, one per line. See --syntax-highlighting.</dd> 
<dt>-v, --version</dt> 
<dd>Print version.</dd> 
<dt>-h, --help</dt> 
<dd>Show usage message.</dd>
</dl> <h3>Reader options</h3>
<dl> 
<dt>--shift-heading-level-by=<i>NUMBER</i></dt> 
<dd>Shift heading levels by a positive or negative integer. For example, with --shift-heading-level-by=-1, level 2 headings become level 1 headings, and level 3 headings become level 2 headings. Headings cannot have a level less than 1, so a heading that would be shifted below level 1 becomes a regular paragraph. Exception: with a shift of -N, a level-N heading at the beginning of the document replaces the metadata title. --shift-heading-level-by=-1 is a good choice when converting HTML or Markdown documents that use an initial level-1 heading for the document title and level-2+ headings for sections. --shift-heading-level-by=1 may be a good choice for converting Markdown documents that use level-1 headings for sections to HTML, since pandoc uses a level-1 heading to render the document title.</dd> 
<dt>--base-header-level=<i>NUMBER</i></dt> 
<dd><i>Deprecated.</i> <i>Use </i><i>--shift-heading-level-by</i><i>=X instead, where X = NUMBER</i> <i>- 1.</i> Specify the base level for headings (defaults to 1).</dd> 
<dt>--indented-code-classes=<i>CLASSES</i></dt> 
<dd>Specify classes to use for indented code blocks—for example, perl,numberLines or haskell. Multiple classes may be separated by spaces or commas.</dd> 
<dt>--default-image-extension=<i>EXTENSION</i></dt> 
<dd>Specify a default extension to use when image paths/URLs have no extension. This allows you to use the same source for formats that require different kinds of images. Currently this option only affects the Markdown and LaTeX readers.</dd> 
<dt>--file-scope[=true|false]</dt> 
<dd>Parse each file individually before combining for multifile documents. This will allow footnotes in different files with the same identifiers to work as expected. If this option is set, footnotes and links will not work across files. Reading binary files (docx, odt, epub) implies --file-scope.</dd>
</dl> <p>If two or more files are processed using --file-scope, prefixes based on the filenames will be added to identifiers in order to disambiguate them, and internal links will be adjusted accordingly. For example, a header with identifier foo in subdir/file1.txt will have its identifier changed to subdir__file1.txt__foo.</p> <dl> 
<dt>-F <i>PROGRAM</i>, --filter=<i>PROGRAM</i></dt> 
<dd>Specify an executable to be used as a filter transforming the pandoc AST after the input is parsed and before the output is written. The executable should read JSON from stdin and write JSON to stdout. The JSON must be formatted like pandoc’s own JSON input and output. The name of the output format will be passed to the filter as the first argument. Hence,</dd>
<dd> <pre>pandoc --filter ./caps.py -t latex
    </pre> </dd></dl>
<p>is equivalent to</p>
<dl> 
 
<dd> <pre>pandoc -t json | ./caps.py latex | pandoc -f json -t latex
    </pre> </dd>
</dl>
<p>The latter form may be useful for debugging filters.</p>
<p>Filters may be written in any language. Text.Pandoc.JSON exports toJSONFilter to facilitate writing filters in Haskell. Those who would prefer to write filters in python can use the module pandocfilters, installable from PyPI. There are also pandoc filter libraries in PHP, perl, and JavaScript/node.js.</p>
<p>In order of preference, pandoc will look for filters in</p>
<dl> 
<dt>1.</dt> 
<dd>a specified full or relative path (executable or non-executable),</dd> 
<dt>2.</dt> 
<dd>$DATADIR/filters (executable or non-executable) where $DATADIR is the user data directory (see --data-dir, above),</dd> 
<dt>3.</dt> 
<dd>$PATH (executable only).</dd>
</dl>
<p>Filters, Lua-filters, and citeproc processing are applied in the order specified on the command line.</p> <dl> 
<dt>-L <i>SCRIPT</i>, --lua-filter=<i>SCRIPT</i></dt> 
<dd>Transform the document in a similar fashion as JSON filters (see --filter), but use pandoc’s built-in Lua filtering system. The given Lua script is expected to return a list of Lua filters which will be applied in order. Each Lua filter must contain element-transforming functions indexed by the name of the AST element on which the filter function should be applied.</dd>
</dl> <p>The pandoc Lua module provides helper functions for element creation. It is always loaded into the script’s Lua environment.</p>
<p>See the Lua filters documentation for further details.</p>
<p>In order of preference, pandoc will look for Lua filters in</p>
<dl> 
<dt>1.</dt> 
<dd>a specified full or relative path,</dd> 
<dt>2.</dt> 
<dd>$DATADIR/filters where $DATADIR is the user data directory (see --data-dir, above).</dd>
</dl>
<p>Filters, Lua filters, and citeproc processing are applied in the order specified on the command line.</p> <dl> 
<dt>-M <i>KEY</i>[=<i>VAL</i>], --metadata=<i>KEY</i>[:<i>VAL</i>]</dt> 
<dd>Set the metadata field <i>KEY</i> to the value <i>VAL</i>. A value specified on the command line overrides a value specified in the document using YAML metadata blocks. Values will be parsed as YAML boolean or string values. If no value is specified, the value will be treated as Boolean true. Like --variable, --metadata causes template variables to be set. But unlike --variable, --metadata affects the metadata of the underlying document (which is accessible from filters and may be printed in some output formats) and metadata values will be escaped when inserted into the template.</dd> 
<dt>--metadata-file=<i>FILE</i></dt> 
<dd>Read metadata from the supplied YAML (or JSON) file. This option can be used with every input format, but string scalars in the metadata file will always be parsed as Markdown. (If the input format is Markdown or a Markdown variant, then the same variant will be used to parse the metadata file; if it is a non-Markdown format, pandoc’s default Markdown extensions will be used.) This option can be used repeatedly to include multiple metadata files; values in files specified later on the command line will be preferred over those specified in earlier files. Metadata values specified inside the document, or by using -M, overwrite values specified with this option. The file will be searched for first in the working directory, and then in the metadata subdirectory of the user data directory (see --data-dir).</dd> 
<dt>-p, --preserve-tabs[=true|false]</dt> 
<dd>Preserve tabs instead of converting them to spaces. (By default, pandoc converts tabs to spaces before parsing its input.) Note that this will only affect tabs in literal code spans and code blocks. Tabs in regular text are always treated as spaces.</dd> 
<dt>--tab-stop=<i>NUMBER</i></dt> 
<dd>Specify the number of spaces per tab (default is 4).</dd> 
<dt>--track-changes=accept|reject|all</dt> 
<dd>Specifies what to do with insertions, deletions, and comments produced by the MS Word “Track Changes” feature. accept (the default) processes all the insertions and deletions. reject ignores them. Both accept and reject ignore comments. all includes all insertions, deletions, and comments, wrapped in spans with insertion, deletion, comment-start, and comment-end classes, respectively. The author and time of change is included. all is useful for scripting: only accepting changes from a certain reviewer, say, or before a certain date. If a paragraph is inserted or deleted, track-changes=all produces a span with the class paragraph-insertion/paragraph-deletion before the affected paragraph break. This option only affects the docx reader.</dd> 
<dt>--extract-media=<i>DIR</i>|<i>FILE</i>.zip</dt> 
<dd>Extract images and other media contained in or linked from the source document to the path <i>DIR</i>, creating it if necessary, and adjust the images references in the document so they point to the extracted files. Media are downloaded, read from the file system, or extracted from a binary container (e.g. docx), as needed. The original file paths are used if they are relative paths not containing ... Otherwise filenames are constructed from the SHA1 hash of the contents.</dd>
</dl> <p>If the path given ends in .zip, then instead of creating a directory, pandoc will create a zip archive containing the media files.</p> <dl> 
<dt>--abbreviations=<i>FILE</i></dt> 
<dd>Specifies a custom abbreviations file, with abbreviations one to a line. If this option is not specified, pandoc will read the data file abbreviations from the user data directory or fall back on a system default. To see the system default, use pandoc --print-default-data-file=abbreviations. The only use pandoc makes of this list is in the Markdown reader. Strings found in this list will be followed by a nonbreaking space, and the period will not produce sentence-ending space in formats like LaTeX. The strings may not contain spaces.</dd> 
<dt>--typst-input=<i>KEY</i>[=<i>VAL</i>]</dt> 
<dd>Set a parameter value that will be made available to the typst parser in sys.inputs, like --input in the typst CLI. Either : or = may be used to separate <i>KEY</i> from <i>VAL</i>. Values containing spaces must be quoted.</dd> 
<dt>--trace[=true|false]</dt> 
<dd>Print diagnostic output tracing parser progress to stderr. This option is intended for use by developers in diagnosing performance issues.</dd>
</dl> <h3>General writer options</h3>
<dl> 
<dt>-s, --standalone</dt> 
<dd>Produce output with an appropriate header and footer (e.g. a standalone HTML, LaTeX, TEI, or RTF file, not a fragment). This option is set automatically for pdf, epub, epub3, fb2, docx, and odt output. For native output, this option causes metadata to be included; otherwise, metadata is suppressed.</dd> 
<dt>--template=<i>FILE</i>|<i>URL</i></dt> 
<dd>Use the specified file as a custom template for the generated document. Implies --standalone. See Templates, below, for a description of template syntax. If the template is not found, pandoc will search for it in the templates subdirectory of the user data directory (see --data-dir). If no extension is specified and an extensionless template is not found, pandoc will look for a template with an extension corresponding to the writer, so that --template=special looks for special.html for HTML output. If this option is not used, a default template appropriate for the output format will be used (see -D/--print-default-template).</dd> 
<dt>-V <i>KEY</i>[=<i>VAL</i>], --variable=<i>KEY</i>[=<i>VAL</i>]</dt> 
<dd>Set the template variable <i>KEY</i> to the string value <i>VAL</i> when rendering the document in standalone mode. Either : or = may be used to separate <i>KEY</i> from <i>VAL</i>. If no <i>VAL</i> is specified, the key will be given the value true. Structured values (lists, maps) cannot be assigned using this option, but they can be assigned in the variables section of a defaults file or using the --variable-json option. If the variable already has a <i>list</i> value, the value will be added to the list. If it already has another kind of value, it will be made into a list containing the previous and the new value. For example, -V author=Joe -V author=Sue makes author contain a list of strings: Joe and Sue.</dd> 
<dt>--variable-json=<i>KEY</i>[=<i>JSON</i>]</dt> 
<dd>Set the template variable <i>KEY</i> to the value specified by a JSON string (this may be a boolean, a string, a list, or a mapping; a number will be treated as a string). For example, --variable-json foo=false will give foo the boolean false value, while --variable-json foo='&quot;false&quot;' will give it the string value &quot;false&quot;. Either : or = may be used to separate <i>KEY</i> from <i>VAL</i>. If the variable already has a value, this value will be replaced.</dd> 
<dt>-D <i>FORMAT</i>, --print-default-template=<i>FORMAT</i></dt> 
<dd>Print the system default template for an output <i>FORMAT</i>. (See -t for a list of possible <i>FORMAT</i>s.) Templates in the user data directory are ignored. This option may be used with -o/--output to redirect output to a file, but -o/--output must come before --print-default-template on the command line.</dd>
</dl> <p>Note that some of the default templates use partials, for example styles.html. To print the partials, use --print-default-data-file: for example, --print-default-data-file=templates/styles.html.</p> <dl> 
<dt>--print-default-data-file=<i>FILE</i></dt> 
<dd>Print a system default data file. Files in the user data directory are ignored. This option may be used with -o/--output to redirect output to a file, but -o/--output must come before --print-default-data-file on the command line.</dd> 
<dt>--eol=crlf|lf|native</dt> 
<dd>Manually specify line endings: crlf (Windows), lf (macOS/Linux/UNIX), or native (line endings appropriate to the OS on which pandoc is being run). The default is native.</dd> 
<dt>--dpi=<i>NUMBER</i></dt> 
<dd>Specify the default dpi (dots per inch) value for conversion from pixels to inch/centimeters and vice versa. (Technically, the correct term would be ppi: pixels per inch.) The default is 96dpi. When images contain information about dpi internally, the encoded value is used instead of the default specified by this option.</dd> 
<dt>--wrap=auto|none|preserve</dt> 
<dd>Determine how text is wrapped in the output (the source code, not the rendered version). With auto (the default), pandoc will attempt to wrap lines to the column width specified by --columns (default 72). With none, pandoc will not wrap lines at all. With preserve, pandoc will attempt to preserve the wrapping from the source document (that is, where there are nonsemantic newlines in the source, there will be nonsemantic newlines in the output as well). In ipynb output, this option affects wrapping of the contents of Markdown cells.</dd> 
<dt>--columns=<i>NUMBER</i></dt> 
<dd>Specify length of lines in characters. This affects text wrapping in the generated source code (see --wrap). It also affects calculation of column widths for plain text tables (see Tables below).</dd> 
<dt>--toc[=true|false], --table-of-contents[=true|false]</dt> 
<dd>Include an automatically generated table of contents (or, in the case of latex, context, docx, odt, opendocument, rst, or ms, an instruction to create one) in the output document. This option has no effect unless -s/--standalone is used, and it has no effect on man, docbook4, docbook5, or jats output.</dd>
</dl> <p>Note that if you are producing a PDF via ms and using (the default) groff as a --pdf-engine, the table of contents will appear at the end of the document. If you would prefer it to be at the beginning of the document, before the title, you can use --pdf-engine=pdfroff.</p>
<p>Because the entries in a table of contents need heading identifiers to link to, this option forces the auto_identifiers extension on for the input format, even when it is off by default (as it is for typst).</p> <dl> 
<dt>--toc-depth=<i>NUMBER</i></dt> 
<dd>Specify the number of section levels to include in the table of contents. The default is 3 (which means that level-1, 2, and 3 headings will be listed in the contents).</dd> 
<dt>--lof[=true|false], --list-of-figures[=true|false]</dt> 
<dd>Include an automatically generated list of figures (or, in some formats, an instruction to create one) in the output document. This option has no effect unless -s/--standalone is used, and it only has an effect on latex, context, and docx output.</dd> 
<dt>--lot[=true|false], --list-of-tables[=true|false]</dt> 
<dd>Include an automatically generated list of tables (or, in some formats, an instruction to create one) in the output document. This option has no effect unless -s/--standalone is used, and it only has an effect on latex, context, and docx output.</dd> 
<dt>--strip-comments[=true|false]</dt> 
<dd>Strip out HTML comments in the Markdown or Textile source, rather than passing them on to Markdown, Textile or HTML output as raw HTML. This does not apply to HTML comments inside raw HTML blocks when the markdown_in_html_blocks extension is not set.</dd> 
<dt>--syntax-highlighting=default|none|idiomatic|<i>STYLE</i>|<i>FILE</i></dt> 
<dd>The method to use for code syntax highlighting. Setting a specific <i>STYLE</i> causes highlighting to be performed with the internal highlighting engine, using KDE syntax definitions and styles. The idiomatic method uses a format-specific highlighter if one is available, or the default style if the target format has no idiomatic highlighting method. Setting this option to none disables all syntax highlighting. The default method uses a format-specific default.</dd>
</dl> <p>The default for HTML, EPUB, Docx, Ms, Man, and LaTeX output is to use the internal highlighter with the default style; for Typst it is to use Typst’s own syntax highlighting system.</p>
<p>Style options are pygments (the default), kate, monochrome, breezeDark, espresso, zenburn, haddock, and tango. For more information on syntax highlighting in pandoc, see Syntax highlighting, below. See also --list-highlight-styles.</p>
<p>Instead of a <i>STYLE</i> name, a JSON file with extension .theme may be supplied. This will be parsed as a KDE syntax highlighting theme and (if valid) used as the highlighting style.</p>
<p>To generate the JSON version of an existing style, use --print-highlight-style.</p> <dl> 
<dt>--no-highlight</dt> 
<dd><i>Deprecated, use </i><i>--syntax-highlighting=none</i><i></i> <i>instead.</i></dd>
</dl> <p>Disables syntax highlighting for code blocks and inlines, even when a language attribute is given.</p> <dl> 
<dt>--highlight-style=<i>STYLE</i>|<i>FILE</i></dt> 
<dd><i>Deprecated, use</i> <i></i><i>--syntax-highlighting=</i><i></i>STYLE<i>|</i>FILE<i></i> <i>instead.</i></dd>
</dl> <p>Specifies the coloring style to be used in highlighted source code.</p> <dl> 
<dt>--print-highlight-style=<i>STYLE</i>|<i>FILE</i></dt> 
<dd>Prints a JSON version of a highlighting style, which can be modified, saved with a .theme extension, and used with --syntax-highlighting. This option may be used with -o/--output to redirect output to a file, but -o/--output must come before --print-highlight-style on the command line.</dd> 
<dt>--syntax-definition=<i>FILE</i></dt> 
<dd>Instructs pandoc to load a KDE XML syntax definition file, which will be used for syntax highlighting of appropriately marked code blocks. This can be used to add support for new languages or to use altered syntax definitions for existing languages. This option may be repeated to add multiple syntax definitions.</dd> 
<dt>-H <i>FILE</i>, --include-in-header=<i>FILE</i>|<i>URL</i></dt> 
<dd>Include contents of <i>FILE</i>, verbatim, at the end of the header. This can be used, for example, to include special CSS or JavaScript in HTML documents. This option can be used repeatedly to include multiple files in the header. They will be included in the order specified. Implies --standalone.</dd> 
<dt>-B <i>FILE</i>, --include-before-body=<i>FILE</i>|<i>URL</i></dt> 
<dd>Include contents of <i>FILE</i>, verbatim, at the beginning of the document body (e.g. after the &lt;body&gt; tag in HTML, or the \begin{document} command in LaTeX). This can be used to include navigation bars or banners in HTML documents. This option can be used repeatedly to include multiple files. They will be included in the order specified. Implies --standalone. Note that if the output format is odt, this file must be in OpenDocument XML format suitable for insertion into the body of the document, and if the output is docx, this file must be in appropriate OpenXML format.</dd> 
<dt>-A <i>FILE</i>, --include-after-body=<i>FILE</i>|<i>URL</i></dt> 
<dd>Include contents of <i>FILE</i>, verbatim, at the end of the document body (before the &lt;/body&gt; tag in HTML, or the \end{document} command in LaTeX). This option can be used repeatedly to include multiple files. They will be included in the order specified. Implies --standalone. Note that if the output format is odt, this file must be in OpenDocument XML format suitable for insertion into the body of the document, and if the output is docx, this file must be in appropriate OpenXML format.</dd> 
<dt>--resource-path=<i>SEARCHPATH</i></dt> 
<dd>List of paths to search for images and other resources. The paths should be separated by : on Linux, UNIX, and macOS systems, and by ; on Windows. If --resource-path is not specified, the default resource path is the working directory. Note that, if --resource-path is specified, the working directory must be explicitly listed or it will not be searched. For example: --resource-path=.:test will search the working directory and the test subdirectory, in that order. This option can be used repeatedly. Search path components that come later on the command line will be searched before those that come earlier, so --resource-path foo:bar --resource-path baz:bim is equivalent to --resource-path baz:bim:foo:bar. Note that this option only has an effect when pandoc itself needs to find an image (e.g., in producing a PDF or docx, or when --embed-resources is used.) It will not cause image paths to be rewritten in other cases (e.g., when pandoc is generating LaTeX or HTML).</dd> 
<dt>--request-header=<i>NAME</i>:<i>VAL</i></dt> 
<dd>Set the request header <i>NAME</i> to the value <i>VAL</i> when making HTTP requests (for example, when a URL is given on the command line, or when resources used in a document must be downloaded). If you’re behind a proxy, you also need to set the environment variable http_proxy to http://....</dd> 
<dt>--no-check-certificate[=true|false]</dt> 
<dd>Disable the certificate verification to allow access to unsecure HTTP resources (for example when the certificate is no longer valid or self signed).</dd>
</dl> <h3>Options affecting specific writers</h3>
<dl> 
<dt>--self-contained[=true|false]</dt> 
<dd><i>Deprecated synonym for</i> <i></i><i>--embed-resources --standalone</i><i>.</i></dd> 
<dt>--embed-resources[=true|false]</dt> 
<dd>Produce a standalone HTML file with no external dependencies, using data: URIs to incorporate the contents of linked scripts, stylesheets, images, and videos. The resulting file should be “self-contained,” in the sense that it needs no external files and no net access to be displayed properly by a browser. This option works only with HTML output formats, including html4, html5, html+lhs, html5+lhs, s5, slidy, slideous, dzslides, and revealjs. Scripts, images, and stylesheets at absolute URLs will be downloaded; those at relative URLs will be sought relative to the working directory (if the first source file is local) or relative to the base URL (if the first source file is remote). Elements with the attribute data-external=&quot;1&quot; will be left alone; the documents they link to will not be incorporated in the document. Limitation: resources that are loaded dynamically through JavaScript cannot be incorporated; as a result, fonts may be missing when --math-method=mathjax is used, and some advanced features (e.g. zoom or speaker notes) may not work in an offline “self-contained” reveal.js slide show.</dd>
</dl> <p>For SVG images, img tags with data: URIs are used, unless the image has the class inline-svg, in which case an inline SVG element is inserted. This approach is recommended when there are many occurrences of the same SVG in a document, as &lt;use&gt; elements will be used to reduce duplication.</p> <dl> 
<dt>--link-images[=true|false]</dt> 
<dd>Include links to images instead of embedding the images in ODT. (This option currently only affects ODT output.)</dd> 
<dt>--html-q-tags[=true|false]</dt> 
<dd>Use &lt;q&gt; tags for quotes in HTML. (This option only has an effect if the smart extension is enabled for the input format used.)</dd> 
<dt>--ascii[=true|false]</dt> 
<dd>Use only ASCII characters in output. Currently supported for XML and HTML formats (which use entities instead of UTF-8 when this option is selected), CommonMark, gfm, and Markdown (which use entities), roff man and ms (which use hexadecimal escapes), and to a limited degree LaTeX (which uses standard commands for accented characters when possible).</dd> 
<dt>--reference-links[=true|false]</dt> 
<dd>Use reference-style links, rather than inline links, in writing Markdown or reStructuredText. By default inline links are used. The placement of link references is affected by the --reference-location option.</dd> 
<dt>--reference-location=block|section|document</dt> 
<dd>Specify whether footnotes (and references, if reference-links is set) are placed at the end of the current (top-level) block, the current section, or the document. The default is document. Currently this option only affects the markdown, muse, html, epub, slidy, s5, slideous, dzslides, and revealjs writers. In slide formats, specifying --reference-location=section will cause notes to be rendered at the bottom of a slide.</dd> 
<dt>--figure-caption-position=above|below</dt> 
<dd>Specify whether figure captions go above or below figures (default is below). This option only affects HTML, LaTeX, Docx, ODT, and Typst output.</dd> 
<dt>--table-caption-position=above|below</dt> 
<dd>Specify whether table captions go above or below tables (default is above). This option only affects HTML, LaTeX, Docx, ODT, and Typst output.</dd> 
<dt>--markdown-headings=setext|atx</dt> 
<dd>Specify whether to use ATX-style (#-prefixed) or Setext-style (underlined) headings for level 1 and 2 headings in Markdown output. (The default is atx.) ATX-style headings are always used for levels 3+. This option also affects Markdown cells in ipynb output.</dd> 
<dt>--list-tables[=true|false]</dt> 
<dd>Render tables as list tables in RST output.</dd> 
<dt>--top-level-division=default|section|chapter|part</dt> 
<dd>Treat top-level headings as the given division type in LaTeX, ConTeXt, DocBook, and TEI output. The hierarchy order is part, chapter, then section; all headings are shifted such that the top-level heading becomes the specified type. The default behavior is to determine the best division type via heuristics: unless other conditions apply, section is chosen. When the documentclass variable is set to report, book, or memoir (unless the article option is specified), chapter is implied as the setting for this option. If beamer is the output format, specifying either chapter or part will cause top-level headings to become \part{..}, while second-level headings remain as their default type.</dd>
</dl> <p>In Docx output, this option adds section breaks before first-level headings if chapter is selected, and before first- and second-level headings if part is selected. Footnote numbers will restart with each section break unless the reference doc modifies this.</p> <dl> 
<dt>-N, --number-sections=[true|false]</dt> 
<dd>Number section headings in LaTeX, ConTeXt, HTML, Docx, ms, or EPUB output. By default, sections are not numbered. Sections with class unnumbered will never be numbered, even if --number-sections is specified.</dd> 
<dt>--number-offset=<i>NUMBER</i>[,<i>NUMBER</i>,<i>...</i>]</dt> 
<dd>Offsets for section heading numbers. The first number is added to the section number for level-1 headings, the second for level-2 headings, and so on. So, for example, if you want the first level-1 heading in your document to be numbered “6” instead of “1”, specify --number-offset=5. If your document starts with a level-2 heading which you want to be numbered “1.5”, specify --number-offset=1,4. --number-offset only directly affects the number of the first section heading in a document; subsequent numbers increment in the normal way. Implies --number-sections. Currently this feature only affects HTML and Docx output.</dd> 
<dt>--listings[=true|false]</dt> 
<dd>*Deprecated, use --syntax-highlighting=idiomatic or --syntax-highlighting=default instead.</dd>
</dl> <p>Use the listings package for LaTeX code blocks. The package does not support multi-byte encoding for source code. To handle UTF-8 you would need to use a custom template. This issue is fully documented here: Encoding issue with the listings package.</p> <dl> 
<dt>-i, --incremental[=true|false]</dt> 
<dd>Make list items in slide shows display incrementally (one by one). The default is for lists to be displayed all at once.</dd> 
<dt>--slide-level=<i>NUMBER</i></dt> 
<dd>Specifies that headings with the specified level create slides (for beamer, revealjs, pptx, s5, slidy, slideous, dzslides). Headings above this level in the hierarchy are used to divide the slide show into sections; headings below this level create subheads within a slide. Valid values are 0-6. If a slide level of 0 is specified, slides will not be split automatically on headings, and horizontal rules must be used to indicate slide boundaries. If a slide level is not specified explicitly, the slide level will be set automatically based on the contents of the document; see Structuring the slide show.</dd> 
<dt>--section-divs[=true|false]</dt> 
<dd>Wrap sections in &lt;section&gt; tags (or &lt;div&gt; tags for html4), and attach identifiers to the enclosing &lt;section&gt; (or &lt;div&gt;) rather than the heading itself (see Heading identifiers, below). This option only affects HTML output (and does not affect HTML slide formats).</dd> 
<dt>--email-obfuscation=none|javascript|references</dt> 
<dd>Specify a method for obfuscating mailto: links in HTML documents. none leaves mailto: links as they are. javascript obfuscates them using JavaScript. references obfuscates them by printing their letters as decimal or hexadecimal character references. The default is none.</dd> 
<dt>--id-prefix=<i>STRING</i></dt> 
<dd>Specify a prefix to be added to all identifiers and internal links in HTML and DocBook output, and to footnote numbers in Markdown and Haddock output. This is useful for preventing duplicate identifiers when generating fragments to be included in other pages.</dd> 
<dt>-T <i>STRING</i>, --title-prefix=<i>STRING</i></dt> 
<dd>Specify <i>STRING</i> as a prefix at the beginning of the title that appears in the HTML header (but not in the title as it appears at the beginning of the HTML body). Implies --standalone.</dd> 
<dt>-c <i>URL</i>, --css=<i>URL</i></dt> 
<dd>Link to a CSS style sheet. This option can be used repeatedly to include multiple files. They will be included in the order specified. This option only affects HTML (including HTML slide shows) and EPUB output. It should be used together with -s/--standalone, because the link to the stylesheet goes in the document header.</dd>
</dl> <p>A stylesheet is required for generating EPUB. If none is provided using this option (or the css or stylesheet metadata fields), pandoc will look for a file epub.css in the user data directory (see --data-dir). If it is not found there, sensible defaults will be used.</p> <dl> 
<dt>--reference-doc=<i>FILE</i>|<i>URL</i></dt> 
<dd>Use the specified file as a style reference in producing a docx or ODT file.</dd>
</dl> <dl> 
<dt>Docx</dt> 
<dd>For best results, the reference docx should be a modified version of a docx file produced using pandoc. The contents of the reference docx are ignored, but its stylesheets and document properties (including margins, page size, header, and footer) are used in the new docx. If no reference docx is specified on the command line, pandoc will look for a file reference.docx in the user data directory (see --data-dir). If this is not found either, sensible defaults will be used.</dd>
</dl> <p>To produce a custom reference.docx, first get a copy of the default reference.docx: pandoc -o custom-reference.docx --print-default-data-file reference.docx. Then open custom-reference.docx in Word or LibreOffice, modify the styles as you wish, and save the file. For best results, do not make changes to this file other than modifying the styles used by pandoc:</p>
<p>Paragraph styles:</p>
<ul> <li>Normal</li> <li>Body Text</li> <li>First Paragraph</li> <li>Compact</li> <li>Title</li> <li>Subtitle</li> <li>Author</li> <li>Date</li> <li>Abstract</li> <li>AbstractTitle</li> <li>Bibliography</li> <li>Heading 1</li> <li>Heading 2</li> <li>Heading 3</li> <li>Heading 4</li> <li>Heading 5</li> <li>Heading 6</li> <li>Heading 7</li> <li>Heading 8</li> <li>Heading 9</li> <li>Block Text [for block quotes]</li> <li>Footnote Block Text [for block quotes in footnotes]</li> <li>Source Code</li> <li>Footnote Text</li> <li>Definition Term</li> <li>Definition</li> <li>Caption</li> <li>Table Caption</li> <li>Image Caption</li> <li>Figure</li> <li>Captioned Figure</li> <li>TOC Heading</li>
</ul>
<p>Character styles:</p>
<ul> <li>Default Paragraph Font</li> <li>Verbatim Char</li> <li>Footnote Reference</li> <li>Hyperlink</li> <li>Section Number</li>
</ul>
<p>Table style:</p>
<dl> 
<dt>•</dt> 
<dd>Table</dd>
</dl> <dl> 
<dt>ODT</dt> 
<dd>For best results, the reference ODT should be a modified version of an ODT produced using pandoc. The contents of the reference ODT are ignored, but its stylesheets are used in the new ODT. If no reference ODT is specified on the command line, pandoc will look for a file reference.odt in the user data directory (see --data-dir). If this is not found either, sensible defaults will be used.</dd>
</dl> <p>To produce a custom reference.odt, first get a copy of the default reference.odt: pandoc -o custom-reference.odt --print-default-data-file reference.odt. Then open custom-reference.odt in LibreOffice, modify the styles as you wish, and save the file.</p> <dl> 
<dt>PowerPoint</dt> 
<dd>Templates included with Microsoft PowerPoint 2013 (either with .pptx or .potx extension) are known to work, as are most templates derived from these.</dd>
</dl> <p>The specific requirement is that the template should contain layouts with the following names (as seen within PowerPoint):</p>
<ul> <li>Title Slide</li> <li>Title and Content</li> <li>Section Header</li> <li>Two Content</li> <li>Comparison</li> <li>Content with Caption</li> <li>Blank</li>
</ul>
<p>For each name, the first layout found with that name will be used. If no layout is found with one of the names, pandoc will output a warning and use the layout with that name from the default reference doc instead. (How these layouts are used is described in PowerPoint layout choice.)</p>
<p>All templates included with a recent version of MS PowerPoint will fit these criteria. (You can click on Layout under the Home menu to check.)</p>
<p>You can also modify the default reference.pptx: first run pandoc -o custom-reference.pptx --print-default-data-file reference.pptx, and then modify custom-reference.pptx in MS PowerPoint (pandoc will use the layouts with the names listed above).</p> <dl> 
<dt>--split-level=<i>NUMBER</i></dt> 
<dd>Specify the heading level at which to split an EPUB or chunked HTML document into separate files. The default is to split into chapters at level-1 headings. In the case of EPUB, this option only affects the internal composition of the EPUB, not the way chapters and sections are displayed to users. Some readers may be slow if the chapter files are too large, so for large documents with few level-1 headings, one might want to use a chapter level of 2 or 3. For chunked HTML, this option determines how much content goes in each “chunk.”</dd> 
<dt>--chunk-template=<i>PATHTEMPLATE</i></dt> 
<dd>Specify a template for the filenames in a chunkedhtml document. In the template, %n will be replaced by the chunk number (padded with leading 0s to 3 digits), %s with the section number of the chunk, %h with the heading text (with formatting removed), %i with the section identifier. For example, section-%s-%i.html might be resolved to section-1.1-introduction.html. The characters / and \ are not allowed in chunk templates and will be ignored. The default is %s-%i.html.</dd> 
<dt>--epub-chapter-level=<i>NUMBER</i></dt> 
<dd><i>Deprecated synonym for </i><i>--split-level</i><i>.</i></dd> 
<dt>--epub-cover-image=<i>FILE</i></dt> 
<dd>Use the specified image as the EPUB cover. It is recommended that the image be less than 1000px in width and height. Note that in a Markdown source document you can also specify cover-image in a YAML metadata block (see EPUB Metadata, below).</dd> 
<dt>--epub-title-page=true|false</dt> 
<dd>Determines whether a the title page is included in the EPUB (default is true).</dd> 
<dt>--epub-metadata=<i>FILE</i></dt> 
<dd>Look in the specified XML file for metadata for the EPUB. The file should contain a series of Dublin Core elements. For example:</dd>
<dd> <pre> &lt;dc:rights&gt;Creative Commons&lt;/dc:rights&gt;
 &lt;dc:language&gt;es-AR&lt;/dc:language&gt;
    </pre> </dd></dl>
<p>By default, pandoc will include the following metadata elements: &lt;dc:title&gt; (from the document title), &lt;dc:creator&gt; (from the document authors), &lt;dc:date&gt; (from the document date, which should be in ISO 8601 format), &lt;dc:language&gt; (from the lang variable, or, if is not set, the locale), and &lt;dc:identifier id=&quot;BookId&quot;&gt; (a randomly generated UUID). Any of these may be overridden by elements in the metadata file.</p>
<p>Note: if the source document is Markdown, a YAML metadata block in the document can be used instead. See below under EPUB Metadata.</p> <dl> 
<dt>--epub-embed-font=<i>FILE</i></dt> 
<dd>Embed the specified font in the EPUB. This option can be repeated to embed multiple fonts. Wildcards can also be used: for example, DejaVuSans-*.ttf. However, if you use wildcards on the command line, be sure to escape them or put the whole filename in single quotes, to prevent them from being interpreted by the shell. To use the embedded fonts, you will need to add declarations like the following to your CSS (see --css):</dd>
<dd> <pre>@font-face {
   font-family: DejaVuSans;
   font-style: normal;
   font-weight: normal;
   src:url(&quot;../fonts/DejaVuSans-Regular.ttf&quot;);
}
@font-face {
   font-family: DejaVuSans;
   font-style: normal;
   font-weight: bold;
   src:url(&quot;../fonts/DejaVuSans-Bold.ttf&quot;);
}
@font-face {
   font-family: DejaVuSans;
   font-style: italic;
   font-weight: normal;
   src:url(&quot;../fonts/DejaVuSans-Oblique.ttf&quot;);
}
@font-face {
   font-family: DejaVuSans;
   font-style: italic;
   font-weight: bold;
   src:url(&quot;../fonts/DejaVuSans-BoldOblique.ttf&quot;);
}
body { font-family: &quot;DejaVuSans&quot;; }
    </pre> </dd></dl> <dl> 
<dt>--epub-subdirectory=<i>DIRNAME</i></dt> 
<dd>Specify the subdirectory in the OCF container that is to hold the EPUB-specific contents. The default is EPUB. To put the EPUB contents in the top level, use an empty string.</dd> 
<dt>--ipynb-output=all|none|best</dt> 
<dd>Determines how ipynb output cells are treated. all means that all of the data formats included in the original are preserved. none means that the contents of data cells are omitted. best causes pandoc to try to pick the richest data block in each output cell that is compatible with the output format. The default is best.</dd> 
<dt>--pdf-engine=<i>PROGRAM</i></dt> 
<dd>Use the specified engine when producing PDF output. Valid values are pdflatex, lualatex, xelatex, latexmk, tectonic, wkhtmltopdf, weasyprint, pagedjs-cli, prince, context, groff, pdfroff, and typst. If the engine is not in your PATH, the full path of the engine may be specified here. If this option is not specified, pandoc uses the following defaults depending on the output format specified using -t/--to:</dd>
</dl> <ul> <li>-t latex or none: pdflatex (other options: xelatex, lualatex, tectonic, latexmk)</li> <li>-t context: context</li> <li>-t html: weasyprint (other options: prince, wkhtmltopdf, pagedjs-cli; see print-css.rocks for a good introduction to PDF generation from HTML/CSS)</li> <li>-t ms: groff</li> <li>-t typst: typst</li>
</ul>
<p>This option is normally intended to be used when a PDF file is specified as -o/--output. However, it may still have an effect when other output formats are requested. For example, ms output will include .pdfhref macros only if a --pdf-engine is selected, and the macros will be differently encoded depending on whether groff or pdfroff is specified.</p> <dl> 
<dt>--pdf-engine-opt=<i>STRING</i></dt> 
<dd>Use the given string as a command-line argument to the pdf-engine. For example, to use a persistent directory foo for latexmk’s auxiliary files, use --pdf-engine-opt=-outdir=foo. Note that no check for duplicate options is done.</dd>
</dl> <h3>Citation rendering</h3>
<dl> 
<dt>-C, --citeproc</dt> 
<dd>Process the citations in the file, replacing them with rendered citations and adding a bibliography. Citation processing will not take place unless bibliographic data is supplied, either through an external file specified using the --bibliography option or the bibliography field in metadata, or via a references section in metadata containing a list of citations in CSL YAML format with Markdown formatting. The style is controlled by a CSL stylesheet specified using the --csl option or the csl field in metadata. (If no stylesheet is specified, the chicago-author-date style will be used by default.) The citation processing transformation may be applied before or after filters or Lua filters (see --filter, --lua-filter): these transformations are applied in the order they appear on the command line. For more information, see the section on Citations.</dd>
</dl> <p>Note: if this option is specified, the citations extension will be disabled automatically in the writer, to ensure that the citeproc-generated citations will be rendered instead of the format’s own citation syntax.</p> <dl> 
<dt>--bibliography=<i>FILE</i></dt> 
<dd>Set the bibliography field in the document’s metadata to <i>FILE</i>, overriding any value set in the metadata. If you supply this argument multiple times, each <i>FILE</i> will be added to bibliography. If <i>FILE</i> is a URL, it will be fetched via HTTP. If <i>FILE</i> is not found relative to the working directory, it will be sought in the resource path (see --resource-path).</dd> 
<dt>--csl=<i>FILE</i></dt> 
<dd>Set the csl field in the document’s metadata to <i>FILE</i>, overriding any value set in the metadata. (This is equivalent to --metadata csl=FILE.) If <i>FILE</i> is a URL, it will be fetched via HTTP. If <i>FILE</i> is not found relative to the working directory, it will be sought in the resource path (see --resource-path) and finally in the csl subdirectory of the pandoc user data directory.</dd> 
<dt>--citation-abbreviations=<i>FILE</i></dt> 
<dd>Set the citation-abbreviations field in the document’s metadata to <i>FILE</i>, overriding any value set in the metadata. (This is equivalent to --metadata citation-abbreviations=FILE.) If <i>FILE</i> is a URL, it will be fetched via HTTP. If <i>FILE</i> is not found relative to the working directory, it will be sought in the resource path (see --resource-path) and finally in the csl subdirectory of the pandoc user data directory.</dd> 
<dt>--natbib</dt> 
<dd>Use natbib for citations in LaTeX output. This option is not for use with the --citeproc option or with PDF output. It is intended for use in producing a LaTeX file that can be processed with bibtex.</dd> 
<dt>--biblatex</dt> 
<dd>Use biblatex for citations in LaTeX output. This option is not for use with the --citeproc option or with PDF output. It is intended for use in producing a LaTeX file that can be processed with bibtex or biber.</dd>
</dl> <h3>Math rendering</h3>
<dl> 
<dt>--math-method=<i>METHOD</i>[:<i>URL</i>]</dt> 
<dd>Specify the method used to display TeX math. The following methods are possible (some take an optional URL, separated from the method name by a colon). The default value is mathml.</dd>
</dl> <dl> 
<dt>plain</dt> 
<dd>Render math using Unicode characters, to the extent possible. When this is not possible, fall back to plain TeX.</dd> 
<dt>mathjax[:<i>URL</i>]</dt> 
<dd>Render math using MathJaX. TeX math will be put between \(...\) (for inline math) or \[...\] (for display math) and wrapped in &lt;span&gt; tags with class math. Then the MathJax JavaScript will render it. The <i>URL</i> should point to the MathJax.js load script. If a <i>URL</i> is not provided, a link to the Cloudflare CDN will be inserted. This method works in HTML and HTML-derived formats.</dd> 
<dt>mathml</dt> 
<dd>Convert TeX math to MathML. MathML is supported natively by the main web browsers and most e-book readers. This option works in HTML and XML formats.</dd> 
<dt>webtex[:<i>URL</i>]</dt> 
<dd>Convert TeX formulas to &lt;img&gt; tags that link to an external script that converts formulas to images. The formula will be URL-encoded and concatenated with the URL provided. For SVG images you can for example use --math-method=webtex:https://latex.codecogs.com/svg.latex?. If no URL is specified, the CodeCogs URL generating PNGs will be used (https://latex.codecogs.com/png.latex?). Note: this method works not just in HTML but in Markdown, which is useful if you’re targeting a version of Markdown without native math support.</dd> 
<dt>katex[:<i>URL</i>]</dt> 
<dd>Use KaTeX to display embedded TeX math in HTML output. The <i>URL</i> is the base URL for the KaTeX library. That directory should contain a katex.min.js and a katex.min.css file. If a <i>URL</i> is not provided, a link to the KaTeX CDN will be inserted. This method works in HTML and HTML-derived formats.</dd> 
<dt>gladtex</dt> 
<dd>Enclose TeX math in &lt;eq&gt; tags in HTML output. The resulting HTML can then be processed by GladTeX to produce SVG images of the typeset formulas and an HTML file with these images embedded.</dd>
<dd> <pre>pandoc -s --math-method=gladtex input.md -o myfile.htex
gladtex -d image_dir myfile.htex
# produces myfile.html and images in image_dir
    </pre> </dd></dl> <dl> 
<dt>--mathjax[=<i>URL</i>]</dt> 
<dd><i>Deprecated.</i> <i>Use </i><i>--math-method=mathjax</i><i>[</i><i>:</i><i></i>URL<i>]</i> <i>instead.</i></dd> 
<dt>--mathml</dt> 
<dd><i>Deprecated.</i> <i>Use </i><i>--math-method=mathml</i><i> instead.</i></dd> 
<dt>--webtex[=<i>URL</i>]</dt> 
<dd><i>Deprecated.</i> <i>Use </i><i>--math-method=webtex</i><i>[</i><i>:</i><i></i>URL<i>]</i> <i>instead.</i></dd> 
<dt>--katex[=<i>URL</i>]</dt> 
<dd><i>Deprecated.</i> <i>Use </i><i>--math-method=katex</i><i>[</i><i>:</i><i></i>URL<i>]</i> <i>instead.</i></dd> 
<dt>--gladtex</dt> 
<dd><i>Deprecated.</i> <i>Use </i><i>--math-method=gladtex</i><i> instead.</i></dd>
</dl> <h3>Options for wrapper scripts</h3>
<dl> 
<dt>--dump-args[=true|false]</dt> 
<dd>Print information about command-line arguments to <i>stdout</i>, then exit. This option is intended primarily for use in wrapper scripts. The first line of output contains the name of the output file specified with the -o option, or - (for <i>stdout</i>) if no output file was specified. The remaining lines contain the command-line arguments, one per line, in the order they appear. These do not include regular pandoc options and their arguments, but do include any options appearing after a -- separator at the end of the line.</dd> 
<dt>--ignore-args[=true|false]</dt> 
<dd>Ignore command-line arguments (for use in wrapper scripts). Regular pandoc options are not ignored. Thus, for example,</dd>
<dd> <pre>pandoc --ignore-args -o foo.html -s foo.txt -- -e latin1
    </pre> </dd></dl>
<p>is equivalent to</p>
<dl> 
 
<dd> <pre>pandoc -o foo.html -s
    </pre> </dd>
</dl> <h2>EXIT CODES</h2>
<p>If pandoc completes successfully, it will return exit code 0. Nonzero exit codes have the following meanings:</p> <dl> 
 
<dd> <pre>    Code Error
  ------ -------------------------------------
       1 PandocIOError
       3 PandocFailOnWarningError
       4 PandocAppError
       5 PandocTemplateError
       6 PandocOptionError
      21 PandocUnknownReaderError
      22 PandocUnknownWriterError
      23 PandocUnsupportedExtensionError
      24 PandocCiteprocError
      25 PandocBibliographyError
      31 PandocEpubSubdirectoryError
      43 PandocPDFError
      44 PandocXMLError
      47 PandocPDFProgramNotFoundError
      61 PandocHttpError
      62 PandocShouldNeverHappenError
      63 PandocSomeError
      64 PandocParseError
      66 PandocMakePDFError
      67 PandocSyntaxMapError
      83 PandocFilterError
      84 PandocLuaError
      89 PandocNoScriptingEngine
      91 PandocMacroLoop
      92 PandocUTF8DecodingError
      93 PandocIpynbDecodingError
      94 PandocUnsupportedCharsetError
      95 PandocInputNotTextError
      97 PandocCouldNotFindDataFileError
      98 PandocCouldNotFindMetadataFileError
      99 PandocResourceNotFound
    </pre> </dd>
</dl> <h2>DEFAULTS FILES</h2>
<p>The --defaults option may be used to specify a package of options, in the form of a YAML or JSON file. Examples in this section will be given in YAML, but the equivalent forms in JSON will also work.</p>
<p>Fields that are omitted will just have their regular default values. So a defaults file can be as simple as one line:</p>
<dl> 
 
<dd> <pre>verbosity<b>:</b> INFO
    </pre> </dd>
</dl>
<p>or in JSON:</p>
<dl> 
 
<dd> <pre>{ &quot;verbosity&quot;: &quot;INFO&quot; }
    </pre> </dd>
</dl>
<p>In fields that expect a file path (or list of file paths), the following syntax may be used to interpolate environment variables:</p>
<dl> 
 
<dd> <pre>csl<b>:</b>  ${HOME}/mycsldir/special.csl
    </pre> </dd>
</dl>
<p>${USERDATA} may also be used; this will always resolve to the user data directory that is current when the defaults file is parsed, regardless of the setting of the environment variable USERDATA.</p>
<p>${.} will resolve to the directory containing the defaults file itself. This allows you to refer to resources contained in that directory:</p>
<dl> 
 
<dd> <pre>epub-cover-image<b>:</b> ${.}/cover.jpg
epub-metadata<b>:</b> ${.}/meta.xml
resource-path<b>:</b>
<b>-</b> .<i>             # the working directory from which pandoc is run</i>
<b>-</b> ${.}/images<i>   # the images subdirectory of the directory</i>
<i>                # containing this defaults file</i>
    </pre> </dd>
</dl>
<p>This environment variable interpolation syntax <i>only</i> works in fields that expect file paths.</p>
<p>Defaults files can be placed in the defaults subdirectory of the user data directory and used from any directory. For example, one could create a file specifying defaults for writing letters, save it as letter.yaml in the defaults subdirectory of the user data directory, and then invoke these defaults from any directory using pandoc --defaults letter or pandoc -dletter.</p>
<p>When multiple defaults are used, their contents will be combined.</p>
<p>Note that, where command-line arguments may be repeated (--metadata-file, --css, --include-in-header, --include-before-body, --include-after-body, --variable, --metadata, --syntax-definition), the values specified on the command line will combine with values specified in the defaults file, rather than replacing them.</p>
<p>The following tables show the mapping between the command line and defaults file entries.</p> <dl> 
 
<dd> <pre> command line                      defaults file                     
 --------------------------------- ----------------------------------
 foo.md                            input-file: foo.md            
 foo.md bar.md                     input-files:                  
                                     - foo.md                    
                                     - bar.md                    
    </pre> </dd>
</dl> <p>The value of input-files may be left empty to indicate input from stdin, and it can be an empty sequence [] for no input.</p> <h3>General options</h3> <dl> 
 
<dd> <pre> command line                        defaults file                         
 ----------------------------------- --------------------------------------
 --from markdown+emoji               from: markdown+emoji              
                                                                       
                                     reader: markdown+emoji            
 --to markdown+hard_line_breaks      to: markdown+hard_line_breaks     
                                                                       
                                     writer: markdown+hard_line_breaks 
 --output foo.pdf                    output-file: foo.pdf              
 --output -                          output-file:                      
 --data-dir dir                      data-dir: dir                     
 --defaults file                     defaults:                         
                                     - file                            
 --verbose                           verbosity: INFO                   
 --quiet                             verbosity: ERROR                  
 --fail-if-warnings                  fail-if-warnings: true            
 --sandbox                           sandbox: true                     
 --log=FILE                          log-file: FILE                    
    </pre> </dd>
</dl> <p>Options specified in a defaults file itself always have priority over those in another file included with a defaults: entry.</p>
<p>verbosity can have the values ERROR, WARNING, or INFO.</p> <h3>Reader options</h3> <dl> 
 
<dd> <pre> command line                          defaults file                       
 ------------------------------------- ------------------------------------
 --shift-heading-level-by -1           shift-heading-level-by: -1      
 --indented-code-classes python        indented-code-classes:          
                                         - python                      
 --default-image-extension &quot;.jpg&quot;      default-image-extension: '.jpg' 
 --file-scope                          file-scope: true                
 --citeproc \                          filters:                        
  --lua-filter count-words.lua \         - citeproc                    
  --filter special.lua                   - count-words.lua             
                                         - type: json                  
                                           path: special.lua           
 --metadata key=value \                metadata:                       
  --metadata key2                        key: value                    
                                         key2: true                    
 --metadata-file meta.yaml             metadata-files:                 
                                         - meta.yaml                   
                                                                       
                                       metadata-file: meta.yaml        
 --preserve-tabs                       preserve-tabs: true             
 --tab-stop 8                          tab-stop: 8                     
 --track-changes accept                track-changes: accept           
 --extract-media dir                   extract-media: dir              
 --abbreviations abbrevs.txt           abbreviations: abbrevs.txt      
 --typst-input foo=bar                 typst-inputs:                   
                                         foo: bar                      
 --trace                               trace: true                     
    </pre> </dd>
</dl> <p>Metadata values specified in a defaults file are parsed as literal string text, not Markdown.</p>
<p>Filters will be assumed to be Lua filters if they have the .lua extension, and JSON filters otherwise. But the filter type can also be specified explicitly, as shown. Filters are run in the order specified. To include the built-in citeproc filter, use either citeproc or {type: citeproc}.</p> <h3>General writer options</h3> <dl> 
 
<dd> <pre> command line                        defaults file                         
 ----------------------------------- --------------------------------------
 --standalone                        standalone: true                  
 --template letter                   template: letter                  
 --variable key=val \                variables:                        
   --variable key2                     key: val                        
                                       key2: true                      
 --eol nl                            eol: nl                           
 --dpi 300                           dpi: 300                          
 --wrap preserve                     wrap: &quot;preserve&quot;                  
 --columns 72                        columns: 72                       
 --table-of-contents                 table-of-contents: true           
 --toc                               toc: true                         
 --toc-depth 3                       toc-depth: 3                      
 --strip-comments                    strip-comments: true              
 --no-highlight                      syntax-highlighting: 'none'       
 --syntax-highlighting kate          syntax-highlighting: kate         
 --syntax-definition mylang.xml      syntax-definitions:               
                                       - mylang.xml                    
                                                                       
                                     syntax-definition: mylang.xml     
 --include-in-header inc.tex         include-in-header:                
                                       - inc.tex                       
 --include-before-body inc.tex       include-before-body:              
                                       - inc.tex                       
 --include-after-body inc.tex        include-after-body:               
                                       - inc.tex                       
 --resource-path .:foo               resource-path: ['.','foo']        
 --request-header foo:bar            request-headers:                  
                                       - [&quot;User-Agent&quot;, &quot;Mozilla/5.0&quot;] 
 --no-check-certificate              no-check-certificate: true        
    </pre> </dd>
</dl> <h3>Options affecting specific writers</h3> <dl> 
 
<dd> <pre> command line                          defaults file                       
 ------------------------------------- ------------------------------------
 --self-contained                      self-contained: true            
 --link-images                         link-images: true               
 --html-q-tags                         html-q-tags: true               
 --ascii                               ascii: true                     
 --reference-links                     reference-links: true           
 --reference-location block            reference-location: block       
 --figure-caption-position=above       figure-caption-position: above  
 --table-caption-position=below        table-caption-position: below   
 --markdown-headings atx               markdown-headings: atx          
 --list-tables                         list-tables: true               
 --top-level-division chapter          top-level-division: chapter     
 --number-sections                     number-sections: true           
 --number-offset=1,4                   number-offset: \[1,4\]          
 --listings                            listings: true                  
 --list-of-figures                     list-of-figures: true           
 --lof                                 lof: true                       
 --list-of-tables                      list-of-tables: true            
 --lot                                 lot: true                       
 --incremental                         incremental: true               
 --slide-level 2                       slide-level: 2                  
 --section-divs                        section-divs: true              
 --email-obfuscation references        email-obfuscation: references   
 --id-prefix ch1                       identifier-prefix: ch1          
 --title-prefix MySite                 title-prefix: MySite            
 --css styles/screen.css  \            css:                            
   --css styles/special.css              - styles/screen.css           
                                         - styles/special.css          
 --reference-doc my.docx               reference-doc: my.docx          
 --epub-cover-image cover.jpg          epub-cover-image: cover.jpg     
 --epub-title-page=false               epub-title-page: false          
 --epub-metadata meta.xml              epub-metadata: meta.xml         
 --epub-embed-font special.otf \       epub-fonts:                     
   --epub-embed-font headline.otf        - special.otf                 
                                         - headline.otf                
 --split-level 2                       split-level: 2                  
 --chunk-template=&quot;%i.html&quot;            chunk-template: &quot;%i.html&quot;       
 --epub-subdirectory=&quot;&quot;                epub-subdirectory: ''           
 --ipynb-output best                   ipynb-output: best              
 --pdf-engine xelatex                  pdf-engine: xelatex             
 --pdf-engine-opt=--shell-escape       pdf-engine-opts:                
                                         - '-shell-escape'             
                                                                       
                                       pdf-engine-opt: '-shell-escape' 
    </pre> </dd>
</dl> <h3>Citation rendering</h3> <dl> 
 
<dd> <pre> command line                          defaults file                       
 ------------------------------------- ------------------------------------
 --citeproc                            citeproc: true                  
 --bibliography logic.bib              bibliography: logic.bib         
 --csl ieee.csl                        csl: ieee.csl                   
 --citation-abbreviations ab.json      citation-abbreviations: ab.json 
 --natbib                              cite-method: natbib             
 --biblatex                            cite-method: biblatex           
    </pre> </dd>
</dl> <p>cite-method can be citeproc, natbib, or biblatex. This only affects LaTeX output. If you want to use citeproc to format citations, you should also set `citeproc: true'.</p>
<p>If you need control over when the citeproc processing is done relative to other filters, you should instead use citeproc in the list of filters (see Reader options).</p> <h3>Math rendering in HTML</h3> <dl> 
 
<dd> <pre> command line                      defaults file                     
 --------------------------------- ----------------------------------
 --math-method=mathjax             math-method     :             
                                     method: mathjax             
 --math-method=webtex:URL          math-method:                  
                                     method: webtex              
                                     url: mathjax                
 --math-method=mathml              math-method:                  
                                     method: mathml              
    </pre> </dd>
</dl> <p>If the command line option accepts a URL argument, an url: field can be added to math-method:.</p> <h3>Options for wrapper scripts</h3> <dl> 
 
<dd> <pre> command line                      defaults file                     
 --------------------------------- ----------------------------------
 --dump-args                       dump-args: true               
 --ignore-args                     ignore-args: true             
    </pre> </dd>
</dl> <h2>TEMPLATES</h2>
<p>When the -s/--standalone option is used, pandoc uses a template to add header and footer material that is needed for a self-standing document. To see the default template that is used, just type</p>
<dl> 
 
<dd> <pre>pandoc -D *FORMAT*
    </pre> </dd>
</dl>
<p>where <i>FORMAT</i> is the name of the output format. A custom template can be specified using the --template option. You can also override the system default templates for a given output format <i>FORMAT</i> by putting a file templates/default.*FORMAT* in the user data directory (see --data-dir, above). <i>Exceptions:</i></p>
<ul> <li>For odt output, customize the default.opendocument template.</li> <li>For docx output, customize the default.openxml template.</li> <li>For pdf output, customize the default.latex template (or the default.context template, if you use -t context, or the default.ms template, if you use -t ms, or the default.html template, if you use -t html).</li> <li>pptx has no template.</li>
</ul>
<p>Note that docx, odt, and pptx output can also be customized using --reference-doc. Use a reference doc to adjust the styles in your document; use a template to handle variable interpolation and customize the presentation of metadata, the position of the table of contents, boilerplate text, etc.</p>
<p>Templates contain <i>variables</i>, which allow for the inclusion of arbitrary information at any point in the file. They may be set at the command line using the -V/--variable option. If a variable is not set, pandoc will look for the key in the document’s metadata, which can be set using either YAML metadata blocks or with the -M/--metadata option. In addition, some variables are given default values by pandoc. See Variables below for a list of variables used in pandoc’s default templates.</p>
<p>If you use custom templates, you may need to revise them as pandoc changes. We recommend tracking the changes in the default templates, and modifying your custom templates accordingly. An easy way to do this is to fork the pandoc-templates repository and merge in changes after each pandoc release.</p> <h3>Template syntax</h3> <h3>Comments</h3>
<p>Anything between the sequence $-- and the end of the line will be treated as a comment and omitted from the output.</p> <h3>Delimiters</h3>
<p>To mark variables and control structures in the template, either $...$ or ${...} may be used as delimiters. The styles may also be mixed in the same template, but the opening and closing delimiter must match in each case. The opening delimiter may be followed by one or more spaces or tabs, which will be ignored. The closing delimiter may be preceded by one or more spaces or tabs, which will be ignored.</p>
<p>To include a literal $ in the document, use $$.</p> <h3>Interpolated variables</h3>
<p>A slot for an interpolated variable is a variable name surrounded by matched delimiters. Variable names must begin with a letter and can contain letters, numbers, _, -, and .. The keywords it, if, else, endif, for, sep, and endfor may not be used as variable names. Examples:</p>
<dl> 
 
<dd> <pre>$foo$
$foo.bar.baz$
$foo_bar.baz-bim$
$ foo $
${foo}
${foo.bar.baz}
${foo_bar.baz-bim}
${ foo }
    </pre> </dd>
</dl>
<p>Variable names with periods are used to get at structured variable values. So, for example, employee.salary will return the value of the salary field of the object that is the value of the employee field.</p>
<ul> <li>If the value of the variable is a simple value, it will be rendered verbatim. (Note that no escaping is done; the assumption is that the calling program will escape the strings appropriately for the output format.)</li> <li>If the value is a list, the values will be concatenated.</li> <li>If the value is a map, the string true will be rendered.</li> <li>Every other value will be rendered as the empty string.</li>
</ul> <h3>Conditionals</h3>
<p>A conditional begins with if(variable) (enclosed in matched delimiters) and ends with endif (enclosed in matched delimiters). It may optionally contain an else (enclosed in matched delimiters). The if section is used if variable has a true value, otherwise the else section is used (if present). The following values count as true:</p>
<ul> <li>any map</li> <li>any array containing at least one true value</li> <li>any nonempty string</li> <li>boolean True</li>
</ul>
<p>Note that in YAML metadata (and metadata specified on the command line using -M/--metadata), unquoted true and false will be interpreted as Boolean values. But a variable specified on the command line using -V/--variable will always be given a string value. Hence a conditional if(foo) will be triggered if you use -V foo=false, but not if you use -M foo=false.</p>
<p>Examples:</p>
<dl> 
 
<dd> <pre>$if(foo)$bar$endif$
$if(foo)$
  $foo$
$endif$
$if(foo)$
part one
$else$
part two
$endif$
${if(foo)}bar${endif}
${if(foo)}
  ${foo}
${endif}
${if(foo)}
${ foo.bar }
${else}
no foo!
${endif}
    </pre> </dd>
</dl>
<p>The keyword elseif may be used to simplify complex nested conditionals:</p>
<dl> 
 
<dd> <pre>$if(foo)$
XXX
$elseif(bar)$
YYY
$else$
ZZZ
$endif$
    </pre> </dd>
</dl> <h3>For loops</h3>
<p>A for loop begins with for(variable) (enclosed in matched delimiters) and ends with endfor (enclosed in matched delimiters).</p>
<ul> <li>If variable is an array, the material inside the loop will be evaluated repeatedly, with variable being set to each value of the array in turn, and concatenated.</li> <li>If variable is a map, the material inside will be set to the map.</li> <li>If the value of the associated variable is not an array or a map, a single iteration will be performed on its value.</li>
</ul>
<p>Examples:</p>
<dl> 
 
<dd> <pre>$for(foo)$$foo$$sep$, $endfor$
$for(foo)$
  - $foo.last$, $foo.first$
$endfor$
${ for(foo.bar) }
  - ${ foo.bar.last }, ${ foo.bar.first }
${ endfor }
$for(mymap)$
$it.name$: $it.office$
$endfor$
    </pre> </dd>
</dl>
<p>You may optionally specify a separator between consecutive values using sep (enclosed in matched delimiters). The material between sep and the endfor is the separator.</p>
<dl> 
 
<dd> <pre>${ for(foo) }${ foo }${ sep }, ${ endfor }
    </pre> </dd>
</dl>
<p>Instead of using variable inside the loop, the special anaphoric keyword it may be used.</p>
<dl> 
 
<dd> <pre>${ for(foo.bar) }
  - ${ it.last }, ${ it.first }
${ endfor }
    </pre> </dd>
</dl> <h3>Partials</h3>
<p>Partials (subtemplates stored in different files) may be included by using the name of the partial, followed by (), for example:</p>
<dl> 
 
<dd> <pre>${ styles() }
    </pre> </dd>
</dl>
<p>Partials will be sought in the directory containing the main template. The file name will be assumed to have the same extension as the main template if it lacks an extension. When calling the partial, the full name including file extension can also be used:</p>
<dl> 
 
<dd> <pre>${ styles.html() }
    </pre> </dd>
</dl>
<p>(If a partial is not found in the directory of the template and the template path is given as a relative path, it will also be sought in the templates subdirectory of the user data directory.)</p>
<p>Partials may optionally be applied to variables using a colon:</p>
<dl> 
 
<dd> <pre>${ date:fancy() }
${ articles:bibentry() }
    </pre> </dd>
</dl>
<p>If articles is an array, this will iterate over its values, applying the partial bibentry() to each one. So the second example above is equivalent to</p>
<dl> 
 
<dd> <pre>${ for(articles) }
${ it:bibentry() }
${ endfor }
    </pre> </dd>
</dl>
<p>Note that the anaphoric keyword it must be used when iterating over partials. In the above examples, the bibentry partial should contain it.title (and so on) instead of articles.title.</p>
<p>Final newlines are omitted from included partials.</p>
<p>Partials may include other partials.</p>
<p>A separator between values of an array may be specified in square brackets, immediately after the variable name or partial:</p>
<dl> 
 
<dd> <pre>${months[, ]}
${articles:bibentry()[; ]}
    </pre> </dd>
</dl>
<p>The separator in this case is literal and (unlike with sep in an explicit for loop) cannot contain interpolated variables or other template directives.</p> <h3>Nesting</h3>
<p>To ensure that content is “nested,” that is, subsequent lines indented, use the ^ directive:</p>
<dl> 
 
<dd> <pre>$item.number$  $^$$item.description$ ($item.price$)
    </pre> </dd>
</dl>
<p>In this example, if item.description has multiple lines, they will all be indented to line up with the first line:</p>
<dl> 
 
<dd> <pre>00123  A fine bottle of 18-year old
       Oban whiskey. ($148)
    </pre> </dd>
</dl>
<p>To nest multiple lines to the same level, align them with the ^ directive in the template. For example:</p>
<dl> 
 
<dd> <pre>$item.number$  $^$$item.description$ ($item.price$)
               (Available til $item.sellby$.)
    </pre> </dd>
</dl>
<p>will produce</p>
<dl> 
 
<dd> <pre>00123  A fine bottle of 18-year old
       Oban whiskey. ($148)
       (Available til March 30, 2020.)
    </pre> </dd>
</dl>
<p>If a variable occurs by itself on a line, preceded by whitespace and not followed by further text or directives on the same line, and the variable’s value contains multiple lines, it will be nested automatically.</p> <h3>Breakable spaces</h3>
<p>Normally, spaces in the template itself (as opposed to values of the interpolated variables) are not breakable, but they can be made breakable in part of the template by using the ~ keyword (ended with another ~).</p>
<dl> 
 
<dd> <pre>$~$This long line may break if the document is rendered
with a short line length.$~$
    </pre> </dd>
</dl> <h3>Pipes</h3>
<p>A pipe transforms the value of a variable or partial. Pipes are specified using a slash (/) between the variable name (or partial) and the pipe name. Example:</p>
<dl> 
 
<dd> <pre>$for(name)$
$name/uppercase$
$endfor$
$for(metadata/pairs)$
- $it.key$: $it.value$
$endfor$
$employee:name()/uppercase$
    </pre> </dd>
</dl>
<p>Pipes may be chained:</p>
<dl> 
 
<dd> <pre>$for(employees/pairs)$
$it.key/alpha/uppercase$. $it.name$
$endfor$
    </pre> </dd>
</dl>
<p>Some pipes take parameters:</p>
<dl> 
 
<dd> <pre>|----------------------|------------|
$for(employee)$
$it.name.first/uppercase/left 20 &quot;| &quot;$$it.name.salary/right 10 &quot; | &quot; &quot; |&quot;$
$endfor$
|----------------------|------------|
    </pre> </dd>
</dl>
<p>Currently the following pipes are predefined:</p>
<ul> <li>pairs: Converts a map or array to an array of maps, each with key and value fields. If the original value was an array, the key will be the array index, starting with 1.</li> <li>uppercase: Converts text to uppercase.</li> <li>lowercase: Converts text to lowercase.</li> <li>length: Returns the length of the value: number of characters for a textual value, number of elements for a map or array.</li> <li>reverse: Reverses a textual value or array, and has no effect on other values.</li> <li>first: Returns the first value of an array, if applied to a non-empty array; otherwise returns the original value.</li> <li>last: Returns the last value of an array, if applied to a non-empty array; otherwise returns the original value.</li> <li>rest: Returns all but the first value of an array, if applied to a non-empty array; otherwise returns the original value.</li> <li>allbutlast: Returns all but the last value of an array, if applied to a non-empty array; otherwise returns the original value.</li> <li>chomp: Removes trailing newlines (and breakable space).</li> <li>nowrap: Disables line wrapping on breakable spaces.</li> <li>alpha: Converts textual values that can be read as an integer into lowercase alphabetic characters a..z (mod 26). This can be used to get lettered enumeration from array indices. To get uppercase letters, chain with uppercase.</li> <li>roman: Converts textual values that can be read as an integer into lowercase roman numerals. This can be used to get lettered enumeration from array indices. To get uppercase roman, chain with uppercase.</li> <li>left n &quot;leftborder&quot; &quot;rightborder&quot;: Renders a textual value in a block of width n, aligned to the left, with an optional left and right border. Has no effect on other values. This can be used to align material in tables. Widths are positive integers indicating the number of characters. Borders are strings inside double quotes; literal &quot; and \ characters must be backslash-escaped.</li> <li>right n &quot;leftborder&quot; &quot;rightborder&quot;: Renders a textual value in a block of width n, aligned to the right, and has no effect on other values.</li> <li>center n &quot;leftborder&quot; &quot;rightborder&quot;: Renders a textual value in a block of width n, aligned to the center, and has no effect on other values.</li>
</ul> <h3>Variables</h3> <h3>Metadata variables</h3>
<dl> 
<dt>title, author, date</dt> 
<dd>allow identification of basic aspects of the document. Included in PDF metadata through LaTeX and ConTeXt. These can be set through a pandoc title block, which allows for multiple authors, or through a YAML metadata block:</dd>
<dd> <pre>---
author:
- Aristotle
- Peter Abelard
...
    </pre> Note that if you just want to set PDF or HTML metadata, without including a title block in the document itself, you can set the title-meta, author-meta, and date-meta variables. (By default these are set automatically, based on title, author, and date.) The page title in HTML is set by pagetitle, which is equal to title by default.</dd></dl> <dl> 
<dt>subtitle</dt> 
<dd>document subtitle, included in HTML, EPUB, LaTeX, ConTeXt, and docx documents</dd> 
<dt>abstract</dt> 
<dd>document summary, included in HTML, LaTeX, ConTeXt, AsciiDoc, and docx documents</dd> 
<dt>abstract-title</dt> 
<dd>title of abstract, currently used only in HTML, EPUB, docx, and Typst. This will be set automatically to a localized value, depending on lang, but can be manually overridden.</dd> 
<dt>keywords</dt> 
<dd>list of keywords to be included in HTML, PDF, ODT, pptx, docx and AsciiDoc metadata; repeat as for author, above</dd> 
<dt>subject</dt> 
<dd>document subject, included in ODT, PDF, docx, EPUB, and pptx metadata</dd> 
<dt>description</dt> 
<dd>document description, included in ODT, docx and pptx metadata. Some applications show this as Comments metadata.</dd> 
<dt>category</dt> 
<dd>document category, included in docx and pptx metadata</dd>
</dl>
<p>Additionally, any root-level string metadata, not included in ODT, docx or pptx metadata is added as a <i>custom property</i>. The following YAML metadata block for instance:</p>
<dl> 
 
<dd> <pre>---
title:  'This is the title'
subtitle: &quot;This is the subtitle&quot;
author:
- Author One
- Author Two
description: |
    This is a long
    description.
    It consists of two paragraphs
...
    </pre> </dd>
</dl>
<p>will include title, author and description as standard document properties and subtitle as a custom property when converting to docx, ODT or pptx.</p> <h3>Language variables</h3>
<dl> 
<dt>lang</dt> 
<dd>identifies the main language of the document using IETF language tags (following the BCP 47 standard), such as en or en-GB. The Language subtag lookup tool can look up or verify these tags. This affects most formats, and controls hyphenation in PDF output when using LaTeX (through babel and polyglossia) or ConTeXt.</dd>
</dl>
<p>Use native pandoc Divs and Spans with the lang attribute to switch the language:</p><dl> 
 
<dd> <pre>---
lang: en-GB
...
Text in the main document language (British English).
::: {lang=fr-CA}
&gt; Cette citation est écrite en français canadien.
:::
More text in English. ['Zitat auf Deutsch.']{lang=de}
    </pre> </dd>
</dl> <dl> 
<dt>dir</dt> 
<dd>the base script direction, either rtl (right-to-left) or ltr (left-to-right).</dd>
</dl>
<p>For bidirectional documents, native pandoc spans and divs with the dir attribute (value rtl or ltr) can be used to override the base direction in some output formats. This may not always be necessary if the final renderer (e.g. the browser, when generating HTML) supports the Unicode Bidirectional Algorithm. When using LaTeX for bidirectional documents, only the xelatex engine is fully supported (use --pdf-engine=xelatex).</p> <h3>Variables for HTML</h3>
<dl> 
<dt>document-css</dt> 
<dd>Enables inclusion of most of the CSS in the styles.html partial (have a look with pandoc --print-default-data-file=templates/styles.html). Unless you use --css, this variable is set to true by default. You can disable it with e.g. pandoc -M document-css=false.</dd> 
<dt>mainfont</dt> 
<dd>sets the CSS font-family property on the html element.</dd> 
<dt>fontsize</dt> 
<dd>sets the base CSS font-size, which you’d usually set to e.g. 20px, but it also accepts pt (12pt = 16px in most browsers).</dd> 
<dt>fontcolor</dt> 
<dd>sets the CSS color property on the html element.</dd> 
<dt>linkcolor</dt> 
<dd>sets the CSS color property on all links.</dd> 
<dt>monofont</dt> 
<dd>sets the CSS font-family property on code elements.</dd> 
<dt>monobackgroundcolor</dt> 
<dd>sets the CSS background-color property on code elements and adds extra padding.</dd> 
<dt>linestretch</dt> 
<dd>sets the CSS line-height property on the html element, which is preferred to be unitless.</dd> 
<dt>maxwidth</dt> 
<dd>sets the CSS max-width property (default is 36em).</dd> 
<dt>backgroundcolor</dt> 
<dd>sets the CSS background-color property on the html element.</dd> 
<dt>margin-left, margin-right, margin-top, margin-bottom</dt> 
<dd>sets the corresponding CSS padding properties on the body element.</dd>
</dl>
<p>To override or extend some CSS for just one document, include for example:</p>
<dl> 
 
<dd> <pre>---
header-includes: |
  &lt;style&gt;
  blockquote {
    font-style: italic;
  }
  tr.even {
    background-color: #f0f0f0;
  }
  td, th {
    padding: 0.5em 2em 0.5em 0.5em;
  }
  tbody {
    border-bottom: none;
  }
  &lt;/style&gt;
---
    </pre> </dd>
</dl> <h3>Variables for HTML math</h3>
<dl> 
<dt>classoption</dt> 
<dd>when using --math-method=katex, you can render display math equations flush left using YAML metadata or with -M classoption=fleqn.</dd>
</dl> <h3>Variables for HTML slides</h3>
<p>These affect HTML output when producing slide shows with pandoc.</p>
<dl> 
<dt>institute</dt> 
<dd>author affiliations: can be a list when there are multiple authors</dd> 
<dt>revealjs-url</dt> 
<dd>base URL for reveal.js documents (defaults to https://unpkg.com/reveal.js@^5)</dd> 
<dt>s5-url</dt> 
<dd>base URL for S5 documents (defaults to s5/default)</dd> 
<dt>slidy-url</dt> 
<dd>base URL for Slidy documents (defaults to https://www.w3.org/Talks/Tools/Slidy2)</dd> 
<dt>slideous-url</dt> 
<dd>base URL for Slideous documents (defaults to slideous)</dd> 
<dt>title-slide-attributes</dt> 
<dd>additional attributes for the title slide of reveal.js slide shows. See background in reveal.js, beamer, and pptx for an example.</dd> 
<dt>highlightjs-theme</dt> 
<dd>highlight.js theme for code highlighting when using --syntax-highlighting=idiomatic with reveal.js (defaults to monokai). See the highlight.js demo page for available themes.</dd>
</dl>
<p>All reveal.js configuration options are available as variables. To turn off boolean flags that default to true in reveal.js, use 0.</p> <h3>Variables for Beamer slides</h3>
<p>These variables change the appearance of PDF slides using beamer.</p>
<dl> 
<dt>aspectratio</dt> 
<dd>slide aspect ratio (43 for 4:3 [default], 169 for 16:9, 1610 for 16:10, 149 for 14:9, 141 for 1.41:1, 54 for 5:4, 32 for 3:2)</dd> 
<dt>beameroption</dt> 
<dd>add extra beamer option with \setbeameroption{}</dd> 
<dt>institute</dt> 
<dd>author affiliations: can be a list when there are multiple authors</dd> 
<dt>logo</dt> 
<dd>logo image for slides</dd> 
<dt>logooptions</dt> 
<dd>options for logo image (e.g., width, height)</dd> 
<dt>navigation</dt> 
<dd>controls navigation symbols (default is empty for no navigation symbols; other valid values are frame, vertical, and horizontal)</dd> 
<dt>section-titles</dt> 
<dd>enables “title pages” for new sections (default is true)</dd> 
<dt>theme, colortheme, fonttheme, innertheme, outertheme</dt> 
<dd>beamer themes</dd> 
<dt>themeoptions, colorthemeoptions, fontthemeoptions, innerthemeoptions, outerthemeoptions</dt> 
<dd>options for LaTeX beamer themes (lists)</dd> 
<dt>titlegraphic</dt> 
<dd>image for title slide: can be a list</dd> 
<dt>titlegraphicoptions</dt> 
<dd>options for title slide image (e.g., width, height)</dd> 
<dt>shorttitle, shortsubtitle, shortauthor, shortinstitute, shortdate</dt> 
<dd>some beamer themes use short versions of the title, subtitle, author, institute, date</dd>
</dl> <h3>Variables for PowerPoint</h3>
<p>These variables control the visual aspects of a slide show that are not easily controlled via templates.</p>
<dl> 
<dt>monofont</dt> 
<dd>font to use for code.</dd>
</dl> <h3>Variables for LaTeX</h3>
<p>Pandoc uses these variables when creating a PDF with a LaTeX engine.</p> <h3>Layout</h3>
<dl> 
<dt>block-headings</dt> 
<dd>make \paragraph and \subparagraph (fourth- and fifth-level headings, or fifth- and sixth-level with book classes) free-standing rather than run-in; requires further formatting to distinguish from \subsubsection (third- or fourth-level headings). Instead of using this option, KOMA-Script can adjust headings more extensively:</dd>
<dd> <pre>---
documentclass: scrartcl
header-includes: |
  \RedeclareSectionCommand[
    beforeskip=-10pt plus -2pt minus -1pt,
    afterskip=1sp plus -1sp minus 1sp,
    font=\normalfont\itshape]{paragraph}
  \RedeclareSectionCommand[
    beforeskip=-10pt plus -2pt minus -1pt,
    afterskip=1sp plus -1sp minus 1sp,
    font=\normalfont\scshape,
    indent=0pt]{subparagraph}
...
    </pre> </dd></dl> <dl> 
<dt>classoption</dt> 
<dd>option for document class, e.g. oneside; repeat for multiple options:</dd>
<dd> <pre>---
classoption:
- twocolumn
- landscape
...
    </pre> </dd></dl> <dl> 
<dt>documentclass</dt> 
<dd>document class: usually one of the standard classes, article, book, and report; the KOMA-Script equivalents, scrartcl, scrbook, and scrreprt, which default to smaller margins; or memoir</dd> 
<dt>geometry</dt> 
<dd>option for geometry package, e.g. margin=1in; repeat for multiple options:</dd>
<dd> <pre>---
geometry:
- top=30mm
- left=20mm
- heightrounded
...
    </pre> </dd></dl> <dl> 
<dt>shorthands</dt> 
<dd>Enable language-specific shorthands when loading babel. (By default, pandoc includes shorthands=off when loading babel, disabling language-specific shorthands.)</dd> 
<dt>hyperrefoptions</dt> 
<dd>option for hyperref package, e.g. linktoc=all; repeat for multiple options:</dd>
<dd> <pre>---
hyperrefoptions:
- linktoc=all
- pdfwindowui
- pdfpagemode=FullScreen
...
    </pre> </dd></dl> <dl> 
<dt>indent</dt> 
<dd>if true, pandoc will use document class settings for indentation (the default LaTeX template otherwise removes indentation and adds space between paragraphs)</dd> 
<dt>linestretch</dt> 
<dd>adjusts line spacing using the setspace package, e.g. 1.25, 1.5</dd> 
<dt>margin-left, margin-right, margin-top, margin-bottom</dt> 
<dd>sets margins if geometry is not used (otherwise geometry overrides these)</dd> 
<dt>pagestyle</dt> 
<dd>control \pagestyle{}: the default article class supports plain (default), empty (no running heads or page numbers), and headings (section titles in running heads)</dd> 
<dt>papersize</dt> 
<dd>paper size, e.g. letter, a4</dd> 
<dt>secnumdepth</dt> 
<dd>numbering depth for sections (with --number-sections option or numbersections variable)</dd> 
<dt>beamerarticle</dt> 
<dd>produce an article from Beamer slides. Note: if you set this variable, you must specify the beamer writer but use the default <i>LaTeX</i> template: for example, pandoc -Vbeamerarticle -t beamer --template default.latex.</dd> 
<dt>handout</dt> 
<dd>produce a handout version of Beamer slides (with overlays condensed into single slides)</dd> 
<dt>csquotes</dt> 
<dd>load csquotes package and use \enquote or \enquote* for quoted text.</dd> 
<dt>csquotesoptions</dt> 
<dd>options to use for csquotes package (repeat for multiple options).</dd> 
<dt>babeloptions</dt> 
<dd>options to pass to the babel package (may be repeated for multiple options). This defaults to provide=* if the main language isn’t a European language written with Latin or Cyrillic script or Vietnamese. Most users will not need to adjust the default setting.</dd>
</dl> <h3>Fonts</h3>
<dl> 
<dt>fontenc</dt> 
<dd>allows font encoding to be specified through fontenc package (with pdflatex); default is T1 (see LaTeX font encodings guide)</dd> 
<dt>fontfamily</dt> 
<dd>font package for use with pdflatex: TeX Live includes many options, documented in the LaTeX Font Catalogue. The default is Latin Modern.</dd> 
<dt>fontfamilyoptions</dt> 
<dd>options for package used as fontfamily; repeat for multiple options. For example, to use the Libertine font with proportional lowercase (old-style) figures through the libertinus package:</dd>
<dd> <pre>---
fontfamily: libertinus
fontfamilyoptions:
- osf
- p
...
    </pre> </dd></dl> <dl> 
<dt>fontsize</dt> 
<dd>font size for body text. The standard classes allow 10pt, 11pt, and 12pt. To use another size, set documentclass to one of the KOMA-Script classes, such as scrartcl or scrbook.</dd> 
<dt>mainfont, sansfont, monofont, mathfont, CJKmainfont, CJKsansfont, CJKmonofont</dt> 
<dd>font families for use with xelatex or lualatex: take the name of any system font, using the fontspec package. CJKmainfont uses the xecjk package if xelatex is used, or the luatexja package if lualatex is used.</dd> 
<dt>mainfontoptions, sansfontoptions, monofontoptions, mathfontoptions, CJKoptions, luatexjapresetoptions</dt> 
<dd>options to use with mainfont, sansfont, monofont, mathfont, CJKmainfont in xelatex and lualatex. Allow for any choices available through fontspec; repeat for multiple options. For example, to use the TeX Gyre version of Palatino with lowercase figures:</dd>
<dd> <pre>---
mainfont: TeX Gyre Pagella
mainfontoptions:
- Numbers=Lowercase
- Numbers=Proportional
...
    </pre> </dd></dl> <dl> 
<dt>mainfontfallback, sansfontfallback, monofontfallback</dt> 
<dd>fonts to try if a glyph isn’t found in mainfont, sansfont, or monofont respectively. These are lists. The font name must be followed by a colon and optionally a set of options, for example:</dd>
<dd> <pre>---
mainfontfallback:
  - &quot;FreeSans:&quot;
  - &quot;NotoColorEmoji:mode=harf&quot;
...
    </pre> Font fallbacks currently only work with lualatex.</dd></dl> <dl> 
<dt>babelfonts</dt> 
<dd>a map of Babel language names (e.g. chinese) to the font to be used with the language:</dd>
<dd> <pre>---
babelfonts:
  chinese-hant: &quot;Noto Serif CJK TC&quot;
  russian: &quot;Noto Serif&quot;
...
    </pre> </dd></dl> <dl> 
<dt>microtypeoptions</dt> 
<dd>options to pass to the microtype package</dd>
</dl> <h3>Links</h3>
<dl> 
<dt>colorlinks</dt> 
<dd>add color to link text; automatically enabled if any of linkcolor, filecolor, citecolor, urlcolor, or toccolor are set</dd> 
<dt>boxlinks</dt> 
<dd>add visible box around links (has no effect if colorlinks is set)</dd> 
<dt>linkcolor, filecolor, citecolor, urlcolor, toccolor</dt> 
<dd>color for internal links, external links, citation links, linked URLs, and links in table of contents, respectively: uses options allowed by xcolor, including the dvipsnames, svgnames, and x11names lists</dd> 
<dt>links-as-notes</dt> 
<dd>causes links to be printed as footnotes</dd> 
<dt>urlstyle</dt> 
<dd>style for URLs (e.g., tt, rm, sf, and, the default, same)</dd>
</dl> <h3>Front matter</h3>
<dl> 
<dt>lof, lot</dt> 
<dd>include list of figures, list of tables (can also be set using --lof/--list-of-figures, --lot/--list-of-tables)</dd> 
<dt>thanks</dt> 
<dd>contents of acknowledgments footnote after document title</dd> 
<dt>toc</dt> 
<dd>include table of contents (can also be set using --toc/--table-of-contents)</dd> 
<dt>toc-depth</dt> 
<dd>level of section to include in table of contents</dd>
</dl> <h3>BibLaTeX Bibliographies</h3>
<p>These variables function when using BibLaTeX for citation rendering.</p>
<dl> 
<dt>biblatexoptions</dt> 
<dd>list of options for biblatex</dd> 
<dt>biblio-style</dt> 
<dd>bibliography style, when used with --natbib and --biblatex</dd> 
<dt>biblio-title</dt> 
<dd>bibliography title, when used with --natbib and --biblatex</dd> 
<dt>bibliography</dt> 
<dd>bibliography to use for resolving references</dd> 
<dt>natbiboptions</dt> 
<dd>list of options for natbib</dd>
</dl> <h3>Other</h3>
<dl> 
<dt>pdf-trailer-id</dt> 
<dd>the PDF trailer ID; must be two PDF byte strings if set, conventionally with 16 bytes each. E.g., &lt;00112233445566778899aabbccddeeff&gt; &lt;00112233445566778899aabbccddeeff&gt;.</dd>
</dl>
<p>See the section on reproducible builds.</p>
<dl> 
<dt>pdfstandard</dt> 
<dd>PDF standard(s) for the document, e.g. ua-2, a-4f. Supports PDF/A, PDF/X, and PDF/UA variants. Requires LuaLaTeX and LaTeX 2023+. Repeat for multiple standards:</dd>
<dd> <pre>---
pdfstandard:
- ua-2
- a-4f
...
    </pre> </dd></dl> <h3>Variables for ConTeXt</h3>
<p>Pandoc uses these variables when creating a PDF with ConTeXt.</p>
<dl> 
<dt>fontsize</dt> 
<dd>font size for body text (e.g. 10pt, 12pt)</dd> 
<dt>headertext, footertext</dt> 
<dd>text to be placed in running header or footer (see ConTeXt Headers and Footers); repeat up to four times for different placement</dd> 
<dt>indenting</dt> 
<dd>controls indentation of paragraphs, e.g. yes,small,next (see ConTeXt Indentation); repeat for multiple options</dd> 
<dt>interlinespace</dt> 
<dd>adjusts line spacing, e.g. 4ex (using setupinterlinespace); repeat for multiple options</dd> 
<dt>layout</dt> 
<dd>options for page margins and text arrangement (see ConTeXt Layout); repeat for multiple options</dd> 
<dt>linkcolor, contrastcolor</dt> 
<dd>color for links outside and inside a page, e.g. red, blue (see ConTeXt Color)</dd> 
<dt>linkstyle</dt> 
<dd>typeface style for links, e.g. normal, bold, slanted, boldslanted, type, cap, small</dd> 
<dt>lof, lot</dt> 
<dd>include list of figures, list of tables</dd> 
<dt>mainfont, sansfont, monofont, mathfont</dt> 
<dd>font families: take the name of any system font (see ConTeXt Font Switching)</dd> 
<dt>mainfontfallback, sansfontfallback, monofontfallback</dt> 
<dd>list of fonts to try, in order, if a glyph is not found in the main font. Use \definefallbackfamily-compatible font name syntax. Emoji fonts are unsupported.</dd> 
<dt>margin-left, margin-right, margin-top, margin-bottom</dt> 
<dd>sets margins, if layout is not used (otherwise layout overrides these)</dd> 
<dt>pagenumbering</dt> 
<dd>page number style and location (using setuppagenumbering); repeat for multiple options</dd> 
<dt>papersize</dt> 
<dd>paper size, e.g. letter, A4, landscape (see ConTeXt Paper Setup); repeat for multiple options</dd> 
<dt>pdfa</dt> 
<dd>adds to the preamble the setup necessary to generate PDF/A of the type specified, e.g. 1a:2005, 2a. If no type is specified (i.e. the value is set to True, by e.g. --metadata=pdfa or pdfa: true in a YAML metadata block), 1b:2005 will be used as default, for reasons of backwards compatibility. Using --variable=pdfa without specified value is not supported. To successfully generate PDF/A the required ICC color profiles have to be available and the content and all included files (such as images) have to be standard-conforming. The ICC profiles and output intent may be specified using the variables pdfaiccprofile and pdfaintent. See also ConTeXt PDFA for more details.</dd> 
<dt>pdfaiccprofile</dt> 
<dd>when used in conjunction with pdfa, specifies the ICC profile to use in the PDF, e.g. default.cmyk. If left unspecified, sRGB.icc is used as default. May be repeated to include multiple profiles. Note that the profiles have to be available on the system. They can be obtained from ConTeXt ICC Profiles.</dd> 
<dt>pdfaintent</dt> 
<dd>when used in conjunction with pdfa, specifies the output intent for the colors, e.g. ISO coated v2 300\letterpercent\space (ECI) If left unspecified, sRGB IEC61966-2.1 is used as default.</dd> 
<dt>toc</dt> 
<dd>include table of contents (can also be set using --toc/--table-of-contents)</dd> 
<dt>urlstyle</dt> 
<dd>typeface style for links without link text, e.g. normal, bold, slanted, boldslanted, type, cap, small</dd> 
<dt>whitespace</dt> 
<dd>spacing between paragraphs, e.g. none, small (using setupwhitespace)</dd> 
<dt>includesource</dt> 
<dd>include all source documents as file attachments in the PDF file</dd>
</dl> <h3>Variables for wkhtmltopdf</h3>
<p>Pandoc uses these variables when creating a PDF with wkhtmltopdf. The --css option also affects the output.</p>
<dl> 
<dt>footer-html, header-html</dt> 
<dd>add information to the header and footer</dd> 
<dt>margin-left, margin-right, margin-top, margin-bottom</dt> 
<dd>set the page margins</dd> 
<dt>papersize</dt> 
<dd>sets the PDF paper size</dd>
</dl> <h3>Variables for man pages</h3>
<dl> 
<dt>adjusting</dt> 
<dd>adjusts text to left (l), right (r), center (c), or both (b) margins</dd> 
<dt>footer</dt> 
<dd>footer in man pages</dd> 
<dt>header</dt> 
<dd>header in man pages</dd> 
<dt>section</dt> 
<dd>section number in man pages</dd>
</dl> <h3>Variables for Texinfo</h3>
<dl> 
<dt>version</dt> 
<dd>version of software (used in title and title page)</dd> 
<dt>filename</dt> 
<dd>name of info file to be generated (defaults to a name based on the texi filename)</dd>
</dl> <h3>Variables for Typst</h3>
<dl> 
<dt>template</dt> 
<dd>Typst template to use (relative path only).</dd> 
<dt>margin</dt> 
<dd>A dictionary with the fields defined in the Typst documentation: x, y, top, bottom, left, right.</dd> 
<dt>papersize</dt> 
<dd>Paper size: a4, us-letter, etc.</dd> 
<dt>mainfont</dt> 
<dd>Name of system font to use for the main font.</dd> 
<dt>fontsize</dt> 
<dd>Font size (e.g., 12pt).</dd> 
<dt>section-numbering</dt> 
<dd>Schema to use for numbering sections, e.g. 1.A.1.</dd> 
<dt>page-numbering</dt> 
<dd>Schema to use for numbering pages, e.g. 1 or i, or an empty string to omit page numbering.</dd> 
<dt>columns</dt> 
<dd>Number of columns for body text.</dd> 
<dt>thanks</dt> 
<dd>contents of acknowledgments footnote after document title. (Note: as of typst 0.15, this does not work properly, due to an upstream issue; see jgm/pandoc#11807.)</dd> 
<dt>mathfont, codefont</dt> 
<dd>Name of system font to use for math and code, respectively.</dd> 
<dt>linestretch</dt> 
<dd>adjusts line spacing, e.g. 1.25, 1.5</dd> 
<dt>linkcolor, filecolor, citecolor</dt> 
<dd>color for external links, internal links, and citation links, respectively: expects a hexadecimal color code</dd>
</dl> <h3>Variables for ms</h3>
<dl> 
<dt>fontfamily</dt> 
<dd>A (Avant Garde), B (Bookman), C (Helvetica), HN (Helvetica Narrow), P (Palatino), or T (Times New Roman). This setting does not affect source code, which is always displayed using monospace Courier. These built-in fonts are limited in their coverage of characters. Additional fonts may be installed using the script install-font.sh provided by Peter Schaffter and documented in detail on his web site.</dd> 
<dt>indent</dt> 
<dd>paragraph indent (e.g. 2m)</dd> 
<dt>lineheight</dt> 
<dd>line height (e.g. 12p)</dd> 
<dt>pointsize</dt> 
<dd>point size (e.g. 10p)</dd>
</dl> <h3>Variables for RTF</h3>
<dl> 
<dt>fontsize</dt> 
<dd>font size for body text, e.g. 12pt or 12.5pt.</dd>
</dl> <h3>Variables set automatically</h3>
<p>Pandoc sets these variables automatically in response to options or document contents; users can also modify them. These vary depending on the output format, and include the following:</p>
<dl> 
<dt>body</dt> 
<dd>body of document</dd> 
<dt>date-meta</dt> 
<dd>the date variable converted to ISO 8601 YYYY-MM-DD, included in all HTML based formats (dzslides, epub, html, html4, html5, revealjs, s5, slideous, slidy). The recognized formats for date are: mm/dd/yyyy, mm/dd/yy, yyyy-mm-dd (ISO 8601), dd MM yyyy (e.g. either 02 Apr 2018 or 02 April 2018), MM dd, yyyy (e.g. Apr. 02, 2018 or April 02, 2018),yyyy[mm[dd]](e.g.20180402, 201804 or 2018).</dd> 
<dt>header-includes</dt> 
<dd>contents specified by -H/--include-in-header (may have multiple values)</dd> 
<dt>include-before</dt> 
<dd>contents specified by -B/--include-before-body (may have multiple values)</dd> 
<dt>include-after</dt> 
<dd>contents specified by -A/--include-after-body (may have multiple values)</dd> 
<dt>meta-json</dt> 
<dd>JSON representation of all of the document’s metadata. Field values are transformed to the selected output format.</dd> 
<dt>numbersections</dt> 
<dd>non-null value if -N/--number-sections was specified</dd> 
<dt>sourcefile, outputfile</dt> 
<dd>source and destination filenames, as given on the command line. sourcefile can also be a list if input comes from multiple files, or empty if input is from stdin. You can use the following snippet in your template to distinguish them:</dd>
<dd> <pre>$if(sourcefile)$
$for(sourcefile)$
$sourcefile$
$endfor$
$else$
(stdin)
$endif$
    </pre> Similarly, outputfile can be - if output goes to the terminal. If you need absolute paths, use e.g. $curdir$/$sourcefile$.</dd></dl> <dl> 
<dt>pdf-engine</dt> 
<dd>name of PDF engine if provided using --pdf-engine, or the default engine for the format if PDF output is requested.</dd> 
<dt>curdir</dt> 
<dd>working directory from which pandoc is run.</dd> 
<dt>pandoc-version</dt> 
<dd>pandoc version.</dd> 
<dt>toc</dt> 
<dd>non-null value if --toc/--table-of-contents was specified</dd> 
<dt>toc-title</dt> 
<dd>title of table of contents (works only with EPUB, HTML, revealjs, opendocument, odt, docx, pptx, beamer, LaTeX). Note that in docx and pptx a custom toc-title will be picked up from metadata, but cannot be set as a variable.</dd>
</dl> <h2>EXTENSIONS</h2>
<p>The behavior of some of the readers and writers can be adjusted by enabling or disabling various extensions.</p>
<p>An extension can be enabled by adding +EXTENSION to the format name and disabled by adding -EXTENSION. For example, --from markdown_strict+footnotes is strict Markdown with footnotes enabled, while --from markdown-footnotes-pipe_tables is pandoc’s Markdown without footnotes or pipe tables.</p>
<p>The Markdown reader and writer make by far the most use of extensions. Extensions only used by them are therefore covered in the section Pandoc’s Markdown below (see Markdown variants for commonmark and gfm). In the following, extensions that also work for other formats are covered.</p>
<p>Note that Markdown extensions added to the ipynb format affect Markdown cells in Jupyter notebooks (as do command-line options like --markdown-headings).</p> <h3>Typography</h3> <h3>Extension: smart</h3>
<p>Interpret straight quotes as curly quotes, --- as em-dashes, -- as en-dashes, and ... as ellipses. Nonbreaking spaces are inserted after certain abbreviations, such as “Mr.”</p>
<p>This extension can be enabled/disabled for the following formats:</p>
<dl> 
<dt>input formats</dt> 
<dd>markdown, commonmark, latex, mediawiki, org, rst, twiki, html</dd> 
<dt>output formats</dt> 
<dd>markdown, latex, context, org, rst</dd> 
<dt>enabled by default in</dt> 
<dd>markdown, latex, context (both input and output)</dd>
</dl>
<p>Note: If you are <i>writing</i> Markdown, then the smart extension has the reverse effect: what would have been curly quotes comes out straight.</p>
<p>In LaTeX, smart means to use the standard TeX ligatures for quotation marks (`` and '' for double quotes, ` and ' for single quotes) and dashes (-- for en-dash and --- for em-dash). If smart is disabled, then in reading LaTeX pandoc will parse these characters literally. In writing LaTeX, enabling smart tells pandoc to use the ligatures when possible; if smart is disabled pandoc will use unicode quotation mark and dash characters.</p> <h3>Headings and sections</h3> <h3>Extension: auto_identifiers</h3>
<p>A heading without an explicitly specified identifier will be automatically assigned a unique identifier based on the heading text.</p>
<p>This extension can be enabled/disabled for the following formats:</p>
<dl> 
<dt>input formats</dt> 
<dd>markdown, latex, rst, mediawiki, textile, man, typst</dd> 
<dt>output formats</dt> 
<dd>markdown, muse</dd> 
<dt>enabled by default in</dt> 
<dd>markdown, muse, man</dd>
</dl>
<p>The default algorithm used to derive the identifier from the heading text is:</p>
<ul> <li>Remove all formatting, links, etc.</li> <li>Remove all footnotes.</li> <li>Remove all non-alphanumeric characters, except underscores, hyphens, and periods.</li> <li>Replace all spaces and newlines with hyphens.</li> <li>Convert all alphabetic characters to lowercase.</li> <li>Remove everything up to the first letter (identifiers may not begin with a number or punctuation mark).</li> <li>If nothing is left after this, use the identifier section.</li>
</ul>
<p>Thus, for example,</p> <dl> 
 
<dd> <pre>  Heading                       Identifier
  ----------------------------- -----------------------------
  Heading identifiers in HTML   heading-identifiers-in-html
  Maître d'hôtel                maître-dhôtel
  *Dogs*?--in *my* house?       dogs--in-my-house
  [HTML], [S5], or [RTF]?       html-s5-or-rtf
  3. Applications               applications
  33                            section
    </pre> </dd>
</dl> <p>These rules should, in most cases, allow one to determine the identifier from the heading text. The exception is when several headings have the same text; in this case, the first will get an identifier as described above; the second will get the same identifier with -1 appended; the third with -2; and so on.</p>
<p>(However, a different algorithm is used if gfm_auto_identifiers is enabled; see below.)</p>
<p>These identifiers are used to provide link targets in the table of contents generated by the --toc|--table-of-contents option. They also make it easy to provide links from one section of a document to another. A link to this section, for example, might look like this:</p>
<dl> 
 
<dd> <pre>See the section on
[heading identifiers](#heading-identifiers-in-html-latex-and-context).
    </pre> </dd>
</dl>
<p>Note, however, that this method of providing links to sections works only in HTML, LaTeX, and ConTeXt formats.</p>
<p>If the --section-divs option is specified, then each section will be wrapped in a section (or a div, if html4 was specified), and the identifier will be attached to the enclosing &lt;section&gt; (or &lt;div&gt;) tag rather than the heading itself. This allows entire sections to be manipulated using JavaScript or treated differently in CSS.</p> <h3>Extension: ascii_identifiers</h3>
<p>Causes the identifiers produced by auto_identifiers to be pure ASCII. Accents are stripped off of accented Latin letters, and non-Latin letters are omitted.</p> <h3>Extension: gfm_auto_identifiers</h3>
<p>Changes the algorithm used by auto_identifiers to conform to GitHub’s method. Spaces are converted to dashes (-), uppercase characters to lowercase characters, and punctuation characters other than - and _ are removed. Emojis are replaced by their names.</p> <h3>Math Input</h3>
<p>The extensions tex_math_dollars, tex_math_gfm, tex_math_single_backslash, and tex_math_double_backslash are described in the section about Pandoc’s Markdown.</p>
<p>However, they can also be used with HTML input. This is handy for reading web pages formatted using MathJax, for example.</p> <h3>Raw HTML/TeX</h3>
<p>The following extensions are described in more detail in their respective sections of Pandoc’s Markdown:</p>
<ul> <li>raw_html allows HTML elements which are not representable in pandoc’s AST to be parsed as raw HTML. By default, this is disabled for HTML input.</li> <li>raw_tex allows raw LaTeX, TeX, and ConTeXt to be included in a document. This extension can be enabled/disabled for the following formats (in addition to markdown):</li>
</ul> <dl> 
<dt>input formats</dt> 
<dd>latex, textile, html (environments, \ref, and \eqref only), ipynb</dd> 
<dt>output formats</dt> 
<dd>textile, commonmark</dd>
</dl>
<p>Note: as applied to ipynb, raw_html and raw_tex affect not only raw TeX in Markdown cells, but data with mime type text/html in output cells. Since the ipynb reader attempts to preserve the richest possible outputs when several options are given, you will get best results if you disable raw_html and raw_tex when converting to formats like docx which don’t allow raw html or tex.</p> <ul> <li>native_divs causes HTML div elements to be parsed as native pandoc Div blocks. If you want them to be parsed as raw HTML, use -f html-native_divs+raw_html.</li> <li>native_spans causes HTML span elements to be parsed as native pandoc Span inlines. If you want them to be parsed as raw HTML, use -f html-native_spans+raw_html. If you want to drop all divs and spans when converting HTML to Markdown, you can use pandoc -f html-native_divs-native_spans -t markdown.</li>
</ul> <h3>Literate Haskell support</h3> <h3>Extension: literate_haskell</h3>
<p>Treat the document as literate Haskell source.</p>
<p>This extension can be enabled/disabled for the following formats:</p>
<dl> 
<dt>input formats</dt> 
<dd>markdown, rst, latex</dd> 
<dt>output formats</dt> 
<dd>markdown, rst, latex, html</dd>
</dl>
<p>If you append +lhs (or +literate_haskell) to one of the formats above, pandoc will treat the document as literate Haskell source. This means that</p>
<ul> <li>In Markdown input, “bird track” sections will be parsed as Haskell code rather than block quotations. Text between \begin{code} and \end{code} will also be treated as Haskell code. For ATX-style headings the character `=' will be used instead of `#'.</li> <li>In Markdown output, code blocks with classes haskell and literate will be rendered using bird tracks, and block quotations will be indented one space, so they will not be treated as Haskell code. In addition, headings will be rendered setext-style (with underlines) rather than ATX-style (with `#' characters). (This is because ghc treats `#' characters in column 1 as introducing line numbers.)</li> <li>In restructured text input, “bird track” sections will be parsed as Haskell code.</li> <li>In restructured text output, code blocks with class haskell will be rendered using bird tracks.</li> <li>In LaTeX input, text in code environments will be parsed as Haskell code.</li> <li>In LaTeX output, code blocks with class haskell will be rendered inside code environments.</li> <li>In HTML output, code blocks with class haskell will be rendered with class literatehaskell and bird tracks.</li>
</ul>
<p>Examples:</p>
<dl> 
 
<dd> <pre>pandoc -f markdown+lhs -t html
    </pre> </dd>
</dl>
<p>reads literate Haskell source formatted with Markdown conventions and writes ordinary HTML (without bird tracks).</p>
<dl> 
 
<dd> <pre>pandoc -f markdown+lhs -t html+lhs
    </pre> </dd>
</dl>
<p>writes HTML with the Haskell code in bird tracks, so it can be copied and pasted as literate Haskell source.</p>
<p>Note that GHC expects the bird tracks in the first column, so indented literate code blocks (e.g. inside an itemized environment) will not be picked up by the Haskell compiler.</p> <h3>Other extensions</h3> <h3>Extension: empty_paragraphs</h3>
<p>Allows empty paragraphs. By default empty paragraphs are omitted.</p>
<p>This extension can be enabled/disabled for the following formats:</p>
<dl> 
<dt>input formats</dt> 
<dd>docx, html</dd> 
<dt>output formats</dt> 
<dd>docx, odt, opendocument, html, latex</dd>
</dl> <h3>Extension: native_numbering</h3>
<p>Enables numbering of figures and tables via counter fields specific to the target format. This extension can be enabled/disabled for the following formats:</p>
<dl> 
<dt>output formats</dt> 
<dd>odt, opendocument, docx</dd>
</dl>
<p>If this extension is not enabled, tables and figures in these formats will not be numbered.</p> <h3>Extension: xrefs_name</h3>
<p>Links to headings, figures and tables inside the document are substituted with cross-references that will use the name or caption of the referenced item. The original link text is replaced once the generated document is refreshed. This extension can be combined with xrefs_number in which case numbers will appear before the name.</p>
<p>Text in cross-references is only made consistent with the referenced item once the document has been refreshed.</p>
<p>This extension can be enabled/disabled for the following formats:</p>
<dl> 
<dt>output formats</dt> 
<dd>odt, opendocument</dd>
</dl> <h3>Extension: xrefs_number</h3>
<p>Links to headings, figures and tables inside the document are substituted with cross-references that will use the number of the referenced item. The original link text is discarded. This extension can be combined with xrefs_name in which case the name or caption numbers will appear after the number.</p>
<p>For the xrefs_number to be useful heading numbers must be enabled in the generated document, also table and figure captions must be enabled using for example the native_numbering extension.</p>
<p>Numbers in cross-references are only visible in the final document once it has been refreshed.</p>
<p>This extension can be enabled/disabled for the following formats:</p>
<dl> 
<dt>output formats</dt> 
<dd>odt, opendocument</dd>
</dl> <h3>Extension: styles</h3>
<p>When converting from docx, add custom-styles attributes for all docx styles, regardless of whether pandoc understands the meanings of these styles. Because attributes cannot be added directly to paragraphs or text in the pandoc AST, paragraph styles will cause Divs to be created and character styles will cause Spans to be created to hold the attributes. (Table styles will be added to the Table elements directly.) This extension can be used with docx custom styles.</p>
<dl> 
<dt>input formats</dt> 
<dd>docx</dd>
</dl> <h3>Extension: amuse</h3>
<p>In the muse input format, this enables Text::Amuse extensions to Emacs Muse markup.</p> <h3>Extension: raw_markdown</h3>
<p>In the ipynb input format, this causes Markdown cells to be included as raw Markdown blocks (allowing lossless round-tripping) rather than being parsed. Use this only when you are targeting ipynb or a Markdown-based output format.</p> <h3>Extension: citations (typst)</h3>
<p>When the citations extension is enabled in typst (as it is by default), typst citations will be parsed as native pandoc citations, and native pandoc citations will be rendered as typst citations.</p> <h3>Extension: citations (org)</h3>
<p>When the citations extension is enabled in org, org-cite and org-ref style citations will be parsed as native pandoc citations, and org-cite citations will be used to render native pandoc citations.</p> <h3>Extension: citations (docx)</h3>
<p>When citations is enabled in docx, citations inserted by Zotero or Mendeley or EndNote plugins will be parsed as native pandoc citations. (Otherwise, the formatted citations generated by the bibliographic software will be parsed as regular text.)</p> <h3>Extension: fancy_lists (org)</h3>
<p>Some aspects of Pandoc’s Markdown fancy lists are also accepted in org input, mimicking the option org-list-allow-alphabetical in Emacs. As in Org Mode, enabling this extension allows lowercase and uppercase alphabetical markers for ordered lists to be parsed in addition to arabic ones. Note that for Org, this does not include roman numerals or the # placeholder that are enabled by the extension in Pandoc’s Markdown.</p> <h3>Extension: element_citations</h3>
<p>In the jats output formats, this causes reference items to be replaced with &lt;element-citation&gt; elements. These elements are not influenced by CSL styles, but all information on the item is included in tags.</p> <h3>Extension: ntb</h3>
<p>In the context output format this enables the use of Natural Tables (TABLE) instead of the default Extreme Tables (xtables). Natural tables allow more fine-grained global customization but come at a performance penalty compared to extreme tables.</p> <h3>Extension: smart_quotes (org)</h3>
<p>Interpret straight quotes as curly quotes during parsing. When <i>writing</i> Org, then the smart_quotes extension has the reverse effect: what would have been curly quotes comes out straight.</p>
<p>This extension is implied if smart is enabled.</p> <h3>Extension: special_strings (org)</h3>
<p>Interpret --- as em-dashes, -- as en-dashes, \- as shy hyphen, and ... as ellipses.</p>
<p>This extension is implied if smart is enabled.</p> <h3>Extension: tagging</h3>
<p>Enabling this extension with context output will produce markup suitable for the production of tagged PDFs. This includes additional markers for paragraphs and alternative markup for emphasized text. The emphasis-command template variable is set if the extension is enabled.</p> <h2>PANDOC’S MARKDOWN</h2>
<p>Pandoc understands an extended and slightly revised version of John Gruber’s Markdown syntax. This document explains the syntax, noting differences from original Markdown. Except where noted, these differences can be suppressed by using the markdown_strict format instead of markdown. Extensions can be enabled or disabled to specify the behavior more granularly. They are described in the following. See also Extensions above, for extensions that work also on other formats.</p> <h3>Philosophy</h3>
<p>Markdown is designed to be easy to write, and, even more importantly, easy to read:</p> <p>A Markdown-formatted document should be publishable as-is, as plain text, without looking like it’s been marked up with tags or formatting instructions.</p>
<p>– John Gruber</p> <p>This principle has guided pandoc’s decisions in finding syntax for tables, footnotes, and other extensions.</p>
<p>There is, however, one respect in which pandoc’s aims are different from the original aims of Markdown. Whereas Markdown was originally designed with HTML generation in mind, pandoc is designed for multiple output formats. Thus, while pandoc allows the embedding of raw HTML, it discourages it, and provides other, non-HTMLish ways of representing important document elements like definition lists, tables, mathematics, and footnotes.</p> <h3>Paragraphs</h3>
<p>A paragraph is one or more lines of text followed by one or more blank lines. Newlines are treated as spaces, so you can reflow your paragraphs as you like. If you need a hard line break, put two or more spaces at the end of a line.</p> <h3>Extension: escaped_line_breaks</h3>
<p>A backslash followed by a newline is also a hard line break. Note: in multiline and grid table cells, this is the only way to create a hard line break, since trailing spaces in the cells are ignored.</p> <h3>Headings</h3>
<p>There are two kinds of headings: Setext and ATX.</p> <h3>Setext-style headings</h3>
<p>A setext-style heading is a line of text “underlined” with a row of = signs (for a level-one heading) or - signs (for a level-two heading):</p>
<dl> 
 
<dd> <pre>A level-one heading
===================
A level-two heading
-------------------
    </pre> </dd>
</dl>
<p>The heading text can contain inline formatting, such as emphasis (see Inline formatting, below).</p> <h3>ATX-style headings</h3>
<p>An ATX-style heading consists of one to six # signs and a line of text, optionally followed by any number of # signs. The number of # signs at the beginning of the line is the heading level:</p>
<dl> 
 
<dd> <pre>## A level-two heading
### A level-three heading ###
    </pre> </dd>
</dl>
<p>As with setext-style headings, the heading text can contain formatting:</p>
<dl> 
 
<dd> <pre># A level-one heading with a [link](/url) and *emphasis*
    </pre> </dd>
</dl> <h3>Extension: blank_before_header</h3>
<p>Original Markdown syntax does not require a blank line before a heading. Pandoc does require this (except, of course, at the beginning of the document). The reason for the requirement is that it is all too easy for a # to end up at the beginning of a line by accident (perhaps through line wrapping). Consider, for example:</p>
<dl> 
 
<dd> <pre>I like several of their flavors of ice cream:
#22, for example, and #5.
    </pre> </dd>
</dl> <h3>Extension: space_in_atx_header</h3>
<p>Many Markdown implementations do not require a space between the opening #s of an ATX heading and the heading text, so that #5 bolt and #hashtag count as headings. With this extension, pandoc does require the space.</p> <h3>Heading identifiers</h3>
<p>See also the auto_identifiers extension above.</p> <h3>Extension: header_attributes</h3>
<p>Headings can be assigned attributes using this syntax at the end of the line containing the heading text:</p>
<dl> 
 
<dd> <pre>{#identifier .class .class key=value key=value}
    </pre> </dd>
</dl>
<p>Thus, for example, the following headings will all be assigned the identifier foo:</p>
<dl> 
 
<dd> <pre># My heading {#foo}
## My heading ##    {#foo}
My other heading   {#foo}
---------------
    </pre> </dd>
</dl>
<p>(This syntax is compatible with PHP Markdown Extra.)</p>
<p>Note that although this syntax allows assignment of classes and key/value attributes, writers generally don’t use all of this information. Identifiers, classes, and key/value attributes are used in HTML and HTML-based formats such as EPUB and slidy. Identifiers are used for labels and link anchors in the LaTeX, ConTeXt, Textile, Jira markup, and AsciiDoc writers.</p>
<p>Headings with the class unnumbered will not be numbered, even if --number-sections is specified. A single hyphen (-) in an attribute context is equivalent to .unnumbered, and preferable in non-English documents. So,</p>
<dl> 
 
<dd> <pre># My heading {-}
    </pre> </dd>
</dl>
<p>is just the same as</p>
<dl> 
 
<dd> <pre># My heading {.unnumbered}
    </pre> </dd>
</dl>
<p>If the unlisted class is present in addition to unnumbered, the heading will not be included in a table of contents. (Currently this feature is only implemented for certain formats: those based on LaTeX and HTML, PowerPoint, and RTF.)</p> <h3>Extension: implicit_header_references</h3>
<p>Pandoc behaves as if reference links have been defined for each heading. So, to link to a heading</p>
<dl> 
 
<dd> <pre># Heading identifiers in HTML
    </pre> </dd>
</dl>
<p>you can simply write</p>
<dl> 
 
<dd> <pre>[Heading identifiers in HTML]
    </pre> </dd>
</dl>
<p>or</p>
<dl> 
 
<dd> <pre>[Heading identifiers in HTML][]
    </pre> </dd>
</dl>
<p>or</p>
<dl> 
 
<dd> <pre>[the section on heading identifiers][heading identifiers in
HTML]
    </pre> </dd>
</dl>
<p>instead of giving the identifier explicitly:</p>
<dl> 
 
<dd> <pre>[Heading identifiers in HTML](#heading-identifiers-in-html)
    </pre> </dd>
</dl>
<p>If there are multiple headings with identical text, the corresponding reference will link to the first one only, and you will need to use explicit links to link to the others, as described above.</p>
<p>Like regular reference links, these references are case-insensitive.</p>
<p>Explicit link reference definitions always take priority over implicit heading references. So, in the following example, the link will point to bar, not to #foo:</p>
<dl> 
 
<dd> <pre># Foo
[foo]: bar
See [foo]
    </pre> </dd>
</dl> <h3>Block quotations</h3>
<p>Markdown uses email conventions for quoting blocks of text. A block quotation is one or more paragraphs or other block elements (such as lists or headings), with each line preceded by a &gt; character and an optional space. (The &gt; need not start at the left margin, but it should not be indented more than three spaces.)</p>
<dl> 
 
<dd> <pre>&gt; This is a block quote. This
&gt; paragraph has two lines.
&gt;
&gt; 1. This is a list inside a block quote.
&gt; 2. Second item.
    </pre> </dd>
</dl>
<p>A “lazy” form, which requires the &gt; character only on the first line of each block, is also allowed:</p>
<dl> 
 
<dd> <pre>&gt; This is a block quote. This
paragraph has two lines.
&gt; 1. This is a list inside a block quote.
2. Second item.
    </pre> </dd>
</dl>
<p>Among the block elements that can be contained in a block quote are other block quotes. That is, block quotes can be nested:</p>
<dl> 
 
<dd> <pre>&gt; This is a block quote.
&gt;
&gt; &gt; A block quote within a block quote.
    </pre> </dd>
</dl>
<p>If the &gt; character is followed by an optional space, that space will be considered part of the block quote marker and not part of the indentation of the contents. Thus, to put an indented code block in a block quote, you need five spaces after the &gt;:</p>
<dl> 
 
<dd> <pre>&gt;     code
    </pre> </dd>
</dl> <h3>Extension: blank_before_blockquote</h3>
<p>Original Markdown syntax does not require a blank line before a block quote. Pandoc does require this (except, of course, at the beginning of the document). The reason for the requirement is that it is all too easy for a &gt; to end up at the beginning of a line by accident (perhaps through line wrapping). So, unless the markdown_strict format is used, the following does not produce a nested block quote in pandoc:</p>
<dl> 
 
<dd> <pre>&gt; This is a block quote.
&gt;&gt; Not nested, since `blank_before_blockquote` is enabled by default
    </pre> </dd>
</dl> <h3>Verbatim (code) blocks</h3> <h3>Indented code blocks</h3>
<p>A block of text indented four spaces (or one tab) is treated as verbatim text: that is, special characters do not trigger special formatting, and all spaces and line breaks are preserved. For example,</p>
<dl> 
 
<dd> <pre>    if (a &gt; 3) {
      moveShip(5 * gravity, DOWN);
    }
    </pre> </dd>
</dl>
<p>The initial (four space or one tab) indentation is not considered part of the verbatim text, and is removed in the output.</p>
<p>Note: blank lines in the verbatim text need not begin with four spaces.</p> <h3>Fenced code blocks</h3> <h3>Extension: fenced_code_blocks</h3>
<p>In addition to standard indented code blocks, pandoc supports <i>fenced</i> code blocks. These begin with a row of three or more tildes (~) and end with a row of tildes that must be at least as long as the starting row. Everything between these lines is treated as code. No indentation is necessary:</p>
<dl> 
 
<dd> <pre>~~~~~~~
if (a &gt; 3) {
  moveShip(5 * gravity, DOWN);
}
~~~~~~~
    </pre> </dd>
</dl>
<p>Like regular code blocks, fenced code blocks must be separated from surrounding text by blank lines.</p>
<p>If the code itself contains a row of tildes or backticks, just use a longer row of tildes or backticks at the start and end:</p>
<dl> 
 
<dd> <pre>~~~~~~~~~~~~~~~~
~~~~~~~~~~
code including tildes
~~~~~~~~~~
~~~~~~~~~~~~~~~~
    </pre> </dd>
</dl> <h3>Extension: backtick_code_blocks</h3>
<p>Same as fenced_code_blocks, but uses backticks (`) instead of tildes (~).</p> <h3>Extension: fenced_code_attributes</h3>
<p>Optionally, you may attach attributes to fenced or backtick code block using this syntax:</p>
<dl> 
 
<dd> <pre>~~~~ {#mycode .haskell .numberLines startFrom=&quot;100&quot;}
qsort []     = []
qsort (x:xs) = qsort (filter (&lt; x) xs) ++ [x] ++
               qsort (filter (&gt;= x) xs)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    </pre> </dd>
</dl>
<p>Here mycode is an identifier, haskell and numberLines are classes, and startFrom is an attribute with value 100. Some output formats can use this information to do syntax highlighting. Currently, the only output formats that use this information are HTML, LaTeX, Docx, Ms, and PowerPoint. If highlighting is supported for your output format and language, then the code block above will appear highlighted, with numbered lines. (To see which languages are supported, type pandoc --list-highlight-languages.) Otherwise, the code block above will appear as follows:</p>
<dl> 
 
<dd> <pre>&lt;pre id=&quot;mycode&quot; class=&quot;haskell numberLines&quot; startFrom=&quot;100&quot;&gt;
  &lt;code&gt;
  ...
  &lt;/code&gt;
&lt;/pre&gt;
    </pre> </dd>
</dl>
<p>The numberLines (or number-lines) class will cause the lines of the code block to be numbered, starting with 1 or the value of the startFrom attribute. The lineAnchors (or line-anchors) class will cause the lines to be clickable anchors in HTML output.</p>
<p>A shortcut form can also be used for specifying the language of the code block:</p>
<dl> 
 
<dd> <pre>```haskell
qsort [] = []
```
    </pre> </dd>
</dl>
<p>This is equivalent to:</p>
<dl> 
 
<dd> <pre>``` {.haskell}
qsort [] = []
```
    </pre> </dd>
</dl>
<p>This shortcut form may be combined with attributes:</p>
<dl> 
 
<dd> <pre>```haskell {.numberLines}
qsort [] = []
```
    </pre> </dd>
</dl>
<p>Which is equivalent to:</p>
<dl> 
 
<dd> <pre>``` {.haskell .numberLines}
qsort [] = []
```
    </pre> </dd>
</dl>
<p>If the fenced_code_attributes extension is disabled, but input contains class attribute(s) for the code block, the first class attribute will be printed after the opening fence as a bare word.</p>
<p>To prevent all highlighting, use the --syntax-highlighting=none option. To set the highlighting style or method, use --syntax-highlighting. For more information on highlighting, see Syntax highlighting, below.</p> <h3>Line blocks</h3> <h3>Extension: line_blocks</h3>
<p>A line block is a sequence of lines beginning with a vertical bar (|) followed by a space. The division into lines will be preserved in the output, as will any leading spaces; otherwise, the lines will be formatted as Markdown. This is useful for verse and addresses:</p>
<dl> 
 
<dd> <pre>| The limerick packs laughs anatomical
| In space that is quite economical.
|    But the good ones I've seen
|    So seldom are clean
| And the clean ones so seldom are comical
| 200 Main St.
| Berkeley, CA 94718
    </pre> </dd>
</dl>
<p>The lines can be hard-wrapped if needed, but the continuation line must begin with a space.</p>
<dl> 
 
<dd> <pre>| The Right Honorable Most Venerable and Righteous Samuel L.
  Constable, Jr.
| 200 Main St.
| Berkeley, CA 94718
    </pre> </dd>
</dl>
<p>Inline formatting (such as emphasis) is allowed in the content (though it can’t cross line boundaries). Block-level formatting (such as block quotes or lists) is not recognized.</p>
<p>This syntax is borrowed from reStructuredText.</p> <h3>Lists</h3> <h3>Bullet lists</h3>
<p>A bullet list is a list of bulleted list items. A bulleted list item begins with a bullet (*, +, or -). Here is a simple example:</p>
<dl> 
 
<dd> <pre>* one
* two
* three
    </pre> </dd>
</dl>
<p>This will produce a “compact” list. If you want a “loose” list, in which each item is formatted as a paragraph, put spaces between the items:</p>
<dl> 
 
<dd> <pre>* one
* two
* three
    </pre> </dd>
</dl>
<p>The bullets need not be flush with the left margin; they may be indented one, two, or three spaces. The bullet must be followed by whitespace.</p>
<p>List items look best if subsequent lines are flush with the first line (after the bullet):</p>
<dl> 
 
<dd> <pre>* here is my first
  list item.
* and my second.
    </pre> </dd>
</dl>
<p>But Markdown also allows a “lazy” format:</p>
<dl> 
 
<dd> <pre>* here is my first
list item.
* and my second.
    </pre> </dd>
</dl> <h3>Block content in list items</h3>
<p>A list item may contain multiple paragraphs and other block-level content. However, subsequent paragraphs must be preceded by a blank line and indented to line up with the first non-space content after the list marker.</p>
<dl> 
 
<dd> <pre>  * First paragraph.
    Continued.
  * Second paragraph. With a code block, which must be indented
    eight spaces:
        { code }
    </pre> </dd>
</dl>
<p>Exception: if the list marker is followed by an indented code block, which must begin 5 spaces after the list marker, then subsequent paragraphs must begin two columns after the last character of the list marker:</p>
<dl> 
 
<dd> <pre>*     code
  continuation paragraph
    </pre> </dd>
</dl>
<p>List items may include other lists. In this case the preceding blank line is optional. The nested list must be indented to line up with the first non-space character after the list marker of the containing list item.</p>
<dl> 
 
<dd> <pre>* fruits
  + apples
    - macintosh
    - red delicious
  + pears
  + peaches
* vegetables
  + broccoli
  + chard
    </pre> </dd>
</dl>
<p>As noted above, Markdown allows you to write list items “lazily,” instead of indenting continuation lines. However, if there are multiple paragraphs or other blocks in a list item, the first line of each must be indented.</p>
<dl> 
 
<dd> <pre>+ A lazy, lazy, list
item.
+ Another one; this looks
bad but is legal.
    Second paragraph of second
list item.
    </pre> </dd>
</dl> <h3>Ordered lists</h3>
<p>Ordered lists work just like bulleted lists, except that the items begin with enumerators rather than bullets.</p>
<p>In original Markdown, enumerators are decimal numbers followed by a period and a space. The numbers themselves are ignored, so there is no difference between this list:</p>
<dl> 
 
<dd> <pre>1.  one
2.  two
3.  three
    </pre> </dd>
</dl>
<p>and this one:</p>
<dl> 
 
<dd> <pre>5.  one
7.  two
1.  three
    </pre> </dd>
</dl> <h3>Extension: fancy_lists</h3>
<p>Unlike original Markdown, pandoc allows ordered list items to be marked with uppercase and lowercase letters and roman numerals, in addition to Arabic numerals. List markers may be enclosed in parentheses or followed by a single right-parenthesis or period. They must be separated from the text that follows by at least one space, and, if the list marker is a capital letter with a period, by at least two spaces.</p>
<p>The fancy_lists extension also allows `#' to be used as an ordered list marker in place of a numeral:</p>
<dl> 
 
<dd> <pre>#. one
#. two
    </pre> </dd>
</dl>
<p>Note: the `#' ordered list marker doesn’t work with commonmark.</p>
<p>As with commonmark, ordered sublists must start with 1 or the equivalent (e.g., i or a). This helps avoid unintentional lists caused by things like parenthesized dates.</p> <h3>Extension: startnum</h3>
<p>Pandoc also pays attention to the type of list marker used, and to the starting number, and both of these are preserved where possible in the output format. Thus, the following yields a list with numbers followed by a single parenthesis, starting with 9, and a sublist with lowercase roman numerals:</p>
<dl> 
 
<dd> <pre> 9)  Ninth
10)  Tenth
11)  Eleventh
       i. subone
      ii. subtwo
     iii. subthree
    </pre> </dd>
</dl>
<p>Pandoc will start a new list each time a different type of list marker is used. So, the following will create three lists:</p>
<dl> 
 
<dd> <pre>(2) Two
(5) Three
1.  Four
*   Five
    </pre> </dd>
</dl>
<p>If default list markers are desired, use #.:</p>
<dl> 
 
<dd> <pre>#.  one
#.  two
#.  three
    </pre> </dd>
</dl> <h3>Extension: task_lists</h3>
<p>Pandoc supports task lists, using the syntax of GitHub-Flavored Markdown.</p>
<dl> 
 
<dd> <pre>- [ ] an unchecked task list item
- [x] checked item
    </pre> </dd>
</dl> <h3>Definition lists</h3> <h3>Extension: definition_lists</h3>
<p>Pandoc supports definition lists, using the syntax of PHP Markdown Extra with some extensions.</p>
<dl> 
 
<dd> <pre>Term 1
:   Definition 1
Term 2 with *inline markup*
:   Definition 2
        { some code, part of Definition 2 }
    Third paragraph of definition 2.
    </pre> </dd>
</dl>
<p>Each term must fit on one line, which may optionally be followed by a blank line, and must be followed by one or more definitions. A definition begins with a colon or tilde, which may be indented one or two spaces.</p>
<p>A term may have multiple definitions, and each definition may consist of one or more indented block elements (paragraph, code block, list, etc.). The blocks in the definition should be indented to the column of the first non-space content after the : or ~ marker, or (if the four_space_rule extension is enabled) four spaces or one tab stop. As with other Markdown lists, you can “lazily” omit indentation in paragraph continuation lines:</p>
<dl> 
 
<dd> <pre>Term 1
: Definition
with lazy continuation.
  Second paragraph of the definition.
    </pre> </dd>
</dl>
<p>If you leave space before the definition (as in the example above), the text of the definition will be treated as a paragraph. In some output formats, this will mean greater spacing between term/definition pairs. For a more compact definition list, omit the space before the definition:</p>
<dl> 
 
<dd> <pre>Term 1
  ~ Definition 1
Term 2
  ~ Definition 2a
  ~ Definition 2b
    </pre> </dd>
</dl>
<p>Note that space between items in a definition list is required.</p> <h3>Numbered example lists</h3> <h3>Extension: example_lists</h3>
<p>The special list marker @ can be used for sequentially numbered examples. The first list item with a @ marker will be numbered `1', the next `2', and so on, throughout the document. The numbered examples need not occur in a single list; each new list using @ will take up where the last stopped. So, for example:</p>
<dl> 
 
<dd> <pre>(@)  My first example will be numbered (1).
(@)  My second example will be numbered (2).
Explanation of examples.
(@)  My third example will be numbered (3).
    </pre> </dd>
</dl>
<p>Numbered examples can be labeled and referred to elsewhere in the document:</p>
<dl> 
 
<dd> <pre>(@good)  This is a good example.
As (@good) illustrates, ...
    </pre> </dd>
</dl>
<p>The label can be any string of alphanumeric characters, underscores, or hyphens.</p>
<p>Continuation paragraphs in example lists must always be indented four spaces, regardless of the length of the list marker. That is, example lists always behave as if the four_space_rule extension is set. This is because example labels tend to be long, and indenting content to the first non-space character after the label would be awkward.</p>
<p>You can repeat an earlier numbered example by re-using its label:</p>
<dl> 
 
<dd> <pre>(@foo) Sample sentence.
Intervening text...
This theory can explain the case we saw earlier (repeated):
(@foo) Sample sentence.
    </pre> </dd>
</dl>
<p>This only works reliably, though, if the repeated item is in a list by itself, because each numbered example list will be numbered continuously from its starting number.</p>
<p>In a longer (book-length) work, one might need to reset the example list counter at the beginning of each chapter. One can do that using the following syntax:</p>
<dl> 
 
<dd> <pre>(1@foo) This item will be numbered 1, and subsequent example
    list items will be numbered 2, 3, etc.
    </pre> </dd>
</dl>
<p>Any number may be used instead of 1. Note that if there are several example list items in a row, the number only has an effect if placed on the first of them.</p> <h3>Ending a list</h3>
<p>What if you want to put an indented code block after a list?</p>
<dl> 
 
<dd> <pre>-   item one
-   item two
    { my code block }
    </pre> </dd>
</dl>
<p>Trouble! Here pandoc (like other Markdown implementations) will treat { my code block } as the second paragraph of item two, and not as a code block.</p>
<p>To “cut off” the list after item two, you can insert some non-indented content, like an HTML comment, which won’t produce visible output in any format:</p>
<dl> 
 
<dd> <pre>-   item one
-   item two
&lt;!-- end of list --&gt;
    { my code block }
    </pre> </dd>
</dl>
<p>You can use the same trick if you want two consecutive lists instead of one big list:</p>
<dl> 
 
<dd> <pre>1.  one
2.  two
3.  three
&lt;!-- --&gt;
1.  uno
2.  dos
3.  tres
    </pre> </dd>
</dl> <h3>Horizontal rules</h3>
<p>A line containing a row of three or more *, -, or _ characters (optionally separated by spaces) produces a horizontal rule:</p>
<dl> 
 
<dd> <pre>*  *  *  *
---------------
    </pre> </dd>
</dl>
<p>We strongly recommend that horizontal rules be separated from surrounding text by blank lines. If a horizontal rule is not followed by a blank line, pandoc may try to interpret the lines that follow as a YAML metadata block or a table.</p> <h3>Tables</h3>
<p>Four kinds of tables may be used. The first three kinds (simple, multiline, and grid) require lining up columns and thus presuppose the use of a fixed-width font, such as Courier. The fourth kind (pipe tables) can be used with proportionally spaced fonts, as it does not require lining up columns.</p> <h3>Extension: table_captions</h3>
<p>A caption may optionally be provided with all 4 kinds of tables (as illustrated in the examples below). A caption is a paragraph beginning with the string Table: (or table: or just :), which will be stripped off. It may appear either before or after the table.</p> <h3>Extension: simple_tables</h3>
<p>Simple tables look like this:</p>
<dl> 
 
<dd> <pre>  Right     Left     Center     Default
-------     ------ ----------   -------
     12     12        12            12
    123     123       123          123
      1     1          1             1
Table:  Demonstration of simple table syntax.
    </pre> </dd>
</dl>
<p>The header and table rows must each fit on one line. Column alignments are determined by the position of the header text relative to the dashed line below it:</p>
<ul> <li>If the dashed line is flush with the header text on the right side but extends beyond it on the left, the column is right-aligned.</li> <li>If the dashed line is flush with the header text on the left side but extends beyond it on the right, the column is left-aligned.</li> <li>If the dashed line extends beyond the header text on both sides, the column is centered.</li> <li>If the dashed line is flush with the header text on both sides, the default alignment is used (in most cases, this will be left).</li>
</ul>
<p>The table must end with a blank line, or a line of dashes followed by a blank line.</p>
<p>The column header row may be omitted, provided a dashed line is used to end the table. For example:</p>
<dl> 
 
<dd> <pre>-------     ------ ----------   -------
     12     12        12             12
    123     123       123           123
      1     1          1              1
-------     ------ ----------   -------
    </pre> </dd>
</dl>
<p>When the header row is omitted, column alignments are determined on the basis of the first line of the table body. So, in the tables above, the columns would be right, left, center, and right aligned, respectively.</p> <h3>Extension: multiline_tables</h3>
<p>Multiline tables allow header and table rows to span multiple lines of text (but cells that span multiple columns or rows of the table are not supported). Here is an example:</p>
<dl> 
 
<dd> <pre>-------------------------------------------------------------
 Centered   Default           Right Left
  Header    Aligned         Aligned Aligned
----------- ------- --------------- -------------------------
   First    row                12.0 Example of a row that
                                    spans multiple lines.
  Second    row                 5.0 Here's another one. Note
                                    the blank line between
                                    rows.
-------------------------------------------------------------
Table: Here's the caption. It, too, may span
multiple lines.
    </pre> </dd>
</dl>
<p>These work like simple tables, but with the following differences:</p>
<ul> <li>They must begin with a row of dashes, before the header text (unless the header row is omitted).</li> <li>They must end with a row of dashes, then a blank line.</li> <li>The rows must be separated by blank lines.</li>
</ul>
<p>In multiline tables, the table parser pays attention to the widths of the columns, and the writers try to reproduce these relative widths in the output. So, if you find that one of the columns is too narrow in the output, try widening it in the Markdown source.</p>
<p>The header may be omitted in multiline tables as well as simple tables:</p>
<dl> 
 
<dd> <pre>----------- ------- --------------- -------------------------
   First    row                12.0 Example of a row that
                                    spans multiple lines.
  Second    row                 5.0 Here's another one. Note
                                    the blank line between
                                    rows.
----------- ------- --------------- -------------------------
: Here's a multiline table without a header.
    </pre> </dd>
</dl>
<p>It is possible for a multiline table to have just one row, but the row should be followed by a blank line (and then the row of dashes that ends the table), or the table may be interpreted as a simple table.</p> <h3>Extension: grid_tables</h3>
<p>Grid tables look like this:</p>
<dl> 
 
<dd> <pre>: Sample grid table.
+---------------+---------------+--------------------+
| Fruit         | Price         | Advantages         |
+===============+===============+====================+
| Bananas       | $1.34         | - built-in wrapper |
|               |               | - bright color     |
+---------------+---------------+--------------------+
| Oranges       | $2.10         | - cures scurvy     |
|               |               | - tasty            |
+---------------+---------------+--------------------+
    </pre> </dd>
</dl>
<p>The row of =s separates the header from the table body, and can be omitted for a headerless table. The cells of grid tables may contain arbitrary block elements (multiple paragraphs, code blocks, lists, etc.).</p>
<p>Cells can span multiple columns or rows:</p>
<dl> 
 
<dd> <pre>+---------------------+----------+
| Property            | Earth    |
+=============+=======+==========+
|             | min   | -89.2 °C |
| Temperature +-------+----------+
| 1961-1990   | mean  | 14 °C    |
|             +-------+----------+
|             | max   | 56.7 °C  |
+-------------+-------+----------+
    </pre> </dd>
</dl>
<p>A table header may contain more than one row:</p>
<dl> 
 
<dd> <pre>+---------------------+-----------------------+
| Location            | Temperature 1961-1990 |
|                     | in degree Celsius     |
|                     +-------+-------+-------+
|                     | min   | mean  | max   |
+=====================+=======+=======+=======+
| Antarctica          | -89.2 | N/A   | 19.8  |
+---------------------+-------+-------+-------+
| Earth               | -89.2 | 14    | 56.7  |
+---------------------+-------+-------+-------+
    </pre> </dd>
</dl>
<p>Alignments can be specified as with pipe tables, by putting colons at the boundaries of the separator line after the header:</p>
<dl> 
 
<dd> <pre>+---------------+---------------+--------------------+
| Right         | Left          | Centered           |
+==============:+:==============+:==================:+
| Bananas       | $1.34         | built-in wrapper   |
+---------------+---------------+--------------------+
    </pre> </dd>
</dl>
<p>For headerless tables, the colons go on the top line instead:</p>
<dl> 
 
<dd> <pre>+--------------:+:--------------+:------------------:+
| Right         | Left          | Centered           |
+---------------+---------------+--------------------+
    </pre> </dd>
</dl>
<p>A table foot can be defined by enclosing it with separator lines that use = instead of -:</p>
<dl> 
 
<dd> <pre> +---------------+---------------+
 | Fruit         | Price         |
 +===============+===============+
 | Bananas       | $1.34         |
 +---------------+---------------+
 | Oranges       | $2.10         |
 +===============+===============+
 | Sum           | $3.44         |
 +===============+===============+
    </pre> </dd>
</dl>
<p>The foot must always be placed at the very bottom of the table.</p>
<p>Grid tables can be created easily using Emacs’ table-mode (M-x table-insert).</p> <h3>Extension: pipe_tables</h3>
<p>Pipe tables look like this:</p>
<dl> 
 
<dd> <pre>| Right | Left | Default | Center |
|------:|:-----|---------|:------:|
|   12  |  12  |    12   |    12  |
|  123  |  123 |   123   |   123  |
|    1  |    1 |     1   |     1  |
  : Demonstration of pipe table syntax.
    </pre> </dd>
</dl>
<p>The syntax is identical to PHP Markdown Extra tables. The beginning and ending pipe characters are optional, but pipes are required between all columns. The colons indicate column alignment as shown. The header cannot be omitted. To simulate a headerless table, include a header with blank cells.</p>
<p>Since the pipes indicate column boundaries, columns need not be vertically aligned, as they are in the above example. So, this is a perfectly legal (though ugly) pipe table:</p>
<dl> 
 
<dd> <pre>fruit| price
-----|-----:
apple|2.05
pear|1.37
orange|3.09
    </pre> </dd>
</dl>
<p>The cells of pipe tables cannot contain block elements like paragraphs and lists, and cannot span multiple lines. If any line of the Markdown source is longer than the column width (see --columns), then the table will take up the full text width and the cell contents will wrap, with the relative cell widths determined by the number of dashes in the line separating the table header from the table body. (For example ---|- would make the first column 3/4 and the second column 1/4 of the full text width.) On the other hand, if no lines are wider than column width, then cell contents will not be wrapped, and the cells will be sized to their contents.</p>
<p>Note: pandoc also recognizes pipe tables of the following form, as can be produced by Emacs’ orgtbl-mode:</p>
<dl> 
 
<dd> <pre>| One | Two   |
|-----+-------|
| my  | table |
| is  | nice  |
    </pre> </dd>
</dl>
<p>The difference is that + is used instead of |. Other orgtbl features are not supported. In particular, to get non-default column alignment, you’ll need to add colons as above.</p> <h3>Extension: table_attributes</h3>
<p>Attributes may be attached to tables by including them at the end of the caption. (For the syntax, see header_attributes.)</p>
<dl> 
 
<dd> <pre>  : Here's the caption. {#ident .class key=&quot;value&quot;}
    </pre> </dd>
</dl> <h3>Table placement in LaTeX</h3>
<p>By default, pandoc will render tables in LaTeX using the longtable environment. The tables will not “float” and they can span page boundaries. If you prefer standard “floating” tables (which are limited to what can fit on one page), add the float class to the table’s attributes (which can be specified after the caption). Optionally, the latex-placement attribute may be used to pass parameters affecting the float placement:</p>
<dl> 
 
<dd> <pre>: The caption of the table. {#ident .float latex-placement=&quot;ht&quot;}
    </pre> </dd>
</dl>
<p>Note that longtable does not work with two-column layouts, so if you are producing a two-column document using LaTeX, you will need to specify the float class on every table, or use this small Lua filter to add it automatically:</p>
<dl> 
 
<dd> <pre><b>function</b> Table(el)
  el.classes:insert(&quot;float&quot;)
  <b>return</b> el
<b>end</b>
    </pre> </dd>
</dl> <h3>Metadata blocks</h3> <h3>Extension: pandoc_title_block</h3>
<p>If the file begins with a title block</p>
<dl> 
 
<dd> <pre>% title
% author(s) (separated by semicolons)
% date
    </pre> </dd>
</dl>
<p>it will be parsed as bibliographic information, not regular text. (It will be used, for example, in the title of standalone LaTeX or HTML output.) The block may contain just a title, a date and an author, or all three elements. If you want to include an author but no title, or a title and a date but no author, you need a blank line:</p>
<dl> 
 
<dd> <pre>%
% Author
    </pre> </dd> 
 
<dd> <pre>% My title
%
% June 15, 2006
    </pre> </dd>
</dl>
<p>The title may occupy multiple lines, but continuation lines must begin with leading space, thus:</p>
<dl> 
 
<dd> <pre>% My title
  on multiple lines
    </pre> </dd>
</dl>
<p>If a document has multiple authors, the authors may be put on separate lines with leading space, or separated by semicolons, or both. So, all of the following are equivalent:</p>
<dl> 
 
<dd> <pre>% Author One
  Author Two
    </pre> </dd> 
 
<dd> <pre>% Author One; Author Two
    </pre> </dd> 
 
<dd> <pre>% Author One;
  Author Two
    </pre> </dd>
</dl>
<p>The date must fit on one line.</p>
<p>All three metadata fields may contain standard inline formatting (italics, links, footnotes, etc.).</p>
<p>Title blocks will always be parsed, but they will affect the output only when the --standalone (-s) option is chosen. In HTML output, titles will appear twice: once in the document head—this is the title that will appear at the top of the window in a browser—and once at the beginning of the document body. The title in the document head can have an optional prefix attached (--title-prefix or -T option). The title in the body appears as an H1 element with class “title”, so it can be suppressed or reformatted with CSS. If a title prefix is specified with -T and no title block appears in the document, the title prefix will be used by itself as the HTML title.</p>
<p>The man page writer extracts a title, man page section number, and other header and footer information from the title line. The title is assumed to be the first word on the title line, which may optionally end with a (single-digit) section number in parentheses. (There should be no space between the title and the parentheses.) Anything after this is assumed to be additional footer and header text. A single pipe character (|) should be used to separate the footer text from the header text. Thus,</p>
<dl> 
 
<dd> <pre>% PANDOC(1)
    </pre> </dd>
</dl>
<p>will yield a man page with the title PANDOC and section 1.</p>
<dl> 
 
<dd> <pre>% PANDOC(1) Pandoc User Manuals
    </pre> </dd>
</dl>
<p>will also have “Pandoc User Manuals” in the footer.</p>
<dl> 
 
<dd> <pre>% PANDOC(1) Pandoc User Manuals | Version 4.0
    </pre> </dd>
</dl>
<p>will also have “Version 4.0” in the header.</p> <h3>Extension: yaml_metadata_block</h3>
<p>A YAML metadata block is a valid YAML object, delimited by a line of three hyphens (---) at the top and a line of three hyphens (---) or three dots (...) at the bottom. The initial line --- must not be followed by a blank line. A YAML metadata block may occur anywhere in the document, but if it is not at the beginning, it must be preceded by a blank line. (Note that JSON may be used as well, because JSON is a subset of YAML.)</p>
<p>Note that, because of the way pandoc concatenates input files when several are provided, you may also keep the metadata in a separate YAML file and pass it to pandoc as an argument, along with your Markdown files:</p>
<dl> 
 
<dd> <pre>pandoc chap1.md chap2.md chap3.md metadata.yaml -s -o book.html
    </pre> </dd>
</dl>
<p>Just be sure that the YAML file begins with --- and ends with --- or .... Alternatively, you can use the --metadata-file option. Using that approach however, you cannot reference content (like footnotes) from the main Markdown input document.</p>
<p>Metadata will be taken from the fields of the YAML object and added to any existing document metadata. Metadata can contain lists and objects (nested arbitrarily), but all string scalars will be interpreted as Markdown. Fields with names ending in an underscore will be ignored by pandoc. (They may be given a role by external processors.) Field names must not be interpretable as YAML numbers or boolean values (so, for example, yes, True, and 15 cannot be used as field names).</p>
<p>A document may contain multiple metadata blocks. If two metadata blocks attempt to set the same field, the value from the second block will be taken.</p>
<p>Each metadata block is handled internally as an independent YAML document. This means, for example, that any YAML anchors defined in a block cannot be referenced in another block.</p>
<p>When pandoc is used with -t markdown to create a Markdown document, a YAML metadata block will be produced only if the -s/--standalone option is used. All of the metadata will appear in a single block at the beginning of the document.</p>
<p>Note that YAML escaping rules must be followed. Thus, for example, if a title contains a colon, it must be quoted, and if it contains a backslash escape, then it must be ensured that it is not treated as a YAML escape sequence. The pipe character (|) can be used to begin an indented block that will be interpreted literally, without need for escaping. This form is necessary when the field contains blank lines or block-level formatting:</p>
<dl> 
 
<dd> <pre>---
title:  'This is the title: it contains a colon'
author:
- Author One
- Author Two
keywords: [nothing, nothingness]
abstract: |
  This is the abstract.
  It consists of two paragraphs.
...
    </pre> </dd>
</dl>
<p>The literal block after the | must be indented relative to the line containing the |. If it is not, the YAML will be invalid and pandoc will not interpret it as metadata. For an overview of the complex rules governing YAML, see the Wikipedia entry on YAML syntax.</p>
<p>Template variables will be set automatically from the metadata. Thus, for example, in writing HTML, the variable abstract will be set to the HTML equivalent of the Markdown in the abstract field:</p>
<dl> 
 
<dd> <pre>&lt;p&gt;This is the abstract.&lt;/p&gt;
&lt;p&gt;It consists of two paragraphs.&lt;/p&gt;
    </pre> </dd>
</dl>
<p>Variables can contain arbitrary YAML structures, but the template must match this structure. The author variable in the default templates expects a simple list or string, but can be changed to support more complicated structures. The following combination, for example, would add an affiliation to the author if one is given:</p>
<dl> 
 
<dd> <pre>---
title: The document title
author:
- name: Author One
  affiliation: University of Somewhere
- name: Author Two
  affiliation: University of Nowhere
...
    </pre> </dd>
</dl>
<p>To use the structured authors in the example above, you would need a custom template:</p>
<dl> 
 
<dd> <pre>$for(author)$
$if(author.name)$
$author.name$$if(author.affiliation)$ ($author.affiliation$)$endif$
$else$
$author$
$endif$
$endfor$
    </pre> </dd>
</dl>
<p>Raw content to include in the document’s header may be specified using header-includes; however, it is important to mark up this content as raw code for a particular output format, using the raw_attribute extension, or it will be interpreted as Markdown. For example:</p>
<dl> 
 
<dd> <pre>header-includes:
- |
  ```{=latex}
  \let\oldsection\section
  \renewcommand{\section}[1]{\clearpage\oldsection{#1}}
  ```
    </pre> </dd>
</dl>
<p>Note: the yaml_metadata_block extension works not just with markdown but with commonmark (and it is enabled by default in gfm and commonmark_x). However, in commonmark, gfm, and commonmark_x, the following restrictions apply:</p>
<ul> <li>The YAML metadata block must occur at the beginning of the document (and there can be only one). If multiple files are given as arguments to pandoc, only the first can be a YAML metadata block.</li> <li>The leaf nodes of the YAML structure are parsed in isolation from each other and from the rest of the document. So, for example, you can’t use a reference link in these contexts if the link definition is somewhere else in the document.</li>
</ul> <h3>Backslash escapes</h3> <h3>Extension: all_symbols_escapable</h3>
<p>Except inside a code block or inline code, any punctuation or space character preceded by a backslash will be treated literally, even if it would normally indicate formatting. Thus, for example, if one writes</p>
<dl> 
 
<dd> <pre>*\*hello\**
    </pre> </dd>
</dl>
<p>one will get</p>
<dl> 
 
<dd> <pre>&lt;em&gt;*hello*&lt;/em&gt;
    </pre> </dd>
</dl>
<p>instead of</p>
<dl> 
 
<dd> <pre>&lt;strong&gt;hello&lt;/strong&gt;
    </pre> </dd>
</dl>
<p>This rule is easier to remember than original Markdown’s rule, which allows only the following characters to be backslash-escaped:</p>
<dl> 
 
<dd> <pre>\`*_{}[]()&gt;#+-.!
    </pre> </dd>
</dl>
<p>(However, if the markdown_strict format is used, the original Markdown rule will be used.)</p>
<p>A backslash-escaped space is parsed as a nonbreaking space. In TeX output, it will appear as ~. In HTML and XML output, it will appear as a literal unicode nonbreaking space character (note that it will thus actually look “invisible” in the generated HTML source; you can still use the --ascii command-line option to make it appear as an explicit entity).</p>
<p>A backslash-escaped newline (i.e. a backslash occurring at the end of a line) is parsed as a hard line break. It will appear in TeX output as \\ and in HTML as &lt;br /&gt;. This is a nice alternative to Markdown’s “invisible” way of indicating hard line breaks using two trailing spaces on a line.</p>
<p>Backslash escapes do not work in verbatim contexts.</p> <h3>Inline formatting</h3> <h3>Emphasis</h3>
<p>To <i>emphasize</i> some text, surround it with *s or _, like this:</p>
<dl> 
 
<dd> <pre>This text is _emphasized with underscores_, and this
is *emphasized with asterisks*.
    </pre> </dd>
</dl>
<p>Double * or _ produces <b>strong emphasis</b>:</p>
<dl> 
 
<dd> <pre>This is **strong emphasis** and __with underscores__.
    </pre> </dd>
</dl>
<p>A * or _ character surrounded by spaces, or backslash-escaped, will not trigger emphasis:</p>
<dl> 
 
<dd> <pre>This is * not emphasized *, and \*neither is this\*.
    </pre> </dd>
</dl> <h3>Extension: intraword_underscores</h3>
<p>Because _ is sometimes used inside words and identifiers, pandoc does not interpret a _ surrounded by alphanumeric characters as an emphasis marker. If you want to emphasize just part of a word, use *:</p>
<dl> 
 
<dd> <pre>feas*ible*, not feas*able*.
    </pre> </dd>
</dl> <h3>Strikeout</h3> <h3>Extension: strikeout</h3>
<p>To strike out a section of text with a horizontal line, begin and end it with ~~. Thus, for example,</p>
<dl> 
 
<dd> <pre>This ~~is deleted text.~~
    </pre> </dd>
</dl> <h3>Superscripts and subscripts</h3> <h3>Extension: superscript, subscript</h3>
<p>Superscripts may be written by surrounding the superscripted text by ^ characters; subscripts may be written by surrounding the subscripted text by ~ characters. Thus, for example,</p>
<dl> 
 
<dd> <pre>H~2~O is a liquid.  2^10^ is 1024.
    </pre> </dd>
</dl>
<p>The text between ^...^ or ~...~ may not contain spaces or newlines. If the superscripted or subscripted text contains spaces, these spaces must be escaped with backslashes. (This is to prevent accidental superscripting and subscripting through the ordinary use of ~ and ^, and also bad interactions with footnotes.) Thus, if you want the letter P with `a cat' in subscripts, use P~a\ cat~, not P~a cat~.</p> <h3>Verbatim</h3>
<p>To make a short span of text verbatim, put it inside backticks:</p>
<dl> 
 
<dd> <pre>What is the difference between `&gt;&gt;=` and `&gt;&gt;`?
    </pre> </dd>
</dl>
<p>If the verbatim text includes a backtick, use double backticks:</p>
<dl> 
 
<dd> <pre>Here is a literal backtick `` ` ``.
    </pre> </dd>
</dl>
<p>(The spaces after the opening backticks and before the closing backticks will be ignored.)</p>
<p>The general rule is that a verbatim span starts with a string of consecutive backticks (optionally followed by a space) and ends with a string of the same number of backticks (optionally preceded by a space).</p>
<p>Note that backslash-escapes (and other Markdown constructs) do not work in verbatim contexts:</p>
<dl> 
 
<dd> <pre>This is a backslash followed by an asterisk: `\*`.
    </pre> </dd>
</dl> <h3>Extension: inline_code_attributes</h3>
<p>Attributes can be attached to verbatim text, just as with fenced code blocks:</p>
<dl> 
 
<dd> <pre>`&lt;$&gt;`{.haskell}
    </pre> </dd>
</dl> <h3>Underline</h3>
<p>To underline text, use the underline class:</p>
<dl> 
 
<dd> <pre>[Underline]{.underline}
    </pre> </dd>
</dl>
<p>Or, without the bracketed_spans extension (but with native_spans):</p>
<dl> 
 
<dd> <pre>&lt;span class=&quot;underline&quot;&gt;Underline&lt;/span&gt;
    </pre> </dd>
</dl>
<p>This will work in all output formats that support underline.</p> <h3>Small caps</h3>
<p>To write small caps, use the smallcaps class:</p>
<dl> 
 
<dd> <pre>[Small caps]{.smallcaps}
    </pre> </dd>
</dl>
<p>Or, without the bracketed_spans extension:</p>
<dl> 
 
<dd> <pre>&lt;span class=&quot;smallcaps&quot;&gt;Small caps&lt;/span&gt;
    </pre> </dd>
</dl>
<p>For compatibility with other Markdown flavors, CSS is also supported:</p>
<dl> 
 
<dd> <pre>&lt;span style=&quot;font-variant:small-caps;&quot;&gt;Small caps&lt;/span&gt;
    </pre> </dd>
</dl>
<p>This will work in all output formats that support small caps.</p> <h3>Highlighting</h3>
<p>To highlight text, use the mark class:</p>
<dl> 
 
<dd> <pre>[Mark]{.mark}
    </pre> </dd>
</dl>
<p>Or, without the bracketed_spans extension (but with native_spans):</p>
<dl> 
 
<dd> <pre>&lt;span class=&quot;mark&quot;&gt;Mark&lt;/span&gt;
    </pre> </dd>
</dl>
<p>This will work in all output formats that support highlighting.</p> <h3>Math</h3> <h3>Extension: tex_math_dollars</h3>
<p>Anything between two $ characters will be treated as TeX math. The opening $ must have a non-space character immediately to its right, while the closing $ must have a non-space character immediately to its left, and must not be followed immediately by a digit. Thus, $20,000 and $30,000 won’t parse as math. If for some reason you need to enclose text in literal $ characters, backslash-escape them and they won’t be treated as math delimiters.</p>
<p>For display math, use $$ delimiters. (In this case, the delimiters may be separated from the formula by whitespace. However, there can be no blank lines between the opening and closing $$ delimiters.)</p>
<p>TeX math will be printed in all output formats. How it is rendered depends on the output format:</p>
<dl> 
<dt>LaTeX</dt> 
<dd>It will appear verbatim surrounded by \(...\) (for inline math) or \[...\] (for display math).</dd> 
<dt>Markdown, Emacs Org mode, ConTeXt, Txt2Tags, ZimWiki</dt> 
<dd>It will appear verbatim surrounded by $...$ (for inline math) or $$...$$ (for display math).</dd> 
<dt>XWiki</dt> 
<dd>It will appear verbatim surrounded by {{formula}}..{{/formula}}.</dd> 
<dt>reStructuredText</dt> 
<dd>It will be rendered using an interpreted text role :math:.</dd> 
<dt>AsciiDoc</dt> 
<dd>For AsciiDoc output math will appear verbatim surrounded by latexmath:[...]. For asciidoc_legacy the bracketed material will also include inline or display math delimiters.</dd> 
<dt>Texinfo</dt> 
<dd>It will be rendered inside a @math command.</dd> 
<dt>roff man, Jira markup</dt> 
<dd>It will be rendered verbatim without $’s.</dd> 
<dt>MediaWiki, DokuWiki</dt> 
<dd>It will be rendered inside &lt;math&gt; tags.</dd> 
<dt>Textile</dt> 
<dd>It will be rendered inside &lt;span class=&quot;math&quot;&gt; tags.</dd> 
<dt>RTF, OpenDocument</dt> 
<dd>It will be rendered, if possible, using Unicode characters, and will otherwise appear verbatim.</dd> 
<dt>ODT</dt> 
<dd>It will be rendered, if possible, using MathML.</dd> 
<dt>DocBook</dt> 
<dd>If --math-method=mathml is used, it will be rendered using MathML in an inlineequation or informalequation tag. Otherwise it will be rendered, if possible, using Unicode characters.</dd> 
<dt>Docx and PowerPoint</dt> 
<dd>It will be rendered using OMML math markup.</dd> 
<dt>FictionBook2</dt> 
<dd>If --math-method=webtex is used, formulas are rendered as images using CodeCogs or other compatible web service, downloaded and embedded in the e-book. Otherwise, they will appear verbatim.</dd> 
<dt>HTML, Slidy, DZSlides, S5, EPUB</dt> 
<dd>The way math is rendered in HTML will depend on the command-line options selected. Therefore see Math rendering in HTML above.</dd>
</dl> <h3>Raw HTML</h3> <h3>Extension: raw_html</h3>
<p>Markdown allows you to insert raw HTML (or DocBook) anywhere in a document (except verbatim contexts, where &lt;, &gt;, and &amp; are interpreted literally). (Technically this is not an extension, since standard Markdown allows it, but it has been made an extension so that it can be disabled if desired.)</p>
<p>The raw HTML is passed through unchanged in HTML, S5, Slidy, Slideous, DZSlides, EPUB, Markdown, CommonMark, Emacs Org mode, Textile, and Txt2Tags output, and suppressed in other formats.</p>
<p>For a more explicit way of including raw HTML in a Markdown document, see the raw_attribute extension.</p>
<p>In the CommonMark format, if raw_html is enabled, superscripts, subscripts, strikeouts and small capitals will be represented as HTML. Otherwise, plain-text fallbacks will be used. Note that even if raw_html is disabled, tables will be rendered with HTML syntax if they cannot use pipe syntax.</p> <h3>Extension: markdown_in_html_blocks</h3>
<p>Original Markdown allows you to include HTML “blocks”: blocks of HTML between balanced tags that are separated from the surrounding text with blank lines, and start and end at the left margin. Within these blocks, everything is interpreted as HTML, not Markdown; so (for example), * does not signify emphasis.</p>
<p>Pandoc behaves this way when the markdown_strict format is used; but by default, pandoc interprets material between HTML block tags as Markdown. Thus, for example, pandoc will turn</p>
<dl> 
 
<dd> <pre>&lt;table&gt;
&lt;tr&gt;
&lt;td&gt;*one*&lt;/td&gt;
&lt;td&gt;[a link](https://google.com)&lt;/td&gt;
&lt;/tr&gt;
&lt;/table&gt;
    </pre> </dd>
</dl>
<p>into</p>
<dl> 
 
<dd> <pre>&lt;table&gt;
&lt;tr&gt;
&lt;td&gt;&lt;em&gt;one&lt;/em&gt;&lt;/td&gt;
&lt;td&gt;&lt;a href=&quot;https://google.com&quot;&gt;a link&lt;/a&gt;&lt;/td&gt;
&lt;/tr&gt;
&lt;/table&gt;
    </pre> </dd>
</dl>
<p>whereas Markdown.pl will preserve it as is.</p>
<p>There is one exception to this rule: text between &lt;script&gt;, &lt;style&gt;, &lt;pre&gt;, and &lt;textarea&gt; tags is not interpreted as Markdown.</p>
<p>This departure from original Markdown should make it easier to mix Markdown with HTML block elements. For example, one can surround a block of Markdown text with &lt;div&gt; tags without preventing it from being interpreted as Markdown.</p> <h3>Extension: native_divs</h3>
<p>Use native pandoc Div blocks for content inside &lt;div&gt; tags. For the most part this should give the same output as markdown_in_html_blocks, but it makes it easier to write pandoc filters to manipulate groups of blocks.</p> <h3>Extension: native_spans</h3>
<p>Use native pandoc Span blocks for content inside &lt;span&gt; tags. For the most part this should give the same output as raw_html, but it makes it easier to write pandoc filters to manipulate groups of inlines.</p> <h3>Extension: raw_tex</h3>
<p>In addition to raw HTML, pandoc allows raw LaTeX, TeX, and ConTeXt to be included in a document. Inline TeX commands will be preserved and passed unchanged to the LaTeX and ConTeXt writers. Thus, for example, you can use LaTeX to include BibTeX citations:</p>
<dl> 
 
<dd> <pre>This result was proved in \cite{jones.1967}.
    </pre> </dd>
</dl>
<p>Note that in LaTeX environments, like</p>
<dl> 
 
<dd> <pre>\begin{tabular}{|l|l|}\hline
Age &amp; Frequency \\ \hline
18--25  &amp; 15 \\
26--35  &amp; 33 \\
36--45  &amp; 22 \\ \hline
\end{tabular}
    </pre> </dd>
</dl>
<p>the material between the begin and end tags will be interpreted as raw LaTeX, not as Markdown.</p>
<p>For a more explicit and flexible way of including raw TeX in a Markdown document, see the raw_attribute extension.</p>
<p>Inline LaTeX is ignored in output formats other than Markdown, LaTeX, Emacs Org mode, and ConTeXt.</p> <h3>Generic raw attribute</h3> <h3>Extension: raw_attribute</h3>
<p>Inline spans and fenced code blocks with a special kind of attribute will be parsed as raw content with the designated format. For example, the following produces a raw roff ms block:</p>
<dl> 
 
<dd> <pre>```{=ms}
.MYMACRO
blah blah
```
    </pre> </dd>
</dl>
<p>And the following produces a raw html inline element:</p>
<dl> 
 
<dd> <pre>This is `&lt;a&gt;html&lt;/a&gt;`{=html}
    </pre> </dd>
</dl>
<p>This can be useful to insert raw xml into docx documents, e.g. a pagebreak:</p>
<dl> 
 
<dd> <pre>```{=openxml}
&lt;w:p&gt;
  &lt;w:r&gt;
    &lt;w:br w:type=&quot;page&quot;/&gt;
  &lt;/w:r&gt;
&lt;/w:p&gt;
```
    </pre> </dd>
</dl>
<p>The format name should match the target format name (see -t/--to, above, for a list, or use pandoc --list-output-formats). Use openxml for docx output, opendocument for odt output, html5 for epub3 output, html4 for epub2 output, and latex, beamer, ms, or html5 for pdf output (depending on what you use for --pdf-engine).</p>
<p>This extension presupposes that the relevant kind of inline code or fenced code block is enabled. Thus, for example, to use a raw attribute with a backtick code block, backtick_code_blocks must be enabled.</p>
<p>The raw attribute cannot be combined with regular attributes.</p> <h3>LaTeX macros</h3> <h3>Extension: latex_macros</h3>
<p>When this extension is enabled, pandoc will parse LaTeX macro definitions and apply the resulting macros to all LaTeX math and raw LaTeX. So, for example, the following will work in all output formats, not just LaTeX:</p>
<dl> 
 
<dd> <pre>\newcommand{\tuple}[1]{\langle #1 \rangle}
$\tuple{a, b, c}$
    </pre> </dd>
</dl>
<p>Note that LaTeX macros will not be applied if they occur inside a raw span or block marked with the raw_attribute extension.</p>
<p>When latex_macros is disabled, the raw LaTeX and math will not have macros applied. This is usually a better approach when you are targeting LaTeX or PDF.</p>
<p>Macro definitions in LaTeX will be passed through as raw LaTeX only if latex_macros is not enabled. Macro definitions in Markdown source (or other formats allowing raw_tex) will be passed through regardless of whether latex_macros is enabled.</p> <h3>Links</h3>
<p>Markdown allows links to be specified in several ways.</p> <h3>Automatic links</h3>
<p>If you enclose a URL or email address in pointy brackets, it will become a link:</p>
<dl> 
 
<dd> <pre>&lt;https://google.com&gt;
&lt;sam@green.eggs.ham&gt;
    </pre> </dd>
</dl> <h3>Inline links</h3>
<p>An inline link consists of the link text in square brackets, followed by the URL in parentheses. (Optionally, the URL can be followed by a link title, in quotes.)</p>
<dl> 
 
<dd> <pre>This is an [inline link](/url), and here's [one with
a title](https://fsf.org &quot;click here for a good time!&quot;).
    </pre> </dd>
</dl>
<p>There can be no space between the bracketed part and the parenthesized part. The link text can contain formatting (such as emphasis), but the title cannot.</p>
<p>Email addresses in inline links are not autodetected, so they have to be prefixed with mailto:</p>
<dl> 
 
<dd> <pre>[Write me!](mailto:sam@green.eggs.ham)
    </pre> </dd>
</dl> <h3>Reference links</h3>
<p>An <i>explicit</i> reference link has two parts, the link itself and the link definition, which may occur elsewhere in the document (either before or after the link).</p>
<p>The link consists of link text in square brackets, followed by a label in square brackets. (There cannot be space between the two unless the spaced_reference_links extension is enabled.) If the label is empty ([]), then it will be implicitly be taken to be the same as the link text; thus [foo][] is equivalent to [foo][foo]. (If the shortcut_reference_links extension is enabled, the empty [] may be omitted.)</p>
<p>The link definition consists of the bracketed label, followed by a colon and a space, followed by the URL, and optionally (after a space) a link title either in quotes or in parentheses. The label must not be parseable as a citation (assuming the citations extension is enabled): citations take precedence over link labels.</p>
<p>Here are some examples of reference links and link definitions;</p>
<dl> 
 
<dd> <pre>See [the website *I* built][my website].
See [my website][] and [the bar page][1] and
the [home page of the FSF][fsf].
[my website]: http://foo.bar.baz
[1]: /foo/bar.html  &quot;My title, optional&quot;
[fsf]: https://fsf.org (The Free Software Foundation)
[special page]: /bar#special  'A title in single quotes'
    </pre> </dd>
</dl>
<p>The URL in a link definition may optionally be surrounded by angle brackets:</p>
<dl> 
 
<dd> <pre>[my label 5]: &lt;http://foo.bar.baz&gt;
    </pre> </dd>
</dl>
<p>The title may go on the next line:</p>
<dl> 
 
<dd> <pre>[my label 3]: https://fsf.org
  &quot;The Free Software Foundation&quot;
    </pre> </dd>
</dl>
<p>Note that link labels are not case sensitive. So, this will work:</p>
<dl> 
 
<dd> <pre>Here is [my link][FOO]
[Foo]: /bar/baz
    </pre> </dd>
</dl>
<p>The link definition may come either before or after a reference link that uses the label.</p>
<p>Note: In some Markdown implementations, reference link definitions cannot occur in nested constructions such as list items or block quotes. Pandoc lifts this arbitrary-seeming restriction. So the following is fine in pandoc, though not in all implementations:</p>
<dl> 
 
<dd> <pre>&gt; My block [quote].
&gt;
&gt; [quote]: /foo
    </pre> </dd>
</dl> <h3>Extension: shortcut_reference_links</h3>
<p>In a <i>shortcut</i> reference link, the second pair of brackets may be omitted entirely:</p>
<dl> 
 
<dd> <pre>See [my website].
[my website]: http://foo.bar.baz
    </pre> </dd>
</dl> <h3>Internal links</h3>
<p>To link to another section of the same document, use the automatically generated identifier (see Heading identifiers). For example:</p>
<dl> 
 
<dd> <pre>See the [Introduction](#introduction).
    </pre> </dd>
</dl>
<p>or</p>
<dl> 
 
<dd> <pre>See the [Introduction].
[Introduction]: #introduction
    </pre> </dd>
</dl>
<p>Internal links are currently supported for HTML formats (including HTML slide shows and EPUB), LaTeX, and ConTeXt.</p> <h3>Images</h3>
<p>A link immediately preceded by a ! will be treated as an image. The link text (the part in square brackets) will be used as the image’s alt text:</p>
<dl> 
 
<dd> <pre>![la lune](lalune.jpg &quot;Voyage to the moon&quot;)
![movie reel]
[movie reel]: movie.gif
    </pre> </dd>
</dl> <h3>Extension: implicit_figures</h3>
<p>An image with nonempty alt text, occurring by itself in a paragraph, will be rendered as a figure with a caption. The image’s description will be used as the caption.</p>
<dl> 
 
<dd> <pre>![This is the caption.](image.png)
    </pre> </dd>
</dl>
<p>How this is rendered depends on the output format. Some output formats (e.g. RTF) do not yet support figures. In those formats, you’ll just get an image in a paragraph by itself, with no caption.</p>
<p>If you just want a regular inline image, just make sure it is not the only thing in the paragraph. One way to do this is to insert a nonbreaking space after the image:</p>
<dl> 
 
<dd> <pre>![This image won't be a figure](image.png)\
    </pre> </dd>
</dl>
<p>Note that in reveal.js slide shows, an image in a paragraph by itself that has the r-stretch class will fill the screen, and the caption and figure tags will be omitted.</p>
<p>To specify an alt text for the image that is different from the caption, you can use an explicit attribute (assuming the link_attributes extension is set):</p>
<dl> 
 
<dd> <pre>![The caption.](image.png){alt=&quot;description of image&quot;}
    </pre> </dd>
</dl>
<p>For LaTeX output, you can specify a figure’s positioning by adding the latex-placement attribute.</p>
<dl> 
 
<dd> <pre>![The caption.](image.png){latex-placement=&quot;ht&quot;}
    </pre> </dd>
</dl> <h3>Extension: link_attributes</h3>
<p>Attributes can be set on links and images:</p>
<dl> 
 
<dd> <pre>An inline ![image](foo.jpg){#id .class width=30 height=20px}
and a reference ![image][ref] with attributes.
[ref]: foo.jpg &quot;optional title&quot; {#id .class key=val key2=&quot;val 2&quot;}
    </pre> </dd>
</dl>
<p>(This syntax is compatible with PHP Markdown Extra when only #id and .class are used.)</p>
<p>For HTML and EPUB, all known HTML5 attributes except width and height (but including srcset and sizes) are passed through as is. Unknown attributes are passed through as custom attributes, with data- prepended. The other writers ignore attributes that are not specifically supported by their output format.</p>
<p>The width and height attributes on images are treated specially. When used without a unit, the unit is assumed to be pixels. However, any of the following unit identifiers can be used: px, cm, mm, in, inch and %. There must not be any spaces between the number and the unit. For example:</p>
<dl> 
 
<dd> <pre>![](file.jpg){ width=50% }
    </pre> </dd>
</dl>
<ul> <li>Dimensions may be converted to a form that is compatible with the output format (for example, dimensions given in pixels will be converted to inches when converting HTML to LaTeX). Conversion between pixels and physical measurements is affected by the --dpi option (by default, 96 dpi is assumed, unless the image itself contains dpi information).</li> <li>The % unit is generally relative to some available space. For example the above example will render to the following.</li>
</ul> <ul> <li>HTML: &lt;img href=&quot;file.jpg&quot; style=&quot;width: 50%;&quot; /&gt;</li> <li>LaTeX: \includegraphics[width=0.5\textwidth,height=\textheight]{file.jpg} (If you’re using a custom template, you need to configure graphicx as in the default template.)</li> <li>ConTeXt: \externalfigure[file.jpg][width=0.5\textwidth]</li>
</ul> <ul> <li>Some output formats have a notion of a class (ConTeXt) or a unique identifier (LaTeX \caption), or both (HTML).</li> <li>When no width or height attributes are specified, the fallback is to look at the image resolution and the dpi metadata embedded in the image file.</li>
</ul> <h3>Divs and Spans</h3>
<p>Using the native_divs and native_spans extensions (see above), HTML syntax can be used as part of Markdown to create native Div and Span elements in the pandoc AST (as opposed to raw HTML). However, there is also nicer syntax available:</p> <h3>Extension: fenced_divs</h3>
<p>Allow special fenced syntax for native Div blocks. A Div starts with a fence containing at least three consecutive colons plus some attributes. The attributes may optionally be followed by another string of consecutive colons.</p>
<p>Note: the commonmark parser doesn’t permit colons after the attributes.</p>
<p>The attribute syntax is exactly as in fenced code blocks (see Extension: fenced_code_attributes). As with fenced code blocks, one can use either attributes in curly braces or a single unbraced word, which will be treated as a class name. The Div ends with another line containing a string of at least three consecutive colons. The fenced Div should be separated by blank lines from preceding and following blocks.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>::::: {#special .sidebar}
Here is a paragraph.
And another.
:::::
    </pre> </dd>
</dl>
<p>Fenced divs can be nested. Opening fences are distinguished because they <i>must</i> have attributes:</p>
<dl> 
 
<dd> <pre>::: Warning ::::::
This is a warning.
::: Danger
This is a warning within a warning.
:::
::::::::::::::::::
    </pre> </dd>
</dl>
<p>Fences without attributes are always closing fences. Unlike with fenced code blocks, the number of colons in the closing fence need not match the number in the opening fence. However, it can be helpful for visual clarity to use fences of different lengths to distinguish nested divs from their parents.</p> <h3>Extension: bracketed_spans</h3>
<p>A bracketed sequence of inlines, as one would use to begin a link, will be treated as a Span with attributes if it is followed immediately by attributes:</p>
<dl> 
 
<dd> <pre>[This is *some text*]{.class key=&quot;val&quot;}
    </pre> </dd>
</dl> <h3>Footnotes</h3> <h3>Extension: footnotes</h3>
<p>Pandoc’s Markdown allows footnotes, using the following syntax:</p>
<dl> 
 
<dd> <pre>Here is a footnote reference,[^1] and another.[^longnote]
[^1]: Here is the footnote.
[^longnote]: Here's one with multiple blocks.
    Subsequent paragraphs are indented to show that they
belong to the previous footnote.
        { some.code }
    The whole paragraph can be indented, or just the first
    line.  In this way, multi-paragraph footnotes work like
    multi-paragraph list items.
This paragraph won't be part of the note, because it
isn't indented.
    </pre> </dd>
</dl>
<p>The identifiers in footnote references may not contain spaces, tabs, newlines, or the characters ^, [, or ]. These identifiers are used only to correlate the footnote reference with the note itself; in the output, footnotes will be numbered sequentially.</p>
<p>The footnotes themselves need not be placed at the end of the document. They may appear anywhere except inside other block elements (lists, block quotes, tables, etc.). Each footnote should be separated from surrounding content (including other footnotes) by blank lines.</p> <h3>Extension: inline_notes</h3>
<p>Inline footnotes are also allowed (though, unlike regular notes, they cannot contain multiple paragraphs). The syntax is as follows:</p>
<dl> 
 
<dd> <pre>Here is an inline note.^[Inline notes are easier to write, since
you don't have to pick an identifier and move down to type the
note.]
    </pre> </dd>
</dl>
<p>Inline and regular footnotes may be mixed freely.</p> <h3>Citation syntax</h3> <h3>Extension: citations</h3>
<p>To cite a bibliographic item with an identifier foo, use the syntax @foo. Normal citations should be included in square brackets, with semicolons separating distinct items:</p>
<dl> 
 
<dd> <pre>Blah blah [@doe99; @smith2000; @smith2004].
    </pre> </dd>
</dl>
<p>How this is rendered depends on the citation style. In an author-date style, it might render as</p>
<dl> 
 
<dd> <pre>Blah blah (Doe 1999, Smith 2000, 2004).
    </pre> </dd>
</dl>
<p>In a footnote style, it might render as</p>
<dl> 
 
<dd> <pre>Blah blah.[^1]
[^1]:  John Doe, &quot;Frogs,&quot; *Journal of Amphibians* 44 (1999);
Susan Smith, &quot;Flies,&quot; *Journal of Insects* (2000);
Susan Smith, &quot;Bees,&quot; *Journal of Insects* (2004).
    </pre> </dd>
</dl>
<p>See the CSL user documentation for more information about CSL styles and how they affect rendering.</p>
<p>Unless a citation key starts with a letter, digit, or _, and contains only alphanumerics and single internal punctuation characters (:.#$%&amp;-+?&lt;&gt;~/), it must be surrounded by curly braces, which are not considered part of the key. In @Foo_bar.baz., the key is Foo_bar.baz because the final period is not <i>internal</i> punctuation, so it is not included in the key. In @{Foo_bar.baz.}, the key is Foo_bar.baz., including the final period. In @Foo_bar--baz, the key is Foo_bar because the repeated internal punctuation characters terminate the key. The curly braces are recommended if you use URLs as keys: [@{https://example.com/bib?name=foobar&amp;date=2000}, p. 33].</p>
<p>Citation items may optionally include a prefix, a locator, and a suffix. In</p>
<dl> 
 
<dd> <pre>Blah blah [see @doe99, pp. 33-35 and *passim*; @smith04, chap. 1].
    </pre> </dd>
</dl>
<p>the first item (doe99) has prefix see, locator pp. 33-35, and suffix and *passim*. The second item (smith04) has locator chap. 1 and no prefix or suffix.</p>
<p>Pandoc uses some heuristics to separate the locator from the rest of the subject. It is sensitive to the locator terms defined in the CSL locale files. Either abbreviated or unabbreviated forms are accepted. In the en-US locale, locator terms can be written in either singular or plural forms, as book, bk./bks.; chapter, chap./chaps.; column, col./cols.; figure, fig./figs.; folio, fol./fols.; number, no./nos.; line, l./ll.; note, n./nn.; opus, op./opp.; page, p./pp.; paragraph, para./paras.; part, pt./pts.; section, sec./secs.; sub verbo, s.v./s.vv.; verse, v./vv.; volume, vol./vols.; ¶/¶¶; §/§§. If no locator term is used, “page” is assumed.</p>
<p>In complex cases, you can force something to be treated as a locator by enclosing it in curly braces or prevent parsing the suffix as locator by prepending curly braces:</p>
<dl> 
 
<dd> <pre>[@smith{ii, A, D-Z}, with a suffix]
[@smith, {pp. iv, vi-xi, (xv)-(xvii)} with suffix here]
[@smith{}, 99 years later]
    </pre> </dd>
</dl>
<p>A minus sign (-) before the @ will suppress mention of the author in the citation. This can be useful when the author is already mentioned in the text:</p>
<dl> 
 
<dd> <pre>Smith says blah [-@smith04].
    </pre> </dd>
</dl>
<p>You can also write an author-in-text citation, by omitting the square brackets:</p>
<dl> 
 
<dd> <pre>@smith04 says blah.
@smith04 [p. 33] says blah.
    </pre> </dd>
</dl>
<p>This will cause the author’s name to be rendered, followed by the bibliographical details. Use this form when you want to make the citation the subject of a sentence.</p>
<p>When you are using a note style, it is usually better to let citeproc create the footnotes from citations rather than writing an explicit note. If you do write an explicit note that contains a citation, note that normal citations will be put in parentheses, while author-in-text citations will not. For this reason, it is sometimes preferable to use the author-in-text style inside notes when using a note style.</p>
<p>Many CSL styles will format citations differently when the same source has been cited earlier. In documents with chapters, it is usually desirable to reset this position information at the beginning of every chapter. To do this, add the class reset-citation-positions to the heading for each chapter:</p>
<dl> 
 
<dd> <pre># The Beginning {.reset-citation-positions}
    </pre> </dd>
</dl>
<p>Note that this class only has an effect when placed on top-level headings; it is ignored in nested blocks.</p> <h3>Non-default extensions</h3>
<p>The following Markdown syntax extensions are not enabled by default in pandoc, but may be enabled by adding +EXTENSION to the format name, where EXTENSION is the name of the extension. Thus, for example, markdown+hard_line_breaks is Markdown with hard line breaks.</p> <h3>Extension: rebase_relative_paths</h3>
<p>Rewrite relative paths for Markdown links and images, depending on the path of the file containing the link or image link. For each link or image, pandoc will compute the directory of the containing file, relative to the working directory, and prepend the resulting path to the link or image path.</p>
<p>The use of this extension is best understood by example. Suppose you have a subdirectory for each chapter of a book, chap1, chap2, chap3. Each contains a file text.md and a number of images used in the chapter. You would like to have ![image](spider.jpg) in chap1/text.md refer to chap1/spider.jpg and ![image](spider.jpg) in chap2/text.md refer to chap2/spider.jpg. To do this, use</p>
<dl> 
 
<dd> <pre>pandoc chap*/*.md -f markdown+rebase_relative_paths
    </pre> </dd>
</dl>
<p>Without this extension, you would have to use ![image](chap1/spider.jpg) in chap1/text.md and ![image](chap2/spider.jpg) in chap2/text.md. Links with relative paths will be rewritten in the same way as images.</p>
<p>Absolute paths and URLs are not changed. Neither are empty paths or paths consisting entirely of a fragment, e.g., #foo.</p>
<p>Note that relative paths in reference links and images will be rewritten relative to the file containing the link reference definition, not the file containing the reference link or image itself, if these differ.</p> <h3>Extension: mark</h3>
<p>To highlight out a section of text, begin and end it with with ==. Thus, for example,</p>
<dl> 
 
<dd> <pre>This ==is deleted text.==
    </pre> </dd>
</dl> <h3>Extension: attributes</h3>
<p>Allows attributes to be attached to any inline or block-level element when parsing commonmark. The syntax for the attributes is the same as that used in header_attributes.</p>
<ul> <li>Attributes that occur immediately after an inline element affect that element. If they follow a space, then they belong to the space. (Hence, this option subsumes inline_code_attributes and link_attributes.)</li> <li>Attributes that occur immediately before a block element, on a line by themselves, affect that element.</li> <li>Consecutive attribute specifiers may be used, either for blocks or for inlines. Their attributes will be combined.</li> <li>Attributes that occur at the end of the text of a Setext or ATX heading (separated by whitespace from the text) affect the heading element. (Hence, this option subsumes header_attributes.)</li> <li>Attributes that occur after the opening fence in a fenced code block affect the code block element. (Hence, this option subsumes fenced_code_attributes.)</li> <li>Attributes that occur at the end of a reference link definition affect links that refer to that definition.</li>
</ul>
<p>Note that pandoc’s AST does not currently allow attributes to be attached to arbitrary elements. Hence a Span or Div container will be added if needed.</p> <h3>Extension: old_dashes</h3>
<p>Selects the pandoc &lt;= 1.8.2.1 behavior for parsing smart dashes: - before a numeral is an en-dash, and -- is an em-dash. This option only has an effect if smart is enabled. It is selected automatically for textile input.</p> <h3>Extension: angle_brackets_escapable</h3>
<p>Allow &lt; and &gt; to be backslash-escaped, as they can be in GitHub flavored Markdown but not original Markdown. This is implied by pandoc’s default all_symbols_escapable.</p> <h3>Extension: lists_without_preceding_blankline</h3>
<p>Allow a list to occur right after a paragraph, with no intervening blank space.</p> <h3>Extension: four_space_rule</h3>
<p>Selects the pandoc &lt;= 2.0 behavior for parsing lists, so that four spaces indent are needed for list item continuation paragraphs.</p> <h3>Extension: spaced_reference_links</h3>
<p>Allow whitespace between the two components of a reference link, for example,</p>
<dl> 
 
<dd> <pre>[foo] [bar].
    </pre> </dd>
</dl> <h3>Extension: hard_line_breaks</h3>
<p>Causes all newlines within a paragraph to be interpreted as hard line breaks instead of spaces.</p> <h3>Extension: ignore_line_breaks</h3>
<p>Causes newlines within a paragraph to be ignored, rather than being treated as spaces or as hard line breaks. This option is intended for use with East Asian languages where spaces are not used between words, but text is divided into lines for readability.</p> <h3>Extension: east_asian_line_breaks</h3>
<p>Causes newlines within a paragraph to be ignored, rather than being treated as spaces or as hard line breaks, when they occur between two East Asian wide characters. This is a better choice than ignore_line_breaks for texts that include a mix of East Asian wide characters and other characters.</p> <h3>Extension: emoji</h3>
<p>Parses textual emojis like :smile: as Unicode emoticons.</p> <h3>Extension: tex_math_gfm</h3>
<p>Supports two GitHub-specific formats for math. Inline math: $`e=mc^2`$.</p>
<p>Display math:</p>
<dl> 
 
<dd> <pre>``` math
e=mc^2
```
    </pre> </dd>
</dl> <h3>Extension: tex_math_single_backslash</h3>
<p>Causes anything between \( and \) to be interpreted as inline TeX math, and anything between \[ and \] to be interpreted as display TeX math. Note: a drawback of this extension is that it precludes escaping ( and [.</p> <h3>Extension: tex_math_double_backslash</h3>
<p>Causes anything between \\( and \\) to be interpreted as inline TeX math, and anything between \\[ and \\] to be interpreted as display TeX math.</p> <h3>Extension: markdown_attribute</h3>
<p>By default, pandoc interprets material inside block-level tags as Markdown. This extension changes the behavior so that Markdown is only parsed inside block-level tags if the tags have the attribute markdown=1.</p> <h3>Extension: mmd_title_block</h3>
<p>Enables a MultiMarkdown style title block at the top of the document, for example:</p>
<dl> 
 
<dd> <pre>Title:   My title
Author:  John Doe
Date:    September 1, 2008
Comment: This is a sample mmd title block, with
         a field spanning multiple lines.
    </pre> </dd>
</dl>
<p>See the MultiMarkdown documentation for details. If pandoc_title_block or yaml_metadata_block is enabled, it will take precedence over mmd_title_block.</p> <h3>Extension: abbreviations</h3>
<p>Parses PHP Markdown Extra abbreviation keys, like</p>
<dl> 
 
<dd> <pre>*[HTML]: Hypertext Markup Language
    </pre> </dd>
</dl>
<p>Note that the pandoc document model does not support abbreviations, so if this extension is enabled, abbreviation keys are simply skipped (as opposed to being parsed as paragraphs).</p> <h3>Extension: alerts</h3>
<p>Supports GitHub-style Markdown alerts, like</p>
<dl> 
 
<dd> <pre>&gt; [!TIP]
&gt; Helpful advice for doing things better or more easily.
    </pre> </dd>
</dl> <h3>Extension: autolink_bare_uris</h3>
<p>Makes all absolute URIs into links, even when not surrounded by pointy braces &lt;...&gt;.</p> <h3>Extension: mmd_link_attributes</h3>
<p>Parses MultiMarkdown-style key-value attributes on link and image references. This extension should not be confused with the link_attributes extension.</p>
<dl> 
 
<dd> <pre>This is a reference ![image][ref] with MultiMarkdown attributes.
[ref]: https://path.to/image &quot;Image title&quot; width=20px height=30px
       id=myId class=&quot;myClass1 myClass2&quot;
    </pre> </dd>
</dl> <h3>Extension: mmd_header_identifiers</h3>
<p>Parses MultiMarkdown-style heading identifiers (in square brackets, after the heading but before any trailing #s in an ATX heading).</p> <h3>Extension: gutenberg</h3>
<p>Use Project Gutenberg conventions for plain output: all-caps for strong emphasis, surround by underscores for regular emphasis, add extra blank space around headings.</p> <h3>Extension: sourcepos</h3>
<p>Include source position attributes when parsing commonmark or djot. For elements that accept attributes, a data-pos attribute is added; other elements are placed in a surrounding Div or Span element with a data-pos attribute.</p> <h3>Extension: short_subsuperscripts</h3>
<p>Parse MultiMarkdown-style subscripts and superscripts, which start with a `~' or `^' character, respectively, and include the alphanumeric sequence that follows. For example:</p>
<dl> 
 
<dd> <pre>x^2 = 4
    </pre> </dd>
</dl>
<p>or</p>
<dl> 
 
<dd> <pre>Oxygen is O~2.
    </pre> </dd>
</dl> <h3>Extension: wikilinks_title_after_pipe</h3>
<p>Pandoc supports multiple Markdown wikilink syntaxes, regardless of whether the title is before or after the pipe.</p>
<p>Using --from=markdown+wikilinks_title_after_pipe results in</p>
<dl> 
 
<dd> <pre>[[URL|title]]
    </pre> </dd>
</dl>
<p>while using --from=markdown+wikilinks_title_before_pipe results in</p>
<dl> 
 
<dd> <pre>[[title|URL]]
    </pre> </dd>
</dl> <h3>Markdown variants</h3>
<p>In addition to pandoc’s extended Markdown, the following Markdown variants are supported:</p>
<ul> <li>markdown_phpextra (PHP Markdown Extra)</li> <li>markdown_github (deprecated GitHub-Flavored Markdown)</li> <li>markdown_mmd (MultiMarkdown)</li> <li>markdown_strict (Markdown.pl)</li> <li>commonmark (CommonMark)</li> <li>gfm (Github-Flavored Markdown)</li> <li>commonmark_x (CommonMark with many pandoc extensions)</li>
</ul>
<p>To see which extensions are supported for a given format, and which are enabled by default, you can use the command</p>
<dl> 
 
<dd> <pre>pandoc --list-extensions=FORMAT
    </pre> </dd>
</dl>
<p>where FORMAT is replaced with the name of the format.</p>
<p>Note that the list of extensions for commonmark, gfm, and commonmark_x are defined relative to default commonmark. So, for example, backtick_code_blocks does not appear as an extension, since it is enabled by default and cannot be disabled.</p> <h2>CITATIONS</h2>
<p>When the --citeproc option is used, pandoc can automatically generate citations and a bibliography in a number of styles. Basic usage is</p>
<dl> 
 
<dd> <pre>pandoc --citeproc myinput.txt
    </pre> </dd>
</dl>
<p>To use this feature, you will need to have</p>
<ul> <li>a document containing citations (see Citation syntax);</li> <li>a source of bibliographic data: either an external bibliography file or a list of references in the document’s YAML metadata;</li> <li>optionally, a CSL citation style.</li>
</ul> <h3>Specifying bibliographic data</h3>
<p>You can specify an external bibliography using the bibliography metadata field in a YAML metadata section or the --bibliography command line argument. If you want to use multiple bibliography files, you can supply multiple --bibliography arguments or set bibliography metadata field to YAML array. A bibliography may have any of these formats:</p> <dl> 
 
<dd> <pre>  Format     File extension
  ---------- ----------------
  BibLaTeX   .bib
  BibTeX     .bibtex
  CSL JSON   .json
  CSL YAML   .yaml
  RIS        .ris
    </pre> </dd>
</dl> <p>Note that .bib can be used with both BibTeX and BibLaTeX files; use the extension .bibtex to force interpretation as BibTeX.</p>
<p>In BibTeX and BibLaTeX databases, pandoc parses LaTeX markup inside fields such as title; in CSL YAML databases, pandoc Markdown; and in CSL JSON databases, an HTML-like markup:</p>
<dl> 
<dt>&lt;i&gt;...&lt;/i&gt;</dt> 
<dd>italics</dd> 
<dt>&lt;b&gt;...&lt;/b&gt;</dt> 
<dd>bold</dd> 
<dt>&lt;span style=&quot;font-variant:small-caps;&quot;&gt;...&lt;/span&gt; or &lt;sc&gt;...&lt;/sc&gt;</dt> 
<dd>small capitals</dd> 
<dt>&lt;sub&gt;...&lt;/sub&gt;</dt> 
<dd>subscript</dd> 
<dt>&lt;sup&gt;...&lt;/sup&gt;</dt> 
<dd>superscript</dd> 
<dt>&lt;span class=&quot;nocase&quot;&gt;...&lt;/span&gt;</dt> 
<dd>prevent a phrase from being capitalized as title case</dd>
</dl>
<p>As an alternative to specifying a bibliography file using --bibliography or the YAML metadata field bibliography, you can include the citation data directly in the references field of the document’s YAML metadata. The field should contain an array of YAML-encoded references, for example:</p>
<dl> 
 
<dd> <pre>---
references:
- type: article-journal
  id: WatsonCrick1953
  author:
  - family: Watson
    given: J. D.
  - family: Crick
    given: F. H. C.
  issued:
    date-parts:
    - - 1953
      - 4
      - 25
  title: 'Molecular structure of nucleic acids: a structure for
    deoxyribose nucleic acid'
  title-short: Molecular structure of nucleic acids
  container-title: Nature
  volume: 171
  issue: 4356
  page: 737-738
  DOI: 10.1038/171737a0
  URL: https://www.nature.com/articles/171737a0
  language: en-GB
...
    </pre> </dd>
</dl>
<p>If both an external bibliography and inline (YAML metadata) references are provided, both will be used. In case of conflicting ids, the inline references will take precedence.</p>
<p>Note that pandoc can be used to produce such a YAML metadata section from a BibTeX, BibLaTeX, or CSL JSON bibliography:</p>
<dl> 
 
<dd> <pre>pandoc chem.bib -s -f biblatex -t markdown
pandoc chem.json -s -f csljson -t markdown
    </pre> </dd>
</dl>
<p>Indeed, pandoc can convert between any of these citation formats:</p>
<dl> 
 
<dd> <pre>pandoc chem.bib -s -f biblatex -t csljson
pandoc chem.yaml -s -f markdown -t biblatex
    </pre> </dd>
</dl>
<p>Running pandoc on a bibliography file with the --citeproc option will create a formatted bibliography in the format of your choice:</p>
<dl> 
 
<dd> <pre>pandoc chem.bib -s --citeproc -o chem.html
pandoc chem.bib -s --citeproc -o chem.pdf
    </pre> </dd>
</dl> <h3>Capitalization in titles</h3>
<p>If you are using a bibtex or biblatex bibliography, then observe the following rules:</p>
<ul> <li>English titles should be in title case. Non-English titles should be in sentence case, and the langid field in biblatex should be set to the relevant language. (The following values are treated as English: american, british, canadian, english, australian, newzealand, USenglish, or UKenglish.)</li> <li>As is standard with bibtex/biblatex, proper names should be protected with curly braces so that they won’t be lowercased in styles that call for sentence case. For example:</li>
</ul> <dl> 
 
<dd> <pre>title = {My Dinner with {Andre}}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>In addition, words that should remain lowercase (or camelCase) should be protected:</dd>
<dd> <pre>title = {Spin Wave Dispersion on the {nm} Scale}
    </pre> </dd></dl>
<p>Though this is not necessary in bibtex/biblatex, it is necessary with citeproc, which stores titles internally in sentence case, and converts to title case in styles that require it. Here we protect “nm” so that it doesn’t get converted to “Nm” at this stage.</p> <p>If you are using a CSL bibliography (either JSON or YAML), then observe the following rules:</p>
<ul> <li>All titles should be in sentence case.</li> <li>Use the language field for non-English titles to prevent their conversion to title case in styles that call for this. (Conversion happens only if language begins with en or is left empty.)</li> <li>Protect words that should not be converted to title case using this syntax:</li>
</ul> <dl> 
 
<dd> <pre>Spin wave dispersion on the &lt;span class=&quot;nocase&quot;&gt;nm&lt;/span&gt; scale
    </pre> </dd>
</dl> <h3>Conference Papers, Published vs. Unpublished</h3>
<p>For a formally published conference paper, use the biblatex entry type inproceedings (which will be mapped to CSL paper-conference).</p>
<p>For an unpublished manuscript, use the biblatex entry type unpublished without an eventtitle field (this entry type will be mapped to CSL manuscript).</p>
<p>For a talk, an unpublished conference paper, or a poster presentation, use the biblatex entry type unpublished with an eventtitle field (this entry type will be mapped to CSL speech). Use the biblatex type field to indicate the type, e.g. “Paper”, or “Poster”. venue and eventdate may be useful too, though eventdate will not be rendered by most CSL styles. Note that venue is for the event’s venue, unlike location which describes the publisher’s location; do not use the latter for an unpublished conference paper.</p> <h3>Specifying a citation style</h3>
<p>Citations and references can be formatted using any style supported by the Citation Style Language, listed in the Zotero Style Repository. These files are specified using the --csl option or the csl (or citation-style) metadata field. By default, pandoc will use the Chicago Manual of Style author-date format. (You can override this default by copying a CSL style of your choice to default.csl in your user data directory.) The CSL project provides further information on finding and editing styles.</p>
<p>The --citation-abbreviations option (or the citation-abbreviations metadata field) may be used to specify a JSON file containing abbreviations of journals that should be used in formatted bibliographies when form=&quot;short&quot; is specified. The format of the file can be illustrated with an example:</p>
<dl> 
 
<dd> <pre>{ &quot;default&quot;: {
    &quot;container-title&quot;: {
            &quot;Lloyd's Law Reports&quot;: &quot;Lloyd's Rep&quot;,
            &quot;Estates Gazette&quot;: &quot;EG&quot;,
            &quot;Scots Law Times&quot;: &quot;SLT&quot;
    }
  }
}
    </pre> </dd>
</dl> <h3>Citations in note styles</h3>
<p>Pandoc’s citation processing is designed to allow you to move between author-date, numerical, and note styles without modifying the Markdown source. When you’re using a note style, avoid inserting footnotes manually. Instead, insert citations just as you would in an author-date style—for example,</p>
<dl> 
 
<dd> <pre>Blah blah [@foo, p. 33].
    </pre> </dd>
</dl>
<p>The footnote will be created automatically. Pandoc will take care of removing the space and moving the note before or after the period, depending on the setting of notes-after-punctuation, as described below in Other relevant metadata fields.</p>
<p>In some cases you may need to put a citation inside a regular footnote. Normal citations in footnotes (such as [@foo, p. 33]) will be rendered in parentheses. In-text citations (such as @foo [p. 33]) will be rendered without parentheses. (A comma will be added if appropriate.) Thus:</p>
<dl> 
 
<dd> <pre>[^1]:  Some studies [@foo; @bar, p. 33] show that
frubulicious zoosnaps are quantical.  For a survey
of the literature, see @baz [chap. 1].
    </pre> </dd>
</dl> <h3>Placement of the bibliography</h3>
<p>If the style calls for a list of works cited, it will be placed in a div with id refs, if one exists:</p>
<dl> 
 
<dd> <pre>::: {#refs}
:::
    </pre> </dd>
</dl>
<p>Otherwise, it will be placed at the end of the document. Generation of the bibliography can be suppressed by setting suppress-bibliography: true in the YAML metadata.</p>
<p>If you wish the bibliography to have a section heading, you can set reference-section-title in the metadata, or put the heading at the beginning of the div with id refs (if you are using it) or at the end of your document:</p>
<dl> 
 
<dd> <pre>last paragraph...
# References
    </pre> </dd>
</dl>
<p>The bibliography will be inserted after this heading. Note that the unnumbered class will be added to this heading, so that the section will not be numbered.</p>
<p>If you want to put the bibliography into a variable in your template, one way to do that is to put the div with id refs into a metadata field, e.g.</p>
<dl> 
 
<dd> <pre>---
refs: |
   ::: {#refs}
   :::
...
    </pre> </dd>
</dl>
<p>You can then put the variable $refs$ into your template where you want the bibliography to be placed.</p> <h3>Including uncited items in the bibliography</h3>
<p>If you want to include items in the bibliography without actually citing them in the body text, you can define a dummy nocite metadata field and put the citations there:</p>
<dl> 
 
<dd> <pre>---
nocite: |
  @item1, @item2
...
@item3
    </pre> </dd>
</dl>
<p>In this example, the document will contain a citation for item3 only, but the bibliography will contain entries for item1, item2, and item3.</p>
<p>It is possible to create a bibliography with all the citations, whether or not they appear in the document, by using a wildcard:</p>
<dl> 
 
<dd> <pre>---
nocite: |
  @*
...
    </pre> </dd>
</dl>
<p>For LaTeX output, you can also use natbib or biblatex to render the bibliography. In order to do so, specify bibliography files as outlined above, and add --natbib or --biblatex argument to pandoc invocation. Bear in mind that bibliography files have to be in either BibTeX (for --natbib) or BibLaTeX (for --biblatex) format.</p> <h3>Other relevant metadata fields</h3>
<p>A few other metadata fields affect bibliography formatting:</p>
<dl> 
<dt>link-citations</dt> 
<dd>If true, citations will be hyperlinked to the corresponding bibliography entries (for author-date and numerical styles only). Defaults to false.</dd> 
<dt>link-bibliography</dt> 
<dd>If true, DOIs, PMCIDs, PMID, and URLs in bibliographies will be rendered as hyperlinks. (If an entry contains a DOI, PMCID, PMID, or URL, but none of these fields are rendered by the style, then the title, or in the absence of a title the whole entry, will be hyperlinked.) Defaults to true.</dd> 
<dt>lang</dt> 
<dd>The lang field will affect how the style is localized, for example in the translation of labels, the use of quotation marks, and the way items are sorted. (For backwards compatibility, locale may be used instead of lang, but this use is deprecated.)</dd>
</dl>
<p>A BCP 47 language tag is expected: for example, en, de, en-US, fr-CA, ug-Cyrl. The unicode extension syntax (after -u-) may be used to specify options for collation (sorting) more precisely. Here are some examples:</p><ul> <li>zh-u-co-pinyin: Chinese with the Pinyin collation.</li> <li>es-u-co-trad: Spanish with the traditional collation (with Ch sorting after C).</li> <li>fr-u-kb: French with “backwards” accent sorting (with coté sorting after côte).</li> <li>en-US-u-kf-upper: English with uppercase letters sorting before lower (default is lower before upper).</li>
</ul> <dl> 
<dt>notes-after-punctuation</dt> 
<dd>If true (the default for note styles), pandoc will put footnote references or superscripted numerical citations after following punctuation. For example, if the source contains blah blah [@jones99]., the result will look like blah blah.[^1], with the note moved after the period and the space collapsed. If false, the space will still be collapsed, but the footnote will not be moved after the punctuation. The option may also be used in numerical styles that use superscripts for citation numbers (but for these styles the default is not to move the citation).</dd>
</dl> <h2>SLIDE SHOWS</h2>
<p>You can use pandoc to produce an HTML + JavaScript slide presentation that can be viewed via a web browser. There are five ways to do this, using S5, DZSlides, Slidy, Slideous, or reveal.js. You can also produce a PDF slide show using LaTeX beamer, or slide shows in Microsoft PowerPoint format.</p>
<p>Here’s the Markdown source for a simple slide show, habits.txt:</p>
<dl> 
 
<dd> <pre>% Habits
% John Doe
% March 22, 2005
# In the morning
## Getting up
- Turn off alarm
- Get out of bed
## Breakfast
- Eat eggs
- Drink coffee
# In the evening
## Dinner
- Eat spaghetti
- Drink wine
------------------
![picture of spaghetti](images/spaghetti.jpg)
## Going to sleep
- Get in bed
- Count sheep
    </pre> </dd>
</dl>
<p>To produce an HTML/JavaScript slide show, simply type</p>
<dl> 
 
<dd> <pre>pandoc -t FORMAT -s habits.txt -o habits.html
    </pre> </dd>
</dl>
<p>where FORMAT is either s5, slidy, slideous, dzslides, or revealjs.</p>
<p>For Slidy, Slideous, reveal.js, and S5, the file produced by pandoc with the -s/--standalone option embeds a link to JavaScript and CSS files, which are assumed to be available at the relative path s5/default (for S5), slideous (for Slideous), reveal.js (for reveal.js), or at the Slidy website at w3.org (for Slidy). (These paths can be changed by setting the slidy-url, slideous-url, revealjs-url, or s5-url variables; see Variables for HTML slides, above.) For DZSlides, the (relatively short) JavaScript and CSS are included in the file by default.</p>
<p>With all HTML slide formats, the --self-contained option can be used to produce a single file that contains all of the data necessary to display the slide show, including linked scripts, stylesheets, images, and videos.</p>
<p>To produce a PDF slide show using beamer, type</p>
<dl> 
 
<dd> <pre>pandoc -t beamer habits.txt -o habits.pdf
    </pre> </dd>
</dl>
<p>Note that a reveal.js slide show can also be converted to a PDF by printing it to a file from the browser.</p>
<p>To produce a PowerPoint slide show, type</p>
<dl> 
 
<dd> <pre>pandoc habits.txt -o habits.pptx
    </pre> </dd>
</dl> <h3>Structuring the slide show</h3>
<p>By default, the <i>slide level</i> is the highest heading level in the hierarchy that is followed immediately by content, and not another heading, somewhere in the document. In the example above, level-1 headings are always followed by level-2 headings, which are followed by content, so the slide level is 2. This default can be overridden using the --slide-level option.</p>
<p>The document is carved up into slides according to the following rules:</p>
<ul> <li>A horizontal rule always starts a new slide.</li> <li>A heading at the slide level always starts a new slide.</li> <li>Headings <i>below</i> the slide level in the hierarchy create headings <i>within</i> a slide. (In beamer, a “block” will be created. If the heading has the class example, an exampleblock environment will be used; if it has the class alert, an alertblock will be used; otherwise a regular block will be used.)</li> <li>Headings <i>above</i> the slide level in the hierarchy create “title slides,” which just contain the section title and help to break the slide show into sections. Non-slide content under these headings will be included on the title slide (for HTML slide shows) or in a subsequent slide with the same title (for beamer).</li> <li>A title page is constructed automatically from the document’s title block, if present. (In the case of beamer, this can be disabled by commenting out some lines in the default template.)</li>
</ul>
<p>These rules are designed to support many different styles of slide show. If you don’t care about structuring your slides into sections and subsections, you can either just use level-1 headings for all slides (in that case, level 1 will be the slide level) or you can set --slide-level=0.</p>
<p>Note: in reveal.js slide shows, if slide level is 2, a two-dimensional layout will be produced, with level-1 headings building horizontally and level-2 headings building vertically. It is not recommended that you use deeper nesting of section levels with reveal.js unless you set --slide-level=0 (which lets reveal.js produce a one-dimensional layout and only interprets horizontal rules as slide boundaries).</p> <h3>PowerPoint layout choice</h3>
<p>When creating slides, the pptx writer chooses from a number of pre-defined layouts, based on the content of the slide:</p>
<dl> 
<dt>Title Slide</dt> 
<dd>This layout is used for the initial slide, which is generated and filled from the metadata fields date, author, and title, if they are present.</dd> 
<dt>Section Header</dt> 
<dd>This layout is used for what pandoc calls “title slides”, i.e. slides which start with a header which is above the slide level in the hierarchy.</dd> 
<dt>Two Content</dt> 
<dd>This layout is used for two-column slides, i.e. slides containing a div with class columns which contains at least two divs with class column.</dd> 
<dt>Comparison</dt> 
<dd>This layout is used instead of “Two Content” for any two-column slides in which at least one column contains text followed by non-text (e.g. an image or a table).</dd> 
<dt>Content with Caption</dt> 
<dd>This layout is used for any non-two-column slides which contain text followed by non-text (e.g. an image or a table).</dd> 
<dt>Blank</dt> 
<dd>This layout is used for any slides which only contain blank content, e.g. a slide containing only speaker notes, or a slide containing only a non-breaking space.</dd> 
<dt>Title and Content</dt> 
<dd>This layout is used for all slides which do not match the criteria for another layout.</dd>
</dl>
<p>These layouts are chosen from the default pptx reference doc included with pandoc, unless an alternative reference doc is specified using --reference-doc.</p> <h3>Incremental lists</h3>
<p>By default, these writers produce lists that display “all at once.” If you want your lists to display incrementally (one item at a time), use the -i option. If you want a particular list to depart from the default, put it in a div block with class incremental or nonincremental. So, for example, using the fenced div syntax, the following would be incremental regardless of the document default:</p>
<dl> 
 
<dd> <pre>::: incremental
- Eat spaghetti
- Drink wine
:::
    </pre> </dd>
</dl>
<p>or</p>
<dl> 
 
<dd> <pre>::: nonincremental
- Eat spaghetti
- Drink wine
:::
    </pre> </dd>
</dl>
<p>While using incremental and nonincremental divs is the recommended method of setting incremental lists on a per-case basis, an older method is also supported: putting lists inside a blockquote will depart from the document default (that is, it will display incrementally without the -i option and all at once with the -i option):</p>
<dl> 
 
<dd> <pre>&gt; - Eat spaghetti
&gt; - Drink wine
    </pre> </dd>
</dl>
<p>Both methods allow incremental and nonincremental lists to be mixed in a single document.</p>
<p>If you want to include a block-quoted list, you can work around this behavior by putting the list inside a fenced div, so that it is not the direct child of the block quote:</p>
<dl> 
 
<dd> <pre>&gt; ::: wrapper
&gt; - a
&gt; - list in a quote
&gt; :::
    </pre> </dd>
</dl> <h3>Inserting pauses</h3>
<p>You can add “pauses” within a slide by including a paragraph containing three dots, separated by spaces:</p>
<dl> 
 
<dd> <pre># Slide with a pause
content before the pause
. . .
content after the pause
    </pre> </dd>
</dl>
<p>Note: this feature is not yet implemented for PowerPoint output.</p> <h3>Styling the slides</h3>
<p>You can change the style of HTML slides by putting customized CSS files in $DATADIR/s5/default (for S5), $DATADIR/slidy (for Slidy), or $DATADIR/slideous (for Slideous), where $DATADIR is the user data directory (see --data-dir, above). The originals may be found in pandoc’s system data directory (generally $CABALDIR/pandoc-VERSION/s5/default). Pandoc will look there for any files it does not find in the user data directory.</p>
<p>For dzslides, the CSS is included in the HTML file itself, and may be modified there.</p>
<p>All reveal.js configuration options can be set through variables. For example, themes can be used by setting the theme variable:</p>
<dl> 
 
<dd> <pre>-V theme=moon
    </pre> </dd>
</dl>
<p>Or you can specify a custom stylesheet using the --css option.</p>
<p>To style beamer slides, you can specify a theme, colortheme, fonttheme, innertheme, and outertheme, using the -V option:</p>
<dl> 
 
<dd> <pre>pandoc -t beamer habits.txt -V theme:Warsaw -o habits.pdf
    </pre> </dd>
</dl>
<p>Note that heading attributes will turn into slide attributes (on a &lt;div&gt; or &lt;section&gt;) in HTML slide formats, allowing you to style individual slides. In beamer, a number of heading classes and attributes are recognized as frame options and will be passed through as options to the frame: see Frame attributes in beamer, below.</p> <h3>Speaker notes</h3>
<p>Speaker notes are supported in reveal.js, PowerPoint (pptx), and beamer output. You can add notes to your Markdown document thus:</p>
<dl> 
 
<dd> <pre>::: notes
This is my note.
- It can contain Markdown
- like this list
:::
    </pre> </dd>
</dl>
<p>To show the notes window in reveal.js, press s while viewing the presentation. Speaker notes in PowerPoint will be available, as usual, in handouts and presenter view.</p>
<p>Notes are not yet supported for other slide formats, but the notes will not appear on the slides themselves.</p> <h3>Speaker notes on the title slide (PowerPoint)</h3>
<p>For PowerPoint output, the title slide is generated from the document’s YAML metadata block. To add speaker notes to this slide, use a notes field in the metadata:</p>
<dl> 
 
<dd> <pre>---
title: My Presentation
author: Jane Doe
notes: |
  Welcome everyone to this presentation.
  Remember to introduce yourself and mention the key topics.
---
    </pre> </dd>
</dl>
<p>The notes field can contain multiple paragraphs and Markdown formatting.</p> <h3>Columns</h3>
<p>To put material in side by side columns, you can use a native div container with class columns, containing two or more div containers with class column and a width attribute:</p>
<dl> 
 
<dd> <pre>:::::::::::::: {.columns}
::: {.column width=&quot;40%&quot;}
contents...
:::
::: {.column width=&quot;60%&quot;}
contents...
:::
::::::::::::::
    </pre> </dd>
</dl>
<p>Note: Specifying column widths does not currently work for PowerPoint.</p> <h3>Additional columns attributes in beamer</h3>
<p>The div containers with classes columns and column can optionally have an align attribute. The class columns can optionally have a totalwidth attribute or an onlytextwidth class.</p>
<dl> 
 
<dd> <pre>:::::::::::::: {.columns align=center totalwidth=8em}
::: {.column width=&quot;40%&quot;}
contents...
:::
::: {.column width=&quot;60%&quot; align=bottom}
contents...
:::
::::::::::::::
    </pre> </dd>
</dl>
<p>The align attributes on columns and column can be used with the values top, top-baseline, center and bottom to vertically align the columns. It defaults to top in columns.</p>
<p>The totalwidth attribute limits the width of the columns to the given value.</p>
<dl> 
 
<dd> <pre>:::::::::::::: {.columns align=top .onlytextwidth}
::: {.column width=&quot;40%&quot; align=center}
contents...
:::
::: {.column width=&quot;60%&quot;}
contents...
:::
::::::::::::::
    </pre> </dd>
</dl>
<p>The class onlytextwidth sets the totalwidth to \textwidth.</p>
<p>See Section 12.7 of the Beamer User’s Guide for more details.</p> <h3>Frame attributes in beamer</h3>
<p>Sometimes it is necessary to add the LaTeX [fragile] option to a frame in beamer (for example, when using the minted environment). This can be forced by adding the fragile class to the heading introducing the slide:</p>
<dl> 
 
<dd> <pre># Fragile slide {.fragile}
    </pre> </dd>
</dl>
<p>All of the other frame attributes described in Section 8.1 of the Beamer User’s Guide may also be used: allowdisplaybreaks, allowframebreaks, b, c, s, t, environment, label, plain, shrink, standout, noframenumbering, squeeze. allowframebreaks is recommended especially for bibliographies, as it allows multiple slides to be created if the content overfills the frame:</p>
<dl> 
 
<dd> <pre># References {.allowframebreaks}
    </pre> </dd>
</dl>
<p>In addition, the frameoptions attribute may be used to pass arbitrary frame options to a beamer slide:</p>
<dl> 
 
<dd> <pre># Heading {frameoptions=&quot;squeeze,shrink,customoption=foobar&quot;}
    </pre> </dd>
</dl> <h3>Background in reveal.js, beamer, and pptx</h3>
<p>Background images can be added to self-contained reveal.js slide shows, beamer slide shows, and pptx slide shows.</p> <h3>On all slides (beamer, reveal.js, pptx)</h3>
<p>With beamer and reveal.js, the configuration option background-image can be used either in the YAML metadata block or as a command-line variable to get the same image on every slide.</p>
<p>Note that for reveal.js, the background-image will be used as a parallaxBackgroundImage (see below).</p>
<p>For pptx, you can use a --reference-doc in which background images have been set on the relevant layouts.</p> <h3>parallaxBackgroundImage (reveal.js)</h3>
<p>For reveal.js, there is also the reveal.js-native option parallaxBackgroundImage, which produces a parallax scrolling background. You must also set parallaxBackgroundSize, and can optionally set parallaxBackgroundHorizontal and parallaxBackgroundVertical to configure the scrolling behaviour. See the reveal.js documentation for more details about the meaning of these options.</p>
<p>In reveal.js’s overview mode, the parallaxBackgroundImage will show up only on the first slide.</p> <h3>On individual slides (reveal.js, pptx)</h3>
<p>To set an image for a particular reveal.js or pptx slide, add {background-image=&quot;/path/to/image&quot;} to the first slide-level heading on the slide (which may even be empty).</p>
<p>As the HTML writers pass unknown attributes through, other reveal.js background settings also work on individual slides, including background-size, background-repeat, background-color, transition, and transition-speed. (The data- prefix will automatically be added.)</p>
<p>Note: data-background-image is also supported in pptx for consistency with reveal.js – if background-image isn’t found, data-background-image will be checked.</p> <h3>On the title slide (reveal.js, pptx)</h3>
<p>To add a background image to the automatically generated title slide for reveal.js, use the title-slide-attributes variable in the YAML metadata block. It must contain a map of attribute names and values. (Note that the data- prefix is required here, as it isn’t added automatically.)</p>
<p>For pptx, pass a --reference-doc with the background image set on the “Title Slide” layout.</p> <h3>Example (reveal.js)</h3>
<dl> 
 
<dd> <pre>---
title: My Slide Show
parallaxBackgroundImage: /path/to/my/background_image.png
title-slide-attributes:
    data-background-image: /path/to/title_image.png
    data-background-size: contain
---
## Slide One
Slide 1 has background_image.png as its background.
## {background-image=&quot;/path/to/special_image.jpg&quot;}
Slide 2 has a special image for its background, even though the heading has no content.
    </pre> </dd>
</dl> <h2>EPUBS</h2> <h3>EPUB Metadata</h3>
<p>There are two ways to specify metadata for an EPUB. The first is to use the --epub-metadata option, which takes as its argument an XML file with Dublin Core elements.</p>
<p>The second way is to use YAML, either in a YAML metadata block in a Markdown document, or in a separate YAML file specified with --metadata-file. Here is an example of a YAML metadata block with EPUB metadata:</p>
<dl> 
 
<dd> <pre>---
title:
- type: main
  text: My Book
- type: subtitle
  text: An investigation of metadata
creator:
- role: author
  text: John Smith
- role: editor
  text: Sarah Jones
identifier:
- scheme: DOI
  text: 'urn:doi:10.234234.234/33'
- scheme: ISBN-13
  text: 'urn:isbn:9780000000000'
publisher:  My Press
rights: © 2007 John Smith, CC BY-NC
ibooks:
  version: 1.3.4
...
    </pre> </dd>
</dl>
<p>The following fields are recognized:</p>
<dl> 
<dt>identifier</dt> 
<dd>Either a string value, or an object with fields text and scheme (optional), or a list of such objects. Valid values for scheme are ISBN-10, GTIN-13, UPC, ISMN-10, DOI, LCCN, GTIN-14, ISBN-13, Legal deposit number, URN, OCLC number, Co-publisher’s ISBN-13, ISMN-13, ISBN-A, JP e-code, OLCC number, JP Magazine ID, UPC-12+5, BNF Control number, ISSN-13, ARK, Digital file internal version number. In the text field, it is advisable to specify a URN as in the examples above. Note that quotes are needed around a YAML field containing a colon.</dd> 
<dt>title</dt> 
<dd>Either a string value, or an object with fields text, file-as (optional) and type (optional), or a list of such objects. Valid values for type are main, subtitle, short, collection, edition, extended.</dd> 
<dt>creator</dt> 
<dd>Either a string value, or an object with fields text, role (optional), and file-as (optional), or a list of such objects. Valid values for role are MARC relators, but pandoc will attempt to translate the human-readable versions (like “author” and “editor”) to the appropriate marc relators.</dd> 
<dt>contributor</dt> 
<dd>Same format as creator.</dd> 
<dt>date</dt> 
<dd>A string value in YYYY-MM-DD format. (Only the year is necessary.) Pandoc will attempt to convert other common date formats.</dd> 
<dt>lang (or legacy: language)</dt> 
<dd>A string value in BCP 47 format. Pandoc will default to the local language if nothing is specified.</dd> 
<dt>subject</dt> 
<dd>Either a string value, or an object with fields text, authority (optional), and term (optional), or a list of such objects. Valid values for authority are either a reserved authority value (currently AAT, BIC, BISAC, CLC, DDC, CLIL, EuroVoc, MEDTOP, LCSH, NDC, Thema, UDC, and WGS) or an absolute IRI identifying a custom scheme. Valid values for term are defined by the scheme.</dd> 
<dt>description</dt> 
<dd>A string value.</dd> 
<dt>type</dt> 
<dd>A string value.</dd> 
<dt>format</dt> 
<dd>A string value.</dd> 
<dt>relation</dt> 
<dd>A string value.</dd> 
<dt>coverage</dt> 
<dd>A string value.</dd> 
<dt>rights</dt> 
<dd>A string value.</dd> 
<dt>belongs-to-collection</dt> 
<dd>A string value. Identifies the name of a collection to which the EPUB Publication belongs.</dd> 
<dt>group-position</dt> 
<dd>The group-position field indicates the numeric position in which the EPUB Publication belongs relative to other works belonging to the same belongs-to-collection field.</dd> 
<dt>cover-image</dt> 
<dd>A string value (path to cover image).</dd> 
<dt>css (or legacy: stylesheet)</dt> 
<dd>A string value (path to CSS stylesheet).</dd> 
<dt>page-progression-direction</dt> 
<dd>Either ltr or rtl. Specifies the page-progression-direction attribute for the spine element.</dd> 
<dt>accessModes</dt> 
<dd>An array of strings (schema). Defaults to [&quot;textual&quot;].</dd> 
<dt>accessModeSufficient</dt> 
<dd>An array of strings (schema). Defaults to [&quot;textual&quot;].</dd> 
<dt>accessibilityHazards</dt> 
<dd>An array of strings (schema). Defaults to [&quot;none&quot;].</dd> 
<dt>accessibilityFeatures</dt> 
<dd>An array of strings (schema). Defaults to</dd>
<dd> <pre>- &quot;alternativeText&quot;
- &quot;readingOrder&quot;
- &quot;structuralNavigation&quot;
- &quot;tableOfContents&quot;
    </pre> </dd></dl> <dl> 
<dt>accessibilitySummary</dt> 
<dd>A string value.</dd> 
<dt>ibooks</dt> 
<dd>iBooks-specific metadata, with the following fields:</dd>
</dl> <ul> <li>version: (string)</li> <li>specified-fonts: true|false (default false)</li> <li>ipad-orientation-lock: portrait-only|landscape-only</li> <li>iphone-orientation-lock: portrait-only|landscape-only</li> <li>binding: true|false (default true)</li> <li>scroll-axis: vertical|horizontal|default</li>
</ul> <h3>The epub:type attribute</h3>
<p>For epub3 output, you can mark up the heading that corresponds to an EPUB chapter using the epub:type attribute. For example, to set the attribute to the value prologue, use this Markdown:</p>
<dl> 
 
<dd> <pre># My chapter {epub:type=prologue}
    </pre> </dd>
</dl>
<p>Which will result in:</p>
<dl> 
 
<dd> <pre>&lt;body epub:type=&quot;frontmatter&quot;&gt;
  &lt;section epub:type=&quot;prologue&quot;&gt;
    &lt;h1&gt;My chapter&lt;/h1&gt;
    </pre> </dd>
</dl>
<p>Pandoc will output &lt;body epub:type=&quot;bodymatter&quot;&gt;, unless you use one of the following values, in which case either frontmatter or backmatter will be output.</p> <dl> 
 
<dd> <pre>  epub:type of first section   epub:type of body
  ---------------------------- -------------------
  prologue                     frontmatter
  abstract                     frontmatter
  acknowledgments              frontmatter
  copyright-page               frontmatter
  dedication                   frontmatter
  credits                      frontmatter
  keywords                     frontmatter
  imprint                      frontmatter
  contributors                 frontmatter
  other-credits                frontmatter
  errata                       frontmatter
  revision-history             frontmatter
  titlepage                    frontmatter
  halftitlepage                frontmatter
  seriespage                   frontmatter
  foreword                     frontmatter
  preface                      frontmatter
  frontispiece                 frontmatter
  appendix                     backmatter
  colophon                     backmatter
  bibliography                 backmatter
  index                        backmatter
    </pre> </dd>
</dl> <h3>Linked media</h3>
<p>By default, pandoc will download media referenced from any &lt;img&gt;, &lt;audio&gt;, &lt;video&gt; or &lt;source&gt; element present in the generated EPUB, and include it in the EPUB container, yielding a completely self-contained EPUB. If you want to link to external media resources instead, use raw HTML in your source and add data-external=&quot;1&quot; to the tag with the src attribute. For example:</p>
<dl> 
 
<dd> <pre>&lt;audio controls=&quot;1&quot;&gt;
  &lt;source src=&quot;https://example.com/music/toccata.mp3&quot;
          data-external=&quot;1&quot; type=&quot;audio/mpeg&quot;&gt;
  &lt;/source&gt;
&lt;/audio&gt;
    </pre> </dd>
</dl>
<p>If the input format already is HTML then data-external=&quot;1&quot; will work as expected for &lt;img&gt; elements. Similarly, for Markdown, external images can be declared with ![img](url){external=1}. Note that this only works for images; the other media elements have no native representation in pandoc’s AST and require the use of raw HTML.</p> <h3>EPUB styling</h3>
<p>By default, pandoc will include some basic styling contained in its epub.css data file. (To see this, use pandoc --print-default-data-file epub.css.) To use a different CSS file, just use the --css command line option. A few inline styles are defined in addition; these are essential for correct formatting of pandoc’s HTML output.</p>
<p>The document-css variable may be set if the more opinionated styling of pandoc’s default HTML templates is desired (and in that case the variables defined in Variables for HTML may be used to fine-tune the style).</p> <h2>CHUNKED HTML</h2>
<p>pandoc -t chunkedhtml will produce a zip archive of linked HTML files, one for each section of the original document. Internal links will automatically be adjusted to point to the right place, images linked to under the working directory will be incorporated, and navigation links will be added. In addition, a JSON file sitemap.json will be included describing the hierarchical structure of the files.</p>
<p>If an output file without an extension is specified, then it will be interpreted as a directory and the zip archive will be automatically unpacked into it (unless it already exists, in which case an error will be raised). Otherwise a .zip file will be produced.</p>
<p>The navigation links can be customized by adjusting the template. By default, a table of contents is included only on the top page. To include it on every page, set the toc variable manually.</p> <h2>JUPYTER NOTEBOOKS</h2>
<p>When creating a Jupyter notebook, pandoc will try to infer the notebook structure. Code blocks with the class code will be taken as code cells, and intervening content will be taken as Markdown cells. Attachments will automatically be created for images in Markdown cells. Metadata will be taken from the jupyter metadata field. For example:</p>
<dl> 
 
<dd> <pre>---
title: My notebook
jupyter:
  nbformat: 4
  nbformat_minor: 5
  kernelspec:
     display_name: Python 2
     language: python
     name: python2
  language_info:
     codemirror_mode:
       name: ipython
       version: 2
     file_extension: &quot;.py&quot;
     mimetype: &quot;text/x-python&quot;
     name: &quot;python&quot;
     nbconvert_exporter: &quot;python&quot;
     pygments_lexer: &quot;ipython2&quot;
     version: &quot;2.7.15&quot;
---
# Lorem ipsum
**Lorem ipsum** dolor sit amet, consectetur adipiscing elit. Nunc luctus
bibendum felis dictum sodales.
``` code
print(&quot;hello&quot;)
```
## Pyout
``` code
from IPython.display import HTML
HTML(&quot;&quot;&quot;
&lt;script&gt;
console.log(&quot;hello&quot;);
&lt;/script&gt;
&lt;b&gt;HTML&lt;/b&gt;
&quot;&quot;&quot;)
```
## Image
This image ![image](myimage.png) will be
included as a cell attachment.
    </pre> </dd>
</dl>
<p>If you want to add cell attributes, group cells differently, or add output to code cells, then you need to include divs to indicate the structure. You can use either fenced divs or native divs for this. Here is an example:</p>
<dl> 
 
<dd> <pre>:::::: {.cell .markdown}
# Lorem
**Lorem ipsum** dolor sit amet, consectetur adipiscing elit. Nunc luctus
bibendum felis dictum sodales.
::::::
:::::: {.cell .code execution_count=1}
``` {.python}
print(&quot;hello&quot;)
```
::: {.output .stream .stdout}
```
hello
```
:::
::::::
:::::: {.cell .code execution_count=2}
``` {.python}
from IPython.display import HTML
HTML(&quot;&quot;&quot;
&lt;script&gt;
console.log(&quot;hello&quot;);
&lt;/script&gt;
&lt;b&gt;HTML&lt;/b&gt;
&quot;&quot;&quot;)
```
::: {.output .execute_result execution_count=2}
```{=html}
&lt;script&gt;
console.log(&quot;hello&quot;);
&lt;/script&gt;
&lt;b&gt;HTML&lt;/b&gt;
hello
```
:::
::::::
    </pre> </dd>
</dl>
<p>If you include raw HTML or TeX in an output cell, use the raw attribute, as shown in the last cell of the example above. Although pandoc can process “bare” raw HTML and TeX, the result is often interspersed raw elements and normal textual elements, and in an output cell pandoc expects a single, connected raw block. To avoid using raw HTML or TeX except when marked explicitly using raw attributes, we recommend specifying the extensions -raw_html-raw_tex+raw_attribute when translating between Markdown and ipynb notebooks.</p>
<p>Note that options and extensions that affect reading and writing of Markdown will also affect Markdown cells in ipynb notebooks. For example, --wrap=preserve will preserve soft line breaks in Markdown cells; --markdown-headings=setext will cause Setext-style headings to be used; and --preserve-tabs will prevent tabs from being turned to spaces.</p> <h2>VIMDOC</h2>
<p>Vimdoc writer generates Vim help files and makes use of the following metadata variables:</p>
<dl> 
 
<dd> <pre>abstract<b>:</b> &quot;A short description&quot;
author<b>:</b> Author
title<b>:</b> Title
<i># Vimdoc-specific</i>
filename<b>:</b> &quot;definition-lists.txt&quot;
vimdoc-prefix<b>:</b> pandoc
    </pre> </dd>
</dl>
<p>Complete header requires abstract, author, title and filename to be set. Compiling file with such metadata produces the following file (assumes --standalone, see Templates):</p>
<dl> 
 
<dd> <pre>*definition-lists.txt*  A short description
                            Title by Author
                                 Type |gO| to see the table of contents.
[...]
 vim:tw=72:sw=4:ts=4:ft=help:norl:et:
    </pre> </dd>
</dl>
<p>If vimdoc-prefix is set, all non-command tags are prefixed with its value, it is used to prevent tag collision: all headers have a tag (either inferred or explicit) and multiple help pages can have the same header names, therefore collision is to be expected. Let our input be the following markdown file:</p>
<dl> 
 
<dd> <pre>## Header
<b><i>`:[range]Fnl {expr}`</i></b>{#:Fnl}
:   Evaluates {expr} or range
<b><i>`vim.b`</i></b>{#vim.b}
:   Buffer-scoped (<b><i>`:h b:`</i></b>) variables for the current buffer. Invalid or unset
    key returns <b><i>`nil`</i></b>. Can be indexed with an integer to access variables for a
    specific buffer.
<i>[</i>Span<i>]</i>{#span}
:   generic inline container for phrasing content, which does not inherently
    represent anything.
    </pre> </dd>
</dl>
<p>Convert it to vimdoc:</p>
<dl> 
 
<dd> <pre>------------------------------------------------------------------------
Header                                                            *header*
:[range]Fnl {expr}                                                  *:Fnl*
    Evaluates {expr} or range
`vim.b`                                                            *vim.b*
    Buffer-scoped (|b:|) variables for the current buffer. Invalid or
    unset key returns `nil`. Can be indexed with an integer to access
    variables for a specific buffer.
Span                                                                *span*
    generic inline container for phrasing content, which does not
    inherently represent anything.
    </pre> </dd>
</dl>
<p>Convert it to vimdoc with metadata variable set (e.g. with -M vimdoc-prefix=pandoc)</p>
<dl> 
 
<dd> <pre>------------------------------------------------------------------------
Header                                                     *pandoc-header*
:[range]Fnl {expr}                                                  *:Fnl*
    Evaluates {expr} or range
`vim.b`                                                     *pandoc-vim.b*
    Buffer-scoped (|b:|) variables for the current buffer. Invalid or
    unset key returns `nil`. Can be indexed with an integer to access
    variables for a specific buffer.
Span                                                         *pandoc-span*
    generic inline container for phrasing content, which does not
    inherently represent anything.
    </pre> </dd>
</dl>
<p>vim.b and Span got their prefixes but not :Fnl because ex-commands (those starting with :) don’t get a prefix, since they are considered unique across help pages.</p>
<p>In both cases :help b: became reference |b:| (also works with :h b:). Links pointing to either https://vimhelp.org/ or https://neovim.io/doc/user become references too.</p>
<p>Vim traditionally wraps at 78, but Pandoc defaults to 72. Use --columns 78 to match Vim.</p> <h2>SYNTAX HIGHLIGHTING</h2>
<p>Pandoc will automatically highlight syntax in fenced code blocks that are marked with a language name. The Haskell library skylighting is used for highlighting. Currently highlighting is supported only for HTML, EPUB, Docx, Ms, Man, Typst, and LaTeX/PDF output. To see a list of language names that pandoc will recognize, type pandoc --list-highlight-languages.</p>
<p>The color scheme can be selected using the --syntax-highlighting option. The default color scheme is pygments, which imitates the default color scheme used by the Python library pygments (though pygments is not actually used to do the highlighting). To see a list of highlight styles, type pandoc --list-highlight-styles.</p>
<p>If you are not satisfied with the predefined styles, you can use --print-highlight-style to generate a JSON .theme file which can be modified and used as the argument to --syntax-highlighting. To get a JSON version of the pygments style, for example:</p>
<dl> 
 
<dd> <pre>pandoc -o my.theme --print-highlight-style pygments
    </pre> </dd>
</dl>
<p>Then edit my.theme and use it like this:</p>
<dl> 
 
<dd> <pre>pandoc --syntax-highlighting my.theme
    </pre> </dd>
</dl>
<p>If you are not satisfied with the built-in highlighting, or you want to highlight a language that isn’t supported, you can use the --syntax-definition option to load a KDE-style XML syntax definition file. Before writing your own, have a look at KDE’s repository of syntax definitions.</p>
<p>If you receive an error that pandoc “Could not read highlighting theme”, check that the JSON file is encoded with UTF-8 and has no Byte-Order Mark (BOM).</p>
<p>To disable highlighting, use --syntax-highlighting=none.</p>
<p>To use a format’s idiomatic syntax highlighting instead of pandoc’s built-in highlighting, use --syntax-highlighting=idiomatic. Currently, idiomatic only affects the following formats:</p>
<ul> <li>In reveal.js, it causes reveal.js’s highlighting plugin to be used for source code highlighting. The style may be customized by setting the highlightjs-theme variable.</li> <li>In Typst, it causes Typst’s built-in highlighting to be used. (This is also the default for Typst.)</li> <li>In LaTeX, it causes the listings package to be used. Note that listings does not support multi-byte encoding for source code. To handle UTF-8 you would need to use a custom template. This issue is fully documented here: Encoding issue with the listings package.</li> <li>In other formats, idiomatic will have the same result as default.</li>
</ul> <h2>CUSTOM STYLES</h2>
<p>Custom styles can be used in the docx, odt and ICML formats.</p> <h3>Output</h3>
<p>By default, pandoc’s odt, docx and ICML output applies a predefined set of styles for blocks such as paragraphs and block quotes, and uses largely default formatting (italics, bold) for inlines. This will work for most purposes, especially alongside a reference doc file. However, if you need to apply your own styles to blocks, or match a preexisting set of styles, pandoc allows you to define custom styles for blocks and text using divs and spans, respectively.</p>
<p>If you define a Div, Span, or Table with the attribute custom-style, pandoc will apply your specified style to the contained elements (with the exception of elements whose function depends on a style, like headings, code blocks, block quotes, or links). So, for example, using the bracketed_spans syntax,</p>
<dl> 
 
<dd> <pre>[Get out]{custom-style=&quot;Emphatically&quot;}, he said.
    </pre> </dd>
</dl>
<p>would produce a file with “Get out” styled with character style Emphatically. Similarly, using the fenced_divs syntax,</p>
<dl> 
 
<dd> <pre>Dickinson starts the poem simply:
::: {custom-style=&quot;Poetry&quot;}
| A Bird came down the Walk---
| He did not know I saw---
:::
    </pre> </dd>
</dl>
<p>would style the two contained lines with the Poetry paragraph style.</p>
<p>Styles will be defined in the output file as inheriting from normal text (docx) or Default Paragraph Style (odt), if the styles are not yet in your reference doc. If they are already defined, pandoc will not alter the definition.</p>
<p>This feature allows for greatest customization in conjunction with pandoc filters. If you want all paragraphs after block quotes to be indented, you can write a filter to apply the styles necessary. If you want all italics to be transformed to the Emphasis character style (perhaps to change their color), you can write a filter which will transform all italicized inlines to inlines within an Emphasis custom-style span.</p>
<p>For docx or odt output, you don’t need to enable any extensions for custom styles to work.</p>
<p>For icml output, you can also set an object-style in images:</p>
<dl> 
 
<dd> <pre>![Image with object style](myImage.jpg){object-style=&quot;fixedSizeImage&quot;}
    </pre> </dd>
</dl>
<p>In InDesign you’ll see that object style given to the image, and you’ll be able to customize it, or load its definition from a template of yours.</p> <h3>Input</h3>
<p>The docx reader, by default, only reads those styles that it can convert into pandoc elements, either by direct conversion or interpreting the derivation of the input document’s styles.</p>
<p>By enabling the styles extension in the docx reader (-f docx+styles), you can produce output that maintains the styles of the input document, using the custom-style class. A custom-style attribute will be added for each style. Divs will be created to hold the paragraph styles, and Spans to hold the character styles. Table styles will be applied directly to the Table.</p>
<p>For example, using the custom-style-reference.docx file in the test directory, we have the following different outputs:</p>
<p>Without the +styles extension:</p>
<dl> 
 
<dd> <pre>$ pandoc test/docx/custom-style-reference.docx -f docx -t markdown
This is some text.
This is text with an *emphasized* text style. And this is text with a
**strengthened** text style.
&gt; Here is a styled paragraph that inherits from Block Text.
    </pre> </dd>
</dl>
<p>And with the extension:</p>
<dl> 
 
<dd> <pre>$ pandoc test/docx/custom-style-reference.docx -f docx+styles -t markdown
::: {custom-style=&quot;First Paragraph&quot;}
This is some text.
:::
::: {custom-style=&quot;Body Text&quot;}
This is text with an [emphasized]{custom-style=&quot;Emphatic&quot;} text style.
And this is text with a [strengthened]{custom-style=&quot;Strengthened&quot;}
text style.
:::
::: {custom-style=&quot;My Block Style&quot;}
&gt; Here is a styled paragraph that inherits from Block Text.
:::
    </pre> </dd>
</dl>
<p>With these custom styles, you can use your input document as a reference-doc while creating docx output (see below), and maintain the same styles in your input and output files.</p> <h2>CUSTOM READERS AND WRITERS</h2>
<p>Pandoc can be extended with custom readers and writers written in Lua. (Pandoc includes a Lua interpreter, so Lua need not be installed separately.)</p>
<p>To use a custom reader or writer, simply specify the path to the Lua script in place of the input or output format. For example:</p>
<dl> 
 
<dd> <pre>pandoc -t data/sample.lua
pandoc -f my_custom_markup_language.lua -t latex -s
    </pre> </dd>
</dl>
<p>If the script is not found relative to the working directory, it will be sought in the custom subdirectory of the user data directory (see --data-dir).</p>
<p>A custom reader is a Lua script that defines one function, Reader, which takes a string as input and returns a Pandoc AST. See the Lua filters documentation for documentation of the functions that are available for creating pandoc AST elements. For parsing, the lpeg parsing library is available by default. To see a sample custom reader:</p>
<dl> 
 
<dd> <pre>pandoc --print-default-data-file creole.lua
    </pre> </dd>
</dl>
<p>If you want your custom reader to have access to reader options (e.g. the tab stop setting), you give your Reader function a second options parameter.</p>
<p>A custom writer is a Lua script that defines a function that specifies how to render each element in a Pandoc AST. See the djot-writer.lua for a full-featured example.</p>
<p>Note that custom writers have no default template. If you want to use --standalone with a custom writer, you will need to specify a template manually using --template or add a new default template with the name default.NAME_OF_CUSTOM_WRITER.lua to the templates subdirectory of your user data directory (see Templates).</p> <h2>REPRODUCIBLE BUILDS</h2>
<p>Some of the document formats pandoc targets (such as EPUB, docx, and ODT) include build timestamps in the generated document. That means that the files generated on successive builds will differ, even if the source does not. To avoid this, set the SOURCE_DATE_EPOCH environment variable, and the timestamp will be taken from it instead of the current time. SOURCE_DATE_EPOCH should contain an integer unix timestamp (specifying the number of seconds since midnight UTC January 1, 1970).</p>
<p>For reproducible builds with LaTeX, you can either specify the pdf-trailer-id in the metadata or leave it undefined, in which case pandoc will create a trailer-id based on a hash of the SOURCE_DATE_EPOCH and the document’s contents.</p>
<p>Some document formats also include a unique identifier. For EPUB, this can be set explicitly by setting the identifier metadata field (see EPUB Metadata, above).</p> <h2>ACCESSIBLE PDFS AND PDF ARCHIVING STANDARDS</h2>
<p>PDF is a flexible format, and using PDF in certain contexts requires additional conventions. For example, PDFs are not accessible by default; they define how characters are placed on a page but do not contain semantic information on the content. However, it is possible to generate accessible PDFs, which use tagging to add semantic information to the document.</p>
<p>Pandoc defaults to LaTeX to generate PDF. LaTeX’s \DocumentMetadata interface supports PDF standards and tagging when using LuaLaTeX; set the pdfstandard variable to enable this (see below). For older LaTeX installations, alternative engines must be used.</p>
<p>The PDF standards PDF/A and PDF/UA define further restrictions intended to optimize PDFs for archiving and accessibility. Tagging is commonly used in combination with these standards to ensure best results.</p>
<p>Note, however, that standard compliance depends on many things, including the colorspace of embedded images. Pandoc cannot check this, and external programs must be used to ensure that generated PDFs are in compliance.</p> <h3>LaTeX</h3>
<p>Set the pdfstandard variable to produce tagged PDFs conforming to PDF/A, PDF/X, or PDF/UA standards. For example:</p>
<dl> 
 
<dd> <pre>pandoc -V pdfstandard=ua-2 --pdf-engine=lualatex doc.md -o doc.pdf
    </pre> </dd>
</dl>
<p>Multiple standards can be combined:</p>
<dl> 
 
<dd> <pre>---
pdfstandard:
  - ua-2
  - a-4f
---
    </pre> </dd>
</dl>
<p>The required PDF version is inferred automatically. This feature requires LuaLaTeX in TeX Live 2025 with LaTeX kernel 2025-06-01 or newer.</p> <h3>ConTeXt</h3>
<p>ConTeXt always produces tagged PDFs, but the quality depends on the input. The default ConTeXt markup generated by pandoc is optimized for readability and reuse, not tagging. Enable the tagging format extension to force markup that is optimized for tagging. For example:</p>
<dl> 
 
<dd> <pre>pandoc -t context+tagging doc.md -o doc.pdf
    </pre> </dd>
</dl>
<p>A recent context version should be used, as older versions contained a bug that lead to invalid PDF metadata.</p> <h3>WeasyPrint</h3>
<p>The HTML-based engine WeasyPrint includes experimental support for PDF/A and PDF/UA since version 57. Tagged PDFs can created with</p>
<dl> 
 
<dd> <pre>pandoc --pdf-engine=weasyprint \
       --pdf-engine-opt=--pdf-variant=pdf/ua-1 ...
    </pre> </dd>
</dl>
<p>The feature is experimental and standard compliance should not be assumed.</p> <h3>Prince XML</h3>
<p>The non-free HTML-to-PDF converter prince has extensive support for various PDF standards as well as tagging. E.g.:</p>
<dl> 
 
<dd> <pre>pandoc --pdf-engine=prince \
       --pdf-engine-opt=--tagged-pdf ...
    </pre> </dd>
</dl>
<p>See the prince documentation for more info.</p> <h3>Typst</h3>
<p>Typst 0.12 can produce PDF/A-2b:</p>
<dl> 
 
<dd> <pre>pandoc --pdf-engine=typst --pdf-engine-opt=--pdf-standard=a-2b ...
    </pre> </dd>
</dl> <h3>Word Processors</h3>
<p>Word processors like LibreOffice and MS Word can also be used to generate standardized and tagged PDF output. Pandoc does not support direct conversions via these tools. However, pandoc can convert a document to a docx or odt file, which can then be opened and converted to PDF with the respective word processor. See the documentation for Word and LibreOffice.</p> <h2>RUNNING PANDOC AS A WEB SERVER</h2>
<p>If you rename (or symlink) the pandoc executable to pandoc-server, or if you call pandoc with server as the first argument, it will start up a web server with a JSON API. This server exposes most of the conversion functionality of pandoc. For full documentation, see the pandoc-server man page.</p>
<p>If you rename (or symlink) the pandoc executable to pandoc-server.cgi, it will function as a CGI program exposing the same API as pandoc-server.</p>
<p>pandoc-server is designed to be maximally secure; it uses Haskell’s type system to provide strong guarantees that no I/O will be performed on the server during pandoc conversions.</p> <h2>RUNNING PANDOC AS A LUA INTERPRETER</h2>
<p>Calling the pandoc executable under the name pandoc-lua or with lua as the first argument will make it function as a standalone Lua interpreter. The behavior is mostly identical to that of the standalone lua executable, version 5.4. All pandoc.* packages, as well as the packages re and lpeg, are available via global variables. Furthermore, the globals PANDOC_VERSION, PANDOC_STATE, and PANDOC_API_VERSION are set at startup. For full documentation, see the pandoc-lua man page.</p> <h2>A NOTE ON SECURITY</h2>
<dl> 
<dt>1.</dt> 
<dd>Although pandoc itself will not create or modify any files other than those you explicitly ask it create (with the exception of temporary files used in producing PDFs), a filter or custom writer could in principle do anything on your file system. Please audit filters and custom writers very carefully before using them.</dd> 
<dt>2.</dt> 
<dd>If you want to use pandoc in a web application that accepts untrusted user input, you should be aware that running pandoc in this context requires special precautions, or you risk exfiltration of the contents of local files, or worse. In particular:</dd>
</dl> <ul> <li>Several input formats (including LaTeX, Org, RST, and Typst) support include directives that allow the contents of a file to be included in the output. An untrusted attacker could use these to view the contents of files on the file system. Using the --sandbox option will protect against this threat.</li> <li>Several output formats (including RTF, FB2, HTML with --self-contained, EPUB, Docx, and ODT) will embed encoded or raw images into the output file. An untrusted attacker could exploit this to view the contents of non-image files on the file system. Using the --sandbox option will protect against this threat, but will also prevent including images in these formats.</li> <li>In reading HTML files, pandoc will attempt to include the contents of iframe elements by fetching content from the local file or URL specified by src. If untrusted HTML is processed on a server, this has the potential to reveal anything readable by the process running the server or to enable server-side request forgery (SSRF) attacks (CVE-2025-51591). To mitigate such attacks, use --sandbox or -f html+raw_html (which causes the whole iframe to be parsed as a raw HTML block).</li> <li>Using pandoc with --pdf-engine introduces additional risks, which cannot be mitigated by using --sandbox. For example, in wkhtmltopdf the footer-html and header-html metadata fields will be passed directly to wkhtmltopdf as --footer-html and --header-html arguments, and by using a file: URIs with these, one could exfiltrate local files. In addition, using --pdf-engine=wkhtmltopdf with -f html+raw_html enables an SSRF vulnerability in wkhtmltopdf (CVE-2022-35583). Note that [wkhtmltopdf) is deprecated and its authors recommend not to use it with any untrusted input. However, there may be similar issues with other pdf-engines. Anyone including a pdf-engine in a pandoc command run on untrusted input should audit the engine carefully and carefully control the use of --pdf-engine-opt.</li>
</ul>
<p>Here are some alternatives for safe use of pandoc in a web application:</p>
<ul> <li>Use pandoc server to spin up a local web server, and have your application make requests to it. The server runs in sandboxed mode and will not be able to read files or use filters.</li> <li>Use the WASM version of pandoc. This allows the use of Lua filters, but everything runs in an isolated WASM sandbox.</li> <li>Use pandoc --sandbox. However, be aware that the sandbox function only affects readers and writers, and security issues can arise if you use it together with --filter or --pdf-engine.</li>
</ul> <dl> 
<dt>3.</dt> 
<dd>The HTML generated by pandoc is not guaranteed to be safe. If raw_html is enabled for the Markdown input, users can inject arbitrary HTML. Even if raw_html is disabled, users can include dangerous content in URLs and attributes. To be safe, you should run all HTML generated from untrusted user input through an HTML sanitizer.</dd> 
<dt>4.</dt> 
<dd>Pandoc’s parsers can exhibit pathological performance on some corner cases. It is wise to put any pandoc operations under a timeout, to avoid DOS attacks that exploit these issues. If you are using the pandoc executable, you can add the command line options +RTS -M512M -RTS (for example) to limit the heap size to 512MB. Note that the commonmark parser (including commonmark_x and gfm) is much less vulnerable to pathological performance than the markdown parser, so it is a better choice when processing untrusted input.</dd> 
<dt>5.</dt> 
<dd>If your application uses pandoc as a Haskell library (rather than shelling out to the executable), it is possible to use it in a mode that fully isolates pandoc from your file system, by running the pandoc operations in the PandocPure monad. See the document Using the pandoc API for more details. (This corresponds to the use of the --sandbox option on the command line.)</dd>
</dl> <h2>AUTHORS</h2>
<p>Copyright 2006–2024 John MacFarlane (jgm@berkeley.edu). Released under the GPL, version 2 or greater. This software carries no warranty of any kind. (See COPYRIGHT for full copyright and warranty notices.) For a full list of contributors, see the file AUTHORS.md in the pandoc source code.</p>
<p>The Pandoc source code may be downloaded from &lt;https://hackage.haskell.org/package/pandoc&gt; or &lt;https://github.com/jgm/pandoc/releases&gt;. Further documentation is available at &lt;https://pandoc.org&gt;.</p>
