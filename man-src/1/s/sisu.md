---
title: "sisu(1)"
name: "sisu"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sisu/"
description: "SiSU – Structured information, Serialized Units - a document publishing system, postgresql dependency package"
---

<p>sisu – documents: markup, structuring, publishing in multiple standard formats, and search</p> <h2>SYNOPSIS</h2>
<p>sisu [-short-options|--long-options] [filename/wildcard]</p><p>sisu [-abCcDdeFGghIikLMmNnoPpQqRrSsTtUuVvWwXxYyZ_0-9] [filename/wildcard]</p><p>sisu --txt --html --epub --odt --pdf --wordmap --sqlite --manpage --texinfo --sisupod --source --qrcode [filename/wildcard]</p><p>sisu [-Ddcv] [instruction] [filename/wildcard]</p><pre><code>sisu --pg (--createdb|update [filename/wildcard]|--dropall)</code></pre><p>sisu [operations]</p><p>sisu [-CcFLSVvW]</p><pre><code>sisu (--configure|--webrick|--sample-search-form)</code></pre><h2>SISU - MANUAL,</h2>
<p>RALPH AMISSAH</p>
  <h2>INTRODUCTION - WHAT IS SISU?</h2>
<p><b>SiSU</b> is a lightweight markup based document creation and publishing framework that is controlled from the command line. Prepare documents for <b>SiSU</b> using your text editor of choice, then use <b>SiSU</b> to generate various output document formats.</p>
<p>From a single lightly prepared document (plain-text <i>UTF-8</i> ) sisu custom builds several standard output formats which share a common (text object) numbering system for citation of content within a document (that also has implications for search). The sisu engine works with an abstraction of the document's structure and content from which it is possible to generate different forms of representation of the document. <b>SiSU</b> produces: plain-text, <i>HTML,</i> <i>XHTML,</i> <i>XML,</i> <i>EPUB,</i> <i>ODF:</i> <i>ODT</i> (Opendocument), <i>LaTeX,</i> <i>PDF,</i> and populates an <i>SQL</i> database ( <i>PostgreSQL</i> or <i>SQLite</i> ) with text objects, roughly, paragraph sized chunks so that document searches are done at this level of granularity.</p>
<p>Outputs share a common citation numbering system, associated with text objects and any semantic meta-data provided about the document.</p>

<p><b>SiSU</b> also provides concordance files, document content certificates and manifests of generated output. Book indexes may be made.</p>
<p>Some document markup samples are provided in the package sisu -markup-samples. Homepages:</p>
<p>* &lt;http://www.sisudoc.org/&gt;</p>
<p>* &lt;http://www.jus.uio.no/sisu&gt;</p>

  <h2>DESCRIPTION</h2>
<p><b>SiSU</b> is a document publishing system, that from a simple single marked-up document, produces multiple output formats including: <i>plaintext,</i> <i>HTML,</i> <i>XHTML,</i> <i>XML,</i> <i>EPUB,</i> <i>ODT</i> ( <i>OpenDocument</i> ( <i>ODF</i> ) text), <i>LaTeX,</i> <i>PDF,</i> info, and <i>SQL</i> ( <i>PostgreSQL</i> and <i>SQLite</i> ) , which share text object numbers (&quot;object citation numbering&quot;) and the same document structure information. For more see: &lt;http://sisudoc.org&gt; or &lt;http://www.jus.uio.no/sisu&gt;</p> <h2>DOCUMENT PROCESSING COMMAND FLAGS</h2>
<dl> 
<dt><b>-[0-9] [filename/wildcard]</b></dt> 
<dd>see --act</dd> 
<dt><b>--ao [filename/wildcard/url]</b></dt> 
<dd>assumed for most other flags, creates new intermediate files for processing (abstract objects, document abstraction) that is used in all subsequent processing of other output. This step is assumed for most processing flags. To skip it see -n. Alias -m.</dd> 
<dt><b>--act[s0-9] [filename/wildcard]</b></dt> 
<dd>--act0 to --act9 configurable shortcuts for multiple flags, -0 to -9 synonyms, configure in sisurc.yml; sisu default action on a specified file where no flag is provided is --act0; --act or --acts for information on current actions ascribed to --act0 to --act9</dd> 
<dt><b>--asciidoc [filename/wildcard]</b></dt> 
<dd>asciidoc, smart text (not available)</dd> 
<dt><b>-b [filename/wildcard]</b></dt> 
<dd>see --xhtml</dd> 
<dt><b>--by-*</b></dt> 
<dd>see --output-by-*</dd> 
<dt><b>-C</b></dt> 
<dd>configure/initialise shared output directory files initialize shared output directory (config files such as css and dtd files are not updated if they already exist unless modifier is used). -C --init-site configure/initialise site more extensive than -C on its own, shared output directory files/force update, existing shared output config files such as css and dtd files are updated if this modifier is used.</dd> 
<dt><b>-c [filename/wildcard]</b></dt> 
<dd>see --color-toggle</dd> 
<dt><b>--color</b></dt> 
<dd>see --color-on</dd> 
<dt><b>--color-off</b></dt> 
<dd>turn off color in output to terminal</dd> 
<dt><b>--color-on</b></dt> 
<dd>turn on color in output to terminal</dd> 
<dt><b>--color-toggle [filename/wildcard]</b></dt> 
<dd>screen toggle ansi screen colour on or off depending on default set (unless -c flag is used: if sisurc colour default is set to 'true', output to screen will be with colour, if sisurc colour default is set to 'false' or is undefined screen output will be without colour). Alias -c</dd> 
<dt><b>--configure</b></dt> 
<dd>configure/initialise shared output directory files initialize shared output directory (config files such as css and dtd files are not updated if they already exist unless modifier is used). The equivalent of: -C --init-site configure/initialise site, more extensive than -C on its own, shared output directory files/force update, existing shared output config files such as css and dtd files are updated if -CC is used.</dd> 
<dt><b>--concordance [filename/wildcard]</b></dt> 
<dd>produces concordance (wordmap) a rudimentary index of all the words in a document. (Concordance files are not generated for documents of over 260,000 words unless this limit is increased in the file sisurc.yml). Alias -w</dd> 
<dt><b>-d [filename/wildcard/url]</b></dt> 
<dd>see --docbook</dd> 
<dt><b>--dal [filename/wildcard/url]</b></dt> 
<dd>(abstract objects, document abstraction renamed abstract objects in sisu5) see --ao</dd> 
<dt><b>--delete [filename/wildcard]</b></dt> 
<dd>see --zap</dd> 
<dt><b>--digests [filename/wildcard/url]</b></dt> 
<dd>document digest or document content certificate ( DCC ) as sha digest tree of the document: the digest for the document, and digests for each object contained within the document (together with information on software versions that produced it) (digest.txt). --digests -V for verbose digest output to screen.</dd> 
<dt><b>--docbook [filename/wildcard/url]</b></dt> 
<dd>docbook xml</dd> 
<dt><b>--dom [filename/wildcard/url]</b></dt> 
<dd>see --xml-dom</dd> 
<dt><b>--dump[=directory_path] [filename/wildcard]</b></dt> 
<dd>places output in directory specified, if none is specified in the current directory (pwd). Unlike using default settings <i>HTML</i> files have embedded css. Compare --redirect</dd> 
<dt><b>-e [filename/wildcard]</b></dt> 
<dd>see --epub</dd> 
<dt><b>--epub [filename/wildcard]</b></dt> 
<dd>produces an epub document, [sisu version &gt;=2 ] (filename.epub). Alias -e</dd> 
<dt><b>--errors-as-warnings</b></dt> 
<dd>override stop processing on error. Alias --no-stop</dd> 
<dt><b>--exc-*</b></dt> 
<dd>exclude output feature, overrides configuration settings --exc-numbering, see --exc-ocn; --exc-ocn, (exclude &quot;object citation numbering&quot;, (switches off object citation numbers), affects html (seg, scroll), epub, xhtml, xml, pdf) ; --exc-toc, (exclude table of contents, affects html (scroll), epub, pdf) ; --exc-links-to-manifest, --exc-manifest-links, (exclude links to manifest, affects html (seg, scroll)); --exc-search-form, (exclude search form, affects html (seg, scroll), manifest); --exc-minitoc, (exclude mini table of contents, affects html (seg), concordance, manifest); --exc-manifest-minitoc, (exclude mini table of contents, affects manifest); --exc-html-minitoc, (exclude mini table of contents, affects html (seg), concordance); --exc-html-navigation, (exclude navigation, affects html (seg)); --exc-html-navigation-bar, (exclude navigation bar, affects html (seg)); --exc-html-search-form, (exclude search form, affects html (seg, scroll)); --exc-html-right-pane, (exclude right pane/column, affects html (seg, scroll)); --exc-html-top-band, (exclude top band, affects html (seg, scroll), concordance (minitoc forced on to provide seg navigation)); --exc-segsubtoc (exclude sub table of contents, affects html (seg), epub) ; see also --inc-*</dd> 
<dt><b>-F [--webserv=webrick]</b></dt> 
<dd>see --sample-search-form</dd> 
<dt><b>-f [optional string part of filename]</b></dt> 
<dd>see --find</dd> 
<dt><b>--fictionbook [filename/wildcard/url]</b></dt> 
<dd>fictionbook xml (not available)</dd> 
<dt><b>--find [optional string part of filename]</b></dt> 
<dd>see --glob</dd> 
<dt><b>-G [optional string part of filename]</b></dt> 
<dd>see --glob</dd> 
<dt><b>-g [filename/wildcard]</b></dt> 
<dd>see --git</dd> 
<dt><b>--git [filename/wildcard]</b></dt> 
<dd>produces or updates markup source file structure in a git repo (experimental and subject to change). Alias -g</dd> 
<dt><b>--glob [optional string part of filename]</b></dt> 
<dd>without match string, glob all .sst .ssm files in directory (including language subdirectories). With match string, find files that match given string in directory (including language subdirectories). Alias -G, -f, --find</dd> 
<dt><b>-h [filename/wildcard]</b></dt> 
<dd>see --html</dd> 
<dt><b>--harvest *.ss[tm]</b></dt> 
<dd>makes two lists of sisu output based on the sisu markup documents in a directory: list of author and authors works (year and titles), and; list by topic with titles and author. Makes use of header metadata fields (author, title, date, topic_register). Can be used with maintenance (-M) and remote placement (-R) flags.</dd> 
<dt><b>--html [filename/wildcard]</b></dt> 
<dd>produces html output, in two forms (i) segmented text with table of contents (toc.html and index.html) and (ii) the document in a single file (scroll.html). Alias -h</dd> 
<dt><b>--html-scroll [filename/wildcard]</b></dt> 
<dd>produces html output, the document in a single file (scroll.html) only. Compare --html-seg and --html</dd> 
<dt><b>--html-seg [filename/wildcard]</b></dt> 
<dd>produces html output, segmented text with table of contents (toc.html and index.html). Compare --html-scroll and --html</dd> 
<dt><b>--html-strict [filename/wildcard]</b></dt> 
<dd>produces html with --strict option. see --strict</dd> 
<dt><b>-I [filename/wildcard]</b></dt> 
<dd>see --texinfo</dd> 
<dt><b>-i [filename/wildcard]</b></dt> 
<dd>see --manpage</dd> 
<dt><b>--i18n-*</b></dt> 
<dd>these flags affect output by filetype and filename): --i18n-mono (--monolingual) output filenames without language code for default language ('en' or as set); --i18n-multi (--multilingual) language code provided as part of the output filename, this is the default. Where output is in one language only the language code may not be desired. see also --output-by-*</dd> 
<dt><b>--inc-*</b></dt> 
<dd>include output feature, overrides configuration settings, (usually the default if none set), has precedence over --exc-* (exclude output feature). Some detail provided under --exc-*, see --exc-*</dd> 
<dt><b>-j [filename/wildcard]</b></dt> 
<dd>copies images associated with a file for use by html, xhtml &amp; xml outputs (automatically invoked by --dump &amp; redirect).</dd> 
<dt><b>-k</b></dt> 
<dd>see --color-off</dd> 
<dt><b>--keep-processing-files [filename/wildcard/url]</b></dt> 
<dd>see --maintenance</dd> 
<dt><b>-M [filename/wildcard/url]</b></dt> 
<dd>see --maintenance</dd> 
<dt><b>-m [filename/wildcard/url]</b></dt> 
<dd>see --dal (document abstraction level/layer)</dd> 
<dt><b>--machine [filename/wildcard/url]</b></dt> 
<dd>see --dal (document abstraction level/layer)</dd> 
<dt><b>--maintenance [filename/wildcard/url]</b></dt> 
<dd>maintenance mode, interim processing files are preserved and their locations indicated. (also see -V). Aliases -M and --keep-processing-files.</dd> 
<dt><b>--manifest [filename/wildcard]</b></dt> 
<dd>produces an html summary of output generated (hyperlinked to content) and document specific metadata (sisu_manifest.html). This step is assumed for most processing flags.</dd> 
<dt><b>--manpage [filename/wildcard]</b></dt> 
<dd>produces man page of file, not suitable for all outputs. Alias -i</dd> 
<dt><b>--markdown [filename/wildcard/url]</b></dt> 
<dd>markdown smart text (not available)</dd> 
<dt><b>--monolingual</b></dt> 
<dd>see --i18n-*</dd> 
<dt><b>--multilingual</b></dt> 
<dd>see --i18n-*</dd> 
<dt><b>-N [filename/wildcard/url]</b></dt> 
<dd>see --digests</dd> 
<dt><b>-n [filename/wildcard/url]</b></dt> 
<dd>skip the creation of intermediate processing files (document abstraction) if they already exist, this skips the equivalent of -m which is otherwise assumed by most processing flags.</dd> 
<dt><b>--no-*</b></dt> 
<dd>see --exc-*</dd> 
<dt><b>--no-stop</b></dt> 
<dd>override stop processing on error. Alias --erros-as-warnings</dd> 
<dt><b>--numbering</b></dt> 
<dd>turn on &quot;object citation numbers&quot;. See --inc-ocn and --exc-ocn</dd> 
<dt><b>-o [filename/wildcard/url]</b></dt> 
<dd>see --odt</dd> 
<dt><b>--ocn</b></dt> 
<dd>&quot;object citation numbers&quot;. See --inc-ocn and --exc-ocn</dd> 
<dt><b>--odf [filename/wildcard/url]</b></dt> 
<dd>see --odt</dd> 
<dt><b>--odt [filename/wildcard/url]</b></dt> 
<dd>output basic document in opendocument file format (opendocument.odt). Alias -o</dd> 
<dt><b>--output-by-*</b></dt> 
<dd>select output directory structure from 3 alternatives: --output-by-language, (language directory (based on language code) with filetype (html, epub, pdf etc.) subdirectories); --output-by-filetype, (filetype directories with language code as part of filename); --output-by-filename, (filename directories with language code as part of filename). This is configurable. Alias --by-*</dd> 
<dt><b>-P [language_directory/filename language_directory]</b></dt> 
<dd>see --po4a</dd> 
<dt><b>-p [filename/wildcard]</b></dt> 
<dd>see --pdf</dd> 
<dt><b>--papersize-(a4|a5|b5|letter|legal)</b></dt> 
<dd>in conjunction with --pdf set pdf papersize, overriding any configuration settings, to set more than one papersize repeat the option --pdf --papersize-a4 --papersize-letter. See also --papersize=*  <p><b>--papersize=a4,a5,b5,letter,legal</b> in conjunction with --pdf set pdf papersize, overriding any configuration settings, to set more than one papersize list after the equal sign with a comma separator --papersize=a4,letter. See also --papersize-*</p> </dd> 
<dt><b>--pdf [filename/wildcard]</b></dt> 
<dd>produces <i>LaTeX</i> pdf (portrait.pdf &amp; landscape.pdf). Orientation and papersize may be set on the command-line. Default paper size is set in config file, or document header, or provided with additional command line parameter, e.g. --papersize-a4 preset sizes include: 'A4', U.S. 'letter' and 'legal' and book sizes 'A5' and 'B5' (system defaults to A4), and; --landscape or --portrait, so: e.g. &quot;sisu --pdf-a4 --pdf-letter --landscape --verbose [filename/wildcard]&quot; or &quot;sisu --pdf --landscape --a4 --letter --verbose [filename/wildcard]&quot;. --pdf defaults to both landscape &amp; portrait output, and a4 if no other papersizes are configured. Related options --pdf-landscape --pdf-portrait --pdf-papersize-* --pdf-papersize=[list]. Alias -p</dd> 
<dt><b>--pdf-l [filename/wildcard]</b></dt> 
<dd>See --pdf-landscape</dd> 
<dt><b>--pdf-landscape [filename/wildcard]</b></dt> 
<dd>sets orientation, produces <i>LaTeX</i> pdf landscape.pdf. Default paper size is set in config file, or document header, or provided with additional command line parameter, e.g. --papersize-a4 preset sizes include: 'A4', U.S. 'letter' and 'legal' and book sizes 'A5' and --papersize-* or --papersize=[list]. Alias --pdf-l or in conjunction with --pdf --landscape</dd> 
<dt><b>--pdf-p [filename/wildcard]</b></dt> 
<dd>See --pdf-portrait</dd> 
<dt><b>--pdf-portrait [filename/wildcard]</b></dt> 
<dd>sets orientation, produces <i>LaTeX</i> pdf portrait.pdf.pdf. Default paper size is set in config file, or document header, or provided with additional command line parameter, e.g. --papersize-a4 preset sizes include: 'A4', U.S. 'letter' and 'legal' and book sizes 'A5' and --papersize-* or --papersize=[list]. Alias --pdf-p or in conjunction with --pdf --portrait</dd> 
<dt><b>--pg-[instruction] [filename]</b></dt> 
<dd>database <i>PostgreSQL</i> ( --pgsql may be used instead) possible instructions, include: --pg-createdb; --pg-create; --pg-dropall; --pg-import [filename]; --pg-update [filename]; --pg-remove [filename]; see database section below.</dd> 
<dt><b>--po [language_directory/filename language_directory]</b></dt> 
<dd>see --po4a</dd> 
<dt><b>--po4a [language_directory/filename language_directory]</b></dt> 
<dd>produces .pot and po files for the file in the languages specified by the language directory. <b>SiSU</b> markup is placed in subdirectories named with the language code, e.g. en/ fr/ es/. The sisu config file must set the output directory structure to multilingual. v3, experimental</dd> 
<dt><b>-Q [filename/wildcard]</b></dt> 
<dd>see --qrcode</dd> 
<dt><b>-q [filename/wildcard]</b></dt> 
<dd>see --quiet</dd> 
<dt><b>--qrcode [filename/wildcard]</b></dt> 
<dd>generate QR code image of metadata (used in manifest).</dd> 
<dt><b>--quiet [filename/wildcard]</b></dt> 
<dd>quiet less output to screen.</dd> 
<dt><b>-R [filename/wildcard]</b></dt> 
<dd>see --rsync</dd> 
<dt><b>-r [filename/wildcard]</b></dt> 
<dd>see --scp</dd> 
<dt><b>--redirect[=directory_path] [filename/wildcard]</b></dt> 
<dd>places output in subdirectory under specified directory, subdirectory uses the filename (without the suffix). If no output directory is specified places the subdirectory under the current directory (pwd). Unlike using default settings <i>HTML</i> files have embedded css. Compare --dump</dd> 
<dt><b>--rst [filename/wildcard/url]</b></dt> 
<dd>ReST (rST restructured text) smart text (not available)</dd> 
<dt><b>--rsync [filename/wildcard]</b></dt> 
<dd>copies sisu output files to remote host using rsync. This requires that sisurc.yml has been provided with information on hostname and username, and that you have your &quot;keys&quot; and ssh agent in place. Note the behavior of rsync different if -R is used with other flags from if used alone. Alone the rsync --delete parameter is sent, useful for cleaning the remote directory (when -R is used together with other flags, it is not). Also see --scp. Alias -R</dd> 
<dt><b>-S</b></dt> 
<dd>see --sisupod</dd> 
<dt><b>-S [filename/wildcard]</b></dt> 
<dd>see --sisupod</dd> 
<dt><b>-s [filename/wildcard]</b></dt> 
<dd>see --source</dd> 
<dt><b>--sample-search-form [--db-(pg|sqlite)]</b></dt> 
<dd>generate examples of (naive) cgi search form for <i>SQLite</i> or PgSQL depends on your already having used sisu to populate an <i>SQLite</i> or PgSQL database, (the <i>SQLite</i> version scans the output directories for existing sisu_sqlite databases, so it is first necessary to create them, before generating the search form) see --sqlite &amp; --pg and the database section below. Optional additional parameters: --db-user='www-data'. The samples are dumped in the present work directory which must be writable, (with screen instructions given that they be copied to the cgi-bin directory). Alias -F</dd> 
<dt><b>--sax [filename/wildcard/url]</b></dt> 
<dd>see --xml-sax</dd> 
<dt><b>--scp [filename/wildcard]</b></dt> 
<dd>copies sisu output files to remote host using scp. This requires that sisurc.yml has been provided with information on hostname and username, and that you have your &quot;keys&quot; and ssh agent in place. Also see --rsync. Alias -r</dd> 
<dt><b>--sha256</b></dt> 
<dd>set hash digest where used to sha256</dd> 
<dt><b>--sha512</b></dt> 
<dd>set hash digest where used to sha512</dd> 
<dt><b>--sqlite-[instruction] [filename]</b></dt> 
<dd>database type set to <i>SQLite,</i> this produces one of two possible databases, without additional database related instructions it produces a discreet <i>SQLite</i> file for the document processed; with additional instructions it produces a common <i>SQLite</i> database of all processed documents that (come from the same document preparation directory and as a result) share the same output directory base path (possible instructions include: --sqlite-createdb; --sqlite-create; --sqlite-dropall; --sqlite-import [filename]; --sqlite-update [filename]; --sqlite-remove [filename]); see database section below.</dd> 
<dt><b>--sisupod</b></dt> 
<dd>produces a sisupod a zipped sisu directory of markup files including sisu markup source files and the directories local configuration file, images and skins. Note: this only includes the configuration files or skins contained in is tested only with zsh). Alias -S</dd> 
<dt><b>--sisupod [filename/wildcard]</b></dt> 
<dd>produces a zipped file of the prepared document specified along with associated images, by default named sisupod.zip they may alternatively be named with the filename extension .ssp This provides a quick way of gathering the relevant parts of a sisu document which can then for example be emailed. A sisupod includes sisu markup source file, (along with associated documents if a master file, or available in multilingual versions), together with related images and skin. <b>SiSU</b> commands can be run directly against a sisupod contained in a local directory, or provided as a url on a remote site. As there is a security issue with skins provided by other users, they are not applied unless the flag --trust or --trusted is added to the command instruction, it is recommended that file that are not your own are treated as untrusted. The directory structure of the unzipped file is understood by sisu, and sisu commands can be run within it. Note: if you wish to send multiple files, it quickly becomes more space efficient to zip the sisu markup directory, rather than the individual files for sending). See the -S option without [filename/wildcard]. Alias -S</dd> 
<dt><b>--source [filename/wildcard]</b></dt> 
<dd>copies sisu markup file to output directory. Alias -s</dd> 
<dt><b>--strict</b></dt> 
<dd>together with --html, produces more w3c compliant html, for example not having purely numeric identifiers for text, the location object url#33 becomes url#o33</dd> 
<dt><b>-T [filename/wildcard (*.termsheet.rb)]</b></dt> 
<dd>standard form document builder, preprocessing feature</dd> 
<dt><b>-t [filename/wildcard]</b></dt> 
<dd>see --txt</dd> 
<dt><b>--texinfo [filename/wildcard]</b></dt> 
<dd>produces texinfo and info file, (view with pinfo). Alias -I</dd> 
<dt><b>--textile [filename/wildcard/url]</b></dt> 
<dd>textile smart text (not available)</dd> 
<dt><b>--txt [filename/wildcard]</b></dt> 
<dd>produces <i>plaintext</i> with Unix linefeeds and without markup, (object numbers are omitted), has footnotes at end of each paragraph that contains them [ -A for equivalent dos (linefeed) output file] [see -e for endnotes]. (Options include: --endnotes for endnotes --footnotes for footnotes at the end of each paragraph --unix for unix linefeed (default) --msdos for msdos linefeed). Alias -t</dd> 
<dt><b>--txt-asciidoc [filename/wildcard]</b></dt> 
<dd>see --asciidoc</dd> 
<dt><b>--txt-markdown [filename/wildcard]</b></dt> 
<dd>see --markdown</dd> 
<dt><b>--txt-rst [filename/wildcard]</b></dt> 
<dd>see --rst</dd> 
<dt><b>--txt-textile [filename/wildcard]</b></dt> 
<dd>see --textile</dd> 
<dt><b>-U [filename/wildcard]</b></dt> 
<dd>see --urls</dd> 
<dt><b>-u [filename/wildcard]</b></dt> 
<dd>provides url mapping of output files for the flags requested for processing, also see -U</dd> 
<dt><b>--urls [filename/wildcard]</b></dt> 
<dd>prints url output list/map for the available processing flags options and resulting files that could be requested, (can be used to get a list of processing options in relation to a file, together with information on the output that would be produced), -u provides url output mapping for those flags requested for processing. The default assumes sisu_webrick is running and provides webrick url mappings where appropriate, but these can be switched to file system paths in sisurc.yml. Alias -U</dd> 
<dt><b>-V</b></dt> 
<dd>on its own, provides <b>SiSU</b> version and environment information (sisu --help env)</dd> 
<dt><b>-V [filename/wildcard]</b></dt> 
<dd>even more verbose than the -v flag.</dd> 
<dt><b>-v</b></dt> 
<dd>on its own, provides <b>SiSU</b> version information</dd> 
<dt><b>-v [filename/wildcard]</b></dt> 
<dd>see --verbose</dd> 
<dt><b>--verbose [filename/wildcard]</b></dt> 
<dd>provides verbose output of what is being generated, where output is placed (and error messages if any), as with -u flag provides a url mapping of files created for each of the processing flag requests. Alias -v</dd> 
<dt><b>--very-verbose [filename/wildcard]</b></dt> 
<dd>provides more verbose output of what is being generated. See --verbose. Alias -V</dd> 
<dt><b>--version</b></dt> 
<dd>sisu version</dd> 
<dt><b>-W</b></dt> 
<dd>see --webrick</dd> 
<dt><b>-w [filename/wildcard]</b></dt> 
<dd>see --concordance</dd> 
<dt><b>--webrick</b></dt> 
<dd>starts ruby' s webrick webserver points at sisu output directories, the default port is set to 8081 and can be changed in the resource configuration files. [tip: the webrick server requires link suffixes, so html output should be created using the -h option rather than -H ; also, note -F webrick ]. Alias -W</dd> 
<dt><b>--wordmap [filename/wildcard]</b></dt> 
<dd>see --concordance</dd> 
<dt><b>--xhtml [filename/wildcard]</b></dt> 
<dd>produces xhtml/ <i>XML</i> output for browser viewing (sax parsing). Alias -b</dd> 
<dt><b>--xml-dom [filename/wildcard]</b></dt> 
<dd>produces <i>XML</i> output with deep document structure, in the nature of dom. Alias -X</dd> 
<dt><b>--xml-sax [filename/wildcard]</b></dt> 
<dd>produces <i>XML</i> output shallow structure (sax parsing). Alias -x</dd> 
<dt><b>-X [filename/wildcard]</b></dt> 
<dd>see --xml-dom</dd> 
<dt><b>-x [filename/wildcard]</b></dt> 
<dd>see --xml-sax</dd> 
<dt><b>-Y [filename/wildcard]</b></dt> 
<dd>produces a short sitemap entry for the document, based on html output and the sisu_manifest. --sitemaps generates/updates the sitemap index of existing sitemaps. (Experimental, [g,y,m announcement this week])</dd> 
<dt><b>-y [filename/wildcard]</b></dt> 
<dd>see --manifest</dd> 
<dt><b>-Z [filename/wildcard]</b></dt> 
<dd>see --zap</dd> 
<dt><b>--zap [filename/wildcard]</b></dt> 
<dd>Zap, if used with other processing flags deletes output files of the type about to be processed, prior to processing. If -Z is used as the lone processing related flag (or in conjunction with a combination of -[mMvVq]), will remove the related document output directory. Alias -Z</dd>
</dl> <h2>COMMAND LINE MODIFIERS</h2>
<dl> 
<dt><b>--no-ocn</b></dt> 
<dd>[with --html --pdf or --epub] switches off <i>object citation numbering.</i> Produce output without identifying numbers in margins of html or <i>LaTeX</i> /pdf output.</dd> 
<dt><b>--no-annotate</b></dt> 
<dd>strips output text of editor endnotes[^*1] denoted by asterisk or dagger/plus sign</dd> 
<dt><b>--no-asterisk</b></dt> 
<dd>strips output text of editor endnotes[^*2] denoted by asterisk sign</dd> 
<dt><b>--no-dagger</b></dt> 
<dd>strips output text of editor endnotes[^+1] denoted by dagger/plus sign</dd>
</dl> <h2>DATABASE COMMANDS</h2>
<p><b>dbi - database interface</b></p>

<p><b>--pg or --pgsql</b> set for <i>PostgreSQL</i> <b>--sqlite</b> default set for <i>SQLite</i> -d is modifiable with --db=[database type (PgSQL or <i>SQLite</i> ) ]</p>
<dl> 
<dt><b>--pg -v --createall</b></dt> 
<dd>initial step, creates required relations (tables, indexes) in existing <i>PostgreSQL</i> database (a database should be created manually and given the same name as working directory, as requested) (rb.dbi) [ -dv --createall <i>SQLite</i> equivalent] it may be necessary to run sisu -Dv --createdb initially NOTE: at the present time for <i>PostgreSQL</i> it may be necessary to manually create the database. The command would be directory name (without path)]. Please use only alphanumerics and underscores.</dd> 
<dt><b>--pg -v --import</b></dt> 
<dd>[filename/wildcard] imports data specified to <i>PostgreSQL</i> db (rb.dbi) [ -dv --import <i>SQLite</i> equivalent]</dd> 
<dt><b>--pg -v --update</b></dt> 
<dd>[filename/wildcard] updates/imports specified data to <i>PostgreSQL</i> db (rb.dbi) [ -dv --update <i>SQLite</i> equivalent]</dd> 
<dt><b>--pg --remove</b></dt> 
<dd>[filename/wildcard] removes specified data to <i>PostgreSQL</i> db (rb.dbi) [ -d --remove <i>SQLite</i> equivalent]</dd> 
<dt><b>--pg --dropall</b></dt> 
<dd>kills data&quot; and drops ( <i>PostgreSQL</i> or <i>SQLite</i> ) db, tables &amp; indexes [ -d --dropall <i>SQLite</i> equivalent] <p>The -v is for verbose output.</p> </dd>
</dl> <h2>COMMAND LINE WITH FLAGS - BATCH PROCESSING</h2>
<p>In the data directory run sisu -mh filename or wildcard eg. &quot;sisu -h cisg.sst&quot; or &quot;sisu -h *.{sst,ssm}&quot; to produce html version of all documents.</p>
<p>Running sisu (alone without any flags, filenames or wildcards) brings up the interactive help, as does any sisu command that is not recognised. Enter to escape.</p>  <h2>SISU MANUAL</h2>
<p>The most up to date information on sisu should be contained in the sisu_manual, available at:</p>
<p> <br/> &lt;http://sisudoc.org/sisu/sisu_manual/&gt;</p>
<p>The manual can be generated from source, found respectively, either within the <b>SiSU</b> tarball or installed locally at:</p>
<p> <br/> ./data/doc/sisu/markup-samples/sisu_manual</p>
<p> <br/> /usr/share/doc/sisu/markup-samples/sisu_manual</p>
<p>move to the respective directory and type e.g.:</p>
<p> <br/> sisu sisu_manual.ssm</p> <h2>SISU MAN PAGES</h2>
<p>If <b>SiSU</b> is installed on your system usual man commands should be available, try:</p>
<p> <br/> man sisu</p>
<p>Most <b>SiSU</b> man pages are generated directly from sisu documents that are used to prepare the sisu manual, the sources files for which are located within the <b>SiSU</b> tarball at:</p>
<p> <br/> ./data/doc/sisu/markup-samples/sisu_manual</p>
<p>Once installed, directory equivalent to:</p>
<p> <br/> /usr/share/doc/sisu/markup-samples/sisu_manual</p>
<p>Available man pages are converted back to html using man2html:</p>
<p> <br/> /usr/share/doc/sisu/html/</p>
<p> <br/> ./data/doc/sisu/html</p>
<p>An online version of the sisu man page is available here:</p>
<p>* various sisu man pages &lt;http://www.jus.uio.no/sisu/man/&gt; [^1]</p>
<p>* sisu.1 &lt;http://www.jus.uio.no/sisu/man/sisu.1.html&gt; [^2]</p> <h2>SISU BUILT-IN INTERACTIVE HELP, [DISCONTINUED]</h2>
<p>This fell out of date and has been discontinued.</p>  <h2>SUMMARY</h2>
<p><b>SiSU</b> source documents are <i>plaintext</i> ( <i>UTF-8</i> )[^4] files</p>
<p>All paragraphs are separated by an empty line.</p>
<p>Markup is comprised of:</p>
<p>* at the top of a document, the document header made up of semantic meta-data about the document and if desired additional processing instructions (such an instruction to automatically number headings from a particular level down)</p>
<p>* followed by the prepared substantive text of which the most important single characteristic is the markup of different heading levels, which define the primary outline of the document structure. Markup of substantive text includes:</p>
<p> <br/> * heading levels defines document structure</p>
<p> <br/> * text basic attributes, italics, bold etc.</p>
<p> <br/> * grouped text (objects), which are to be treated differently, such as code <br/> blocks or poems.</p>
<p> <br/> * footnotes/endnotes</p>
<p> <br/> * linked text and images</p>
<p> <br/> * paragraph actions, such as indent, bulleted, numbered-lists, etc.</p> <h2>MARKUP RULES, DOCUMENT STRUCTURE AND METADATA REQUIREMENTS</h2>
<p>minimal content/structure requirement:</p>
<p>[metadata]</p>
<pre>A~ (level A [title])
1~ (at least one level 1 [segment/(chapter)])</pre>

<p>structure rules (document heirarchy, heading levels):</p>
<p>there are two sets of heading levels ABCD (title &amp; parts if any) and 123 (segment &amp; subsegments if any)</p>
<p>sisu has the fllowing levels:</p>
<pre>A~ [title]              .
   required (== 1)   followed by B~ or 1~
B~ [part]               *
   followed by C~ or 1~
C~ [subpart]            *
   followed by D~ or 1~
D~ [subsubpart]         *
   followed by 1~
1~ [segment (chapter)]  +
   required (&gt;= 1)   followed by text or 2~
text                    *
   followed by more text or 1~, 2~
   or relevant part *()
2~ [subsegment]         *
   followed by text or 3~
text                    *
   followed by more text or 1~, 2~ or 3~
   or relevant part, see *()
3~ [subsubsegment]      *
   followed by text
text                    *
   followed by more text or 1~, 2~ or 3~ or relevant part, see *()
*(B~ if none other used;
  if C~ is last used: C~ or B~;
  if D~ is used: D~, C~ or B~)</pre>

<pre>* level A~ is the tile and is mandatory
* there can only be one level A~
* heading levels BCD, are optional and there may be several of each
  (where all three are used corresponding to e.g. Book Part Section)
  * sublevels that are used must follow each other sequentially
    (alphabetically),
* heading levels A~ B~ C~ D~ are followed by other heading levels rather
  than substantive text
  which may be the subsequent sequential (alphabetic) heading part level
  or a heading (segment) level 1~
* there must be at least one heading (segment) level 1~
  (the level on which the text is segmented, in a book would correspond
  to the Chapter level)
* additional heading levels 1~ 2~ 3~ are optional and there may be several
  of each
* heading levels 1~ 2~ 3~ are followed by text (which may be followed by
  the same heading level)
  and/or the next lower numeric heading level (followed by text)
  or indeed return to the relevant part level
  (as a corollary to the rules above substantive text/ content
  must be preceded by a level 1~ (2~ or 3~) heading)</pre>
  <h2>ONLINE</h2>
<p>Online markup examples are available together with the respective outputs produced from &lt;http://www.jus.uio.no/sisu/SiSU/examples.html&gt; or from &lt;http://www.jus.uio.no/sisu/sisu_examples/&gt;</p>
<p>There is of course this document, which provides a cursory overview of sisu markup and the respective output produced: &lt;http://www.jus.uio.no/sisu/sisu_markup/&gt;</p>
<p>an alternative presentation of markup syntax: /usr/share/doc/sisu/on_markup.txt.gz</p> <h2>INSTALLED</h2>
<p>With <b>SiSU</b> installed sample skins may be found in: /usr/share/doc/sisu/markup-samples (or equivalent directory) and if sisu -markup-samples is installed also under: /usr/share/doc/sisu/markup-samples-non-free</p> <h2>MARKUP OF HEADERS</h2>
<p>Headers contain either: semantic meta-data about a document, which can be used by any output module of the program, or; processing instructions.</p>
<p>Note: the first line of a document may include information on the markup version used in the form of a comment. Comments are a percentage mark at the start of a paragraph (and as the first character in a line of text) followed by a space and the comment:</p>
<pre>% this would be a comment</pre>
 <h2>SAMPLE HEADER</h2>
<p>This current document is loaded by a master document that has a header similar to this one:</p>
<pre>% SiSU master 4.0
@title: SiSU
  :subtitle: Manual
@creator:
  :author: Amissah, Ralph
@publisher: [publisher name]
@rights: Copyright (C) Ralph Amissah 2007, part of SiSU documentation, License GPL 3
@classify:
  :topic_register: SiSU:manual;electronic documents:SiSU:manual
  :subject: ebook, epublishing, electronic book, electronic publishing,
    electronic document, electronic citation, data structure,
     citation systems, search
% used_by: manual
@date:
  :published: 2008-05-22
  :created: 2002-08-28
  :issued: 2002-08-28
  :available: 2002-08-28
  :modified: 2010-03-03
@make:
  :num_top: 1
  :breaks: new=C; break=1
  :bold: /Gnu|Debian|Ruby|SiSU/
  :home_button_text: {SiSU}http://sisudoc.org; {git}http://git.sisudoc.org
  :footer: {SiSU}http://sisudoc.org; {git}http://git.sisudoc.org
  :manpage: name=sisu - documents: markup, structuring, publishing in multiple standard formats, and search;
     synopsis=sisu [-abcDdeFhIiMmNnopqRrSsTtUuVvwXxYyZz0-9] [filename/wildcard ]
     . sisu [-Ddcv] [instruction]
     . sisu [-CcFLSVvW]
@links:
  { SiSU Homepage }http://www.sisudoc.org/
  { SiSU Manual }http://www.sisudoc.org/sisu/sisu_manual/
  { Book Samples &amp; Markup Examples }http://www.jus.uio.no/sisu/SiSU/examples.html
  { SiSU Download }http://www.jus.uio.no/sisu/SiSU/download.html
  { SiSU Changelog }http://www.jus.uio.no/sisu/SiSU/changelog.html
  { SiSU Git repo }http://git.sisudoc.org/gitweb/?p=code/sisu.git;a=summary
  { SiSU List Archives }http://lists.sisudoc.org/pipermail/sisu/
  { SiSU @ Debian }http://packages.qa.debian.org/s/sisu.html
  { SiSU Project @ Debian }http://qa.debian.org/developer.php?login=sisu@lists.sisudoc.org
  { SiSU @ Wikipedia }http://en.wikipedia.org/wiki/SiSU</pre>
 <h2>AVAILABLE HEADERS</h2>
<p>Header tags appear at the beginning of a document and provide meta information on the document (such as the <i>Dublin Core</i> ) , or information as to how the document as a whole is to be processed. All header instructions take the form @headername: or on the next line and indented by once space :subheadername: All <i>Dublin Core</i> meta tags are available</p>

<p><b>@identifier:</b> information or instructions</p>
<p>where the &quot;identifier&quot; is a tag recognised by the program, and the &quot;information&quot; or &quot;instructions&quot; belong to the tag/identifier specified</p>
<p>Note: a header where used should only be used once; all headers apart from @title: are optional; the @structure: header is used to describe document structure, and can be useful to know.</p>
<p>This is a sample header</p>
<pre>% SiSU 2.0 [declared file-type identifier with markup version]</pre>

<pre>@title: [title text] [this header is the only one that is mandatory]
  :subtitle: [subtitle if any]
  :language: English</pre>

<pre>@creator:
  :author: [Lastname, First names]
  :illustrator: [Lastname, First names]
  :translator: [Lastname, First names]
  :prepared_by: [Lastname, First names]</pre>

<pre>@date:
  :published: [year or yyyy-mm-dd]
  :created: [year or yyyy-mm-dd]
  :issued: [year or yyyy-mm-dd]
  :available: [year or yyyy-mm-dd]
  :modified: [year or yyyy-mm-dd]
  :valid: [year or yyyy-mm-dd]
  :added_to_site: [year or yyyy-mm-dd]
  :translated: [year or yyyy-mm-dd]</pre>

<pre>@rights:
  :copyright: Copyright (C) [Year and Holder]
  :license: [Use License granted]
  :text: [Year and Holder]
  :translation: [Name, Year]
  :illustrations: [Name, Year]</pre>

<pre>@classify:
  :topic_register: SiSU:markup sample:book;book:novel:fantasy
  :type:
  :subject:
  :description:
  :keywords:
  :abstract:
  :loc: [Library of Congress classification]
  :dewey: [Dewey classification</pre>

<pre>@identify:
  :isbn: [ISBN]
  :oclc:</pre>

<pre>@links: { SiSU }http://www.sisudoc.org
  { FSF }http://www.fsf.org</pre>

<pre>@make:
  :num_top: 1
  :headings: [text to match for each level
    (e.g. PART; Chapter; Section; Article; or another: none; BOOK|FIRST|SECOND; none; CHAPTER;)
  :breaks: new=:C; break=1
  :promo: sisu, ruby, sisu_search_libre, open_society
  :bold: [regular expression of words/phrases to be made bold]
  :italics: [regular expression of words/phrases to italicise]
  :home_button_text: {SiSU}http://sisudoc.org; {git}http://git.sisudoc.org
  :footer: {SiSU}http://sisudoc.org; {git}http://git.sisudoc.org</pre>

<pre>@original:
  :language: [language]</pre>

<pre>@notes:
  :comment:
  :prefix: [prefix is placed just after table of contents]</pre>
  <h2>HEADING LEVELS</h2>
<p>Heading levels are :A~ ,:B~ ,:C~ ,1~ ,2~ ,3~ ... :A - :C being part / section headings, followed by other heading levels, and 1 -6 being headings followed by substantive text or sub-headings. :A~ usually the title :A~? conditional level 1 heading (used where a stand-alone document may be imported into another)</p>

<p><b>:A~ [heading text]</b> Top level heading [this usually has similar content to the title @title: ] NOTE: the heading levels described here are in 0.38 notation, see heading</p>

<p><b>:B~ [heading text]</b> Second level heading [this is a heading level divider]</p>

<p><b>:C~ [heading text]</b> Third level heading [this is a heading level divider]</p>

<p><b>1~ [heading text]</b> Top level heading preceding substantive text of document or sub-heading 2, the heading level that would normally be marked 1. or 2. or 3. etc. in a document, and the level on which sisu by default would break html output into named segments, names are provided automatically if none are given (a number), otherwise takes the form 1~my_filename_for_this_segment</p>

<p><b>2~ [heading text]</b> Second level heading preceding substantive text of document or sub-heading 3 , the heading level that would normally be marked 1.1 or 1.2 or 1.3 or 2.1 etc. in a document.</p>

<p><b>3~ [heading text]</b> Third level heading preceding substantive text of document, that would normally be marked 1.1.1 or 1.1.2 or 1.2.1 or 2.1.1 etc. in a document</p>
<pre>1~filename level 1 heading,
% the primary division such as Chapter that is followed by substantive text, and may be further subdivided (this is the level on which by default html segments are made)</pre>
 <h2>FONT ATTRIBUTES</h2>
<p><b>markup example:</b></p>
<pre>normal text, *{emphasis}*, !{bold text}!, /{italics}/, _{underscore}_, &quot;{citation}&quot;,
^{superscript}^, ,{subscript},, +{inserted text}+, -{strikethrough}-, #{monospace}#
normal text
*{emphasis}* [note: can be configured to be represented by bold, italics or underscore]
!{bold text}!
/{italics}/
_{underscore}_
&quot;{citation}&quot;
^{superscript}^
,{subscript},
+{inserted text}+
-{strikethrough}-
#{monospace}#</pre>

<p><b>resulting output:</b></p>
<p>normal text, <b>emphasis,</b> <b>bold text</b> , <i>italics,</i> <i>underscore,</i> &quot;citation&quot;, ^superscript^, [subscript], ++inserted text++, --strikethrough--, monospace</p>
<p>normal text</p>

<p><b>emphasis</b> [note: can be configured to be represented by bold, italics or underscore]</p>

<p><b>bold text</b></p>

<p><i>italics</i></p>
<p><i>underscore</i></p>
<p>&quot;citation&quot;</p>
<p>^superscript^</p>
<p>[subscript]</p>
<p>++inserted text++</p>
<p>--strikethrough--</p>
<p>monospace</p> <h2>INDENTATION AND BULLETS</h2>
<p><b>markup example:</b></p>
<pre>ordinary paragraph
_1 indent paragraph one step
_2 indent paragraph two steps
_9 indent paragraph nine steps</pre>

<p><b>resulting output:</b></p>
<p>ordinary paragraph</p>
<p> <br/> indent paragraph one step</p>
<p> <br/> indent paragraph two steps</p>
<p> <br/> indent paragraph nine steps</p>

<p><b>markup example:</b></p>
<pre>_* bullet text
_1* bullet text, first indent
_2* bullet text, two step indent</pre>

<p><b>resulting output:</b></p>
<p>* bullet text</p>
<p> <br/> * bullet text, first indent</p>
<p> <br/> * bullet text, two step indent</p>
<p>Numbered List (not to be confused with headings/titles, (document structure))</p>

<p><b>markup example:</b></p>
<pre># numbered list                numbered list 1., 2., 3, etc.
_# numbered list numbered list indented a., b., c., d., etc.</pre>
 <h2>HANGING INDENTS</h2>
<p><b>markup example:</b></p>
<pre>_0_1 first line no indent,
rest of paragraph indented one step
_1_0 first line indented,
rest of paragraph no indent
in each case level may be 0-9</pre>

<p><b>resulting output:</b></p>
<p>first line no indent, rest of paragraph indented one step; first line no <br/> indent, rest of paragraph indented one step; first line no indent, rest of <br/> paragraph indented one step; first line no indent, rest of paragraph indented <br/> one step; first line no indent, rest of paragraph indented one step; first <br/> line no indent, rest of paragraph indented one step; first line no indent, <br/> rest of paragraph indented one step; first line no indent, rest of paragraph <br/> indented one step; first line no indent, rest of paragraph indented one step;</p>
<p>A regular paragraph.</p>
<p>first line indented, rest of paragraph no indent first line indented, rest of paragraph no indent first line indented, rest of paragraph no indent first line indented, rest of paragraph no indent first line indented, rest of paragraph no indent first line indented, rest of paragraph no indent first line indented, rest of paragraph no indent first line indented, rest of paragraph no indent first line indented, rest of paragraph no indent first line indented, rest of paragraph no indent first line indented, rest of paragraph no indent</p>
<p>in each case level may be 0-9</p>

<p><b>live-build</b> <br/> A collection of scripts used to build customized <b>Debian</b> <br/> Livesystems. <br/> <i>live-build</i> <br/> was formerly known as live-helper, and even earlier known as live-package.</p>

<p><b>live-build</b></p>
<p> <br/> A collection of scripts used to build customized <b>Debian</b> <br/> Livesystems. <i>live-build</i> <br/> was formerly known as live-helper, and even earlier known as live-package.</p> <h2>FOOTNOTES / ENDNOTES</h2>
<p>Footnotes and endnotes are marked up at the location where they would be indicated within a text. They are automatically numbered. The output type determines whether footnotes or endnotes will be produced</p>

<p><b>markup example:</b></p>
<pre>~{ a footnote or endnote }~</pre>

<p><b>resulting output:</b></p>
<p>[^5]</p>

<p><b>markup example:</b></p>
<pre>normal text~{ self contained endnote marker &amp; endnote in one }~ continues</pre>

<p><b>resulting output:</b></p>
<p>normal text[^6] continues</p>

<p><b>markup example:</b></p>
<pre>normal text ~{* unnumbered asterisk footnote/endnote, insert multiple asterisks if required }~ continues
normal text ~{** another unnumbered asterisk footnote/endnote }~ continues</pre>

<p><b>resulting output:</b></p>
<p>normal text [^*] continues</p>
<p>normal text [^**] continues</p>

<p><b>markup example:</b></p>
<pre>normal text ~[* editors notes, numbered asterisk footnote/endnote series ]~ continues
normal text ~[+ editors notes, numbered plus symbol footnote/endnote series ]~ continues</pre>

<p><b>resulting output:</b></p>
<p>normal text [^*3] continues</p>
<p>normal text [^+2] continues</p>

<p><b>Alternative endnote pair notation for footnotes/endnotes:</b></p>
<pre>% note the endnote marker &quot;~^&quot;
normal text~^ continues
^~ endnote text following the paragraph in which the marker occurs</pre>

<p>the standard and pair notation cannot be mixed in the same document</p>  <h2>NAKED URLS WITHIN TEXT, DEALING WITH URLS</h2>
<p>urls found within text are marked up automatically. A url within text is automatically hyperlinked to itself and by default decorated with angled braces, unless they are contained within a code block (in which case they are passed as normal text), or escaped by a preceding underscore (in which case the decoration is omitted).</p>

<p><b>markup example:</b></p>
<pre>normal text http://www.sisudoc.org/ continues</pre>

<p><b>resulting output:</b></p>
<p>normal text &lt;http://www.sisudoc.org/&gt; continues</p>
<p>An escaped url without decoration</p>

<p><b>markup example:</b></p>
<pre>normal text _http://www.sisudoc.org/ continues
deb _http://www.jus.uio.no/sisu/archive unstable main non-free</pre>

<p><b>resulting output:</b></p>
<p>normal text &lt;_http://www.sisudoc.org/&gt; continues</p>
<p>deb &lt;_http://www.jus.uio.no/sisu/archive&gt; unstable main non-free</p>
<p>where a code block is used there is neither decoration nor hyperlinking, code blocks are discussed later in this document</p>

<p><b>resulting output:</b></p>
<pre>deb http://www.jus.uio.no/sisu/archive unstable main non-free
deb-src http://www.jus.uio.no/sisu/archive unstable main non-free</pre>
 <h2>LINKING TEXT</h2>
<p>To link text or an image to a url the markup is as follows</p>

<p><b>markup example:</b></p>
<pre>about { SiSU }http://url.org markup</pre>

<p><b>resulting output:</b></p>
<p>aboutSiSU &lt;http://www.sisudoc.org/&gt; markup</p>
<p>A shortcut notation is available so the url link may also be provided automatically as a footnote</p>

<p><b>markup example:</b></p>
<pre>about {~^ SiSU }http://url.org markup</pre>

<p><b>resulting output:</b></p>
<p>aboutSiSU &lt;http://www.sisudoc.org/&gt; [^7] markup</p>
<p>Internal document links to a tagged location, including an ocn</p>

<p><b>markup example:</b></p>
<pre>about { text links }#link_text</pre>

<p><b>resulting output:</b></p>
<p>about ⌠text links⌡⌈link_text⌋</p>
<p>Shared document collection link</p>

<p><b>markup example:</b></p>
<pre>about { SiSU book markup examples }:SiSU/examples.html</pre>

<p><b>resulting output:</b></p>
<p>about ⌠ <b>SiSU</b> book markup examples⌡⌈:SiSU/examples.html⌋</p> <h2>LINKING IMAGES</h2>
<p><b>markup example:</b></p>
<pre>{ tux.png 64x80 }image
% various url linked images
{tux.png 64x80 &quot;a better way&quot; }http://www.sisudoc.org/
{GnuDebianLinuxRubyBetterWay.png 100x101 &quot;Way Better - with Gnu/Linux, Debian and Ruby&quot; }http://www.sisudoc.org/
{~^ ruby_logo.png &quot;Ruby&quot; }http://www.ruby-lang.org/en/</pre>

<p><b>resulting output:</b></p>
<p>[ tux.png ]</p>
<p>tux.png 64x80 &quot;Gnu/Linux - a better way&quot; &lt;http://www.sisudoc.org/&gt;</p>
<p>GnuDebianLinuxRubyBetterWay.png 100x101 &quot;Way Better - with Gnu/Linux, Debian and Ruby&quot; &lt;http://www.sisudoc.org/&gt;</p>
<p>ruby_logo.png 70x90 &quot;Ruby&quot; &lt;http://www.ruby-lang.org/en/&gt; [^8]</p>

<p><b>linked url footnote shortcut</b></p>
<pre>{~^ [text to link] }http://url.org
% maps to: { [text to link] }http://url.org ~{ http://url.org }~
% which produces hyper-linked text within a document/paragraph, with an endnote providing the url for the text location used in the hyperlink</pre>

<pre>text marker *~name</pre>

<p>note at a heading level the same is automatically achieved by providing names to headings 1, 2 and 3 i.e. 2~[name] and 3~[name] or in the case of auto-heading numbering, without further intervention.</p> <h2>LINK SHORTCUT FOR MULTIPLE VERSIONS OF A SISU DOCUMENT IN THE SAME DIRECTORY</h2>
<p>TREE</p>

<p><b>markup example:</b></p>
<pre>!_ /{&quot;Viral Spiral&quot;}/, David Bollier
{ &quot;Viral Spiral&quot;, David Bollier [3sS]}viral_spiral.david_bollier.sst</pre>

<p><b><i>Viral Spiral ,</i></b> David Bollier &quot;Viral Spiral&quot;, David Bollier &lt;http://corundum/sisu_manual/en/manifest/viral_spiral.david_bollier.html&gt; <br/> document manifest &lt;http://corundum/sisu_manual/en/manifest/viral_spiral.david_bollier.html&gt; <br/> ⌠html, segmented text⌡「http://corundum/sisu_manual/en/html/viral_spiral.david_bollier.html」 <br/> ⌠html, scroll, document in one⌡「http://corundum/sisu_manual/en/html/viral_spiral.david_bollier.html」 <br/> ⌠epub⌡「http://corundum/sisu_manual/en/epub/viral_spiral.david_bollier.epub」 <br/> ⌠pdf, landscape⌡「http://corundum/sisu_manual/en/pdf/viral_spiral.david_bollier.pdf」 <br/> ⌠pdf, portrait⌡「http://corundum/sisu_manual/en/pdf/viral_spiral.david_bollier.pdf」 <br/> ⌠odf: odt, open document text⌡「http://corundum/sisu_manual/en/odt/viral_spiral.david_bollier.odt」 <br/> ⌠xhtml scroll⌡「http://corundum/sisu_manual/en/xhtml/viral_spiral.david_bollier.xhtml」 <br/> ⌠xml, sax⌡「http://corundum/sisu_manual/en/xml/viral_spiral.david_bollier.xml」 <br/> ⌠xml, dom⌡「http://corundum/sisu_manual/en/xml/viral_spiral.david_bollier.xml」 <br/> ⌠concordance⌡「http://corundum/sisu_manual/en/html/viral_spiral.david_bollier.html」 <br/> ⌠dcc, document content certificate (digests)⌡「http://corundum/sisu_manual/en/digest/viral_spiral.david_bollier.txt」 <br/> ⌠markup source text⌡「http://corundum/sisu_manual/en/src/viral_spiral.david_bollier.sst」 <br/> ⌠markup source (zipped) pod⌡「http://corundum/sisu_manual/en/pod/viral_spiral.david_bollier.sst.zip」</p>
 <h2>GROUPED TEXT / BLOCKED TEXT</h2>
<p>There are two markup syntaxes for blocked text, using curly braces or using tics</p> <h2>BLOCKED TEXT CURLY BRACE SYNTAX</h2>
<p>at the start of a line on its own use name of block type with an opening curly brace, follow with the content of the block, and close with a closing curly brace and the name of the block type, e.g.</p>
<pre>code{
this is a code block
}code</pre>

<pre>poem{
this here is a poem
}poem</pre>
 <h2>BLOCKED TEXT TIC SYNTAX</h2>
<pre>``` code
this is a code block
```
``` poem
this here is a poem
```</pre>

<p>start a line with three backtics, a space followed by the name of the name of block type, follow with the content of the block, and close with three back ticks on a line of their own, e.g.</p> <h2>TABLES</h2>
<p>Tables may be prepared in two either of two forms</p>

<p><b>markup example:</b></p>
<pre>table{ c3; 40; 30; 30;
This is a table
this would become column two of row one
column three of row one is here
And here begins another row
column two of row two
column three of row two, and so on
}table</pre>

<p><b>resulting output:</b> This is a table|this would become column two of row one|column three of row one is here』And here begins another row|column two of row two|column three of row two, and so on』</p>

<p>a second form may be easier to work with in cases where there is not much information in each column</p>

<p><b>markup example:</b> [^9]</p>
<pre>!_ Table 3.1: Contributors to Wikipedia, January 2001 - June 2005
{table~h 24; 12; 12; 12; 12; 12; 12;}
                                |Jan. 2001|Jan. 2002|Jan. 2003|Jan. 2004|July 2004|June 2006
Contributors*                   |       10|      472|    2,188|    9,653|   25,011|   48,721
Active contributors**           |        9|      212|      846|    3,228|    8,442|   16,945
Very active contributors***     |        0|       31|      190|      692|    1,639|    3,016
No. of English language articles|       25|   16,000|  101,000|  190,000|  320,000|  630,000
No. of articles, all languages  |       25|   19,000|  138,000|  490,000|  862,000|1,600,000
* Contributed at least ten times; ** at least 5 times in last month; *** more than 100 times in last month.</pre>

<p><b>resulting output:</b></p>

<p><b>Table 3.1: Contributors to Wikipedia, January 2001 - June 2005</b> |Jan. 2001|Jan. 2002|Jan. 2003|Jan. 2004|July 2004|June 2006』Contributors*|10|472|2,188|9,653|25,011|48,721』Active contributors**|9|212|846|3,228|8,442|16,945』Very active contributors***|0|31|190|692|1,639|3,016』No. of English language articles|25|16,000|101,000|190,000|320,000|630,000』No. of articles, all languages|25|19,000|138,000|490,000|862,000|1,600,000』</p>

<p>* Contributed at least ten times; ** at least 5 times in last month; *** more than 100 times in last month.</p> <h2>POEM</h2>
<p><b>basic markup:</b></p>
<pre>poem{
  Your poem here
}poem
Each verse in a poem is given an object number.</pre>

<p><b>markup example:</b></p>
<pre>poem{
                    `Fury said to a
                   mouse, That he
                 met in the
               house,
            &quot;Let us
              both go to
                law:  I will
                  prosecute
                    YOU.  --Come,
                       I'll take no
                        denial; We
                     must have a
                 trial:  For
              really this
           morning I've
          nothing
         to do.&quot;
           Said the
             mouse to the
               cur, &quot;Such
                 a trial,
                   dear Sir,
                         With
                     no jury
                  or judge,
                would be
              wasting
             our
              breath.&quot;
               &quot;I'll be
                 judge, I'll
                   be jury,&quot;
                         Said
                    cunning
                      old Fury:
                     &quot;I'll
                      try the
                         whole
                          cause,
                             and
                        condemn
                       you
                      to
                       death.&quot;'
}poem</pre>

<p><b>resulting output:</b> <br/> `Fury said to a <br/> mouse, That he <br/> met in the <br/> house, <br/> &quot;Let us <br/> both go to <br/> law: I will <br/> prosecute <br/> YOU. --Come, <br/> I'll take no <br/> denial; We <br/> must have a <br/> trial: For <br/> really this <br/> morning I've <br/> nothing <br/> to do.&quot; <br/> Said the <br/> mouse to the <br/> cur, &quot;Such <br/> a trial, <br/> dear Sir, <br/> With <br/> no jury <br/> or judge, <br/> would be <br/> wasting <br/> our <br/> breath.&quot; <br/> &quot;I'll be <br/> judge, I'll <br/> be jury,&quot; <br/> Said <br/> cunning <br/> old Fury: <br/> &quot;I'll <br/> try the <br/> whole <br/> cause, <br/> and <br/> condemn <br/> you <br/> to <br/> death.&quot;'</p>

 <h2>GROUP</h2>
<p><b>basic markup:</b></p>
<pre>group{
  Your grouped text here
}group
A group is treated as an object and given a single object number.</pre>

<p><b>markup example:</b></p>
<pre>group{
                    `Fury said to a
                   mouse, That he
                 met in the
               house,
            &quot;Let us
              both go to
                law:  I will
                  prosecute
                    YOU.  --Come,
                       I'll take no
                        denial; We
                     must have a
                 trial:  For
              really this
           morning I've
          nothing
         to do.&quot;
           Said the
             mouse to the
               cur, &quot;Such
                 a trial,
                   dear Sir,
                         With
                     no jury
                  or judge,
                would be
              wasting
             our
              breath.&quot;
               &quot;I'll be
                 judge, I'll
                   be jury,&quot;
                         Said
                    cunning
                      old Fury:
                     &quot;I'll
                      try the
                         whole
                          cause,
                             and
                        condemn
                       you
                      to
                       death.&quot;'
}group</pre>

<p><b>resulting output:</b> <br/> `Fury said to a <br/> mouse, That he <br/> met in the <br/> house, <br/> &quot;Let us <br/> both go to <br/> law: I will <br/> prosecute <br/> YOU. --Come, <br/> I'll take no <br/> denial; We <br/> must have a <br/> trial: For <br/> really this <br/> morning I've <br/> nothing <br/> to do.&quot; <br/> Said the <br/> mouse to the <br/> cur, &quot;Such <br/> a trial, <br/> dear Sir, <br/> With <br/> no jury <br/> or judge, <br/> would be <br/> wasting <br/> our <br/> breath.&quot; <br/> &quot;I'll be <br/> judge, I'll <br/> be jury,&quot; <br/> Said <br/> cunning <br/> old Fury: <br/> &quot;I'll <br/> try the <br/> whole <br/> cause, <br/> and <br/> condemn <br/> you <br/> to <br/> death.&quot;'</p>

 <h2>CODE</h2>
<p>Code tags code{ ... }code (used as with other group tags described above) are used to escape regular sisu markup, and have been used extensively within this document to provide examples of <b>SiSU</b> markup. You cannot however use code tags to escape code tags. They are however used in the same way as group or poem tags.</p>
<p>A code-block is treated as an object and given a single object number. [an option to number each line of code may be considered at some later time]</p>

<p><b>use of code tags instead of poem compared, resulting output:</b></p>
<pre>                    `Fury said to a
                   mouse, That he
                 met in the
               house,
            &quot;Let us
              both go to
                law:  I will
                  prosecute
                    YOU.  --Come,
                       I'll take no
                        denial; We
                     must have a
                 trial:  For
              really this
           morning I've
          nothing
         to do.&quot;
           Said the
             mouse to the
               cur, &quot;Such
                 a trial,
                   dear Sir,
                         With
                     no jury
                  or judge,
                would be
              wasting
             our
              breath.&quot;
               &quot;I'll be
                 judge, I'll
                   be jury,&quot;
                         Said
                    cunning
                      old Fury:
                     &quot;I'll
                      try the
                         whole
                          cause,
                             and
                        condemn
                       you
                      to
                       death.&quot;'</pre>

<p>From <b>SiSU</b> 2.7.7 on you can number codeblocks by placing a hash after the opening code tag code{# as demonstrated here:</p>
<pre>1  |                    `Fury said to a
2  |                   mouse, That he
3  |                 met in the
4  |               house,
5  |            &quot;Let us
6  |              both go to
7  |                law:  I will
8  |                  prosecute
9  |                    YOU.  --Come,
10 |                       I'll take no
11 |                        denial; We
12 |                     must have a
13 |                 trial:  For
14 |              really this
15 |           morning I've
16 |          nothing
17 |         to do.&quot;
18 |           Said the
19 |             mouse to the
20 |               cur, &quot;Such
21 |                 a trial,
22 |                   dear Sir,
23 |                         With
24 |                     no jury
25 |                  or judge,
26 |                would be
27 |              wasting
28 |             our
29 |              breath.&quot;
30 |               &quot;I'll be
31 |                 judge, I'll
32 |                   be jury,&quot;
33 |                         Said
34 |                    cunning
35 |                      old Fury:
36 |                     &quot;I'll
37 |                      try the
38 |                         whole
39 |                          cause,
40 |                             and
41 |                        condemn
42 |                       you
43 |                      to
44 |                       death.&quot;'</pre>
 <h2>ADDITIONAL BREAKS - LINEBREAKS WITHIN OBJECTS, COLUMN AND PAGE-BREAKS</h2> <h2>LINE-BREAKS</h2>
<p>To break a line within a &quot;paragraph object&quot;, two backslashes \\ with a space before and a space or newline after them may be used.</p>
<pre>To break a line within a &quot;paragraph object&quot;,
two backslashes \\ with a space before
and a space or newline after them \\
may be used.</pre>

<p>The html break br enclosed in angle brackets (though undocumented) is available in versions prior to 3.0.13 and 2.9.7 (it remains available for the time being, but is depreciated).</p>
<p>To draw a dividing line dividing paragraphs, see the section on page breaks.</p> <h2>PAGE BREAKS</h2>
<p>Page breaks are only relevant and honored in some output formats. A page break or a new page may be inserted manually using the following markup on a line on its own:</p>
<p>page new =\= breaks the page, starts a new page.</p>
<p>page break -- breaks a column, starts a new column, if using columns, else breaks the page, starts a new page.</p>
<p>page break line across page -..- draws a dividing line, dividing paragraphs</p>
<p>page break:</p>
<pre>-\\-</pre>

<p>page (break) new:</p>
<pre>=\\=</pre>

<p>page (break) line across page (dividing paragraphs):</p>
<pre>-..-</pre>
 <h2>BIBLIOGRAPHY / REFERENCES</h2>
<p>There are three ways to prepare a bibliography using sisu (which are mutually exclusive): (i) manually preparing and marking up as regular text in sisu a list of references, this is treated as a regular document segment (and placed before endnotes if any); (ii) preparing a bibliography, marking a heading level 1~!biblio (note the exclamation mark) and preparing a bibliography using various metadata tags including for author: title: year: a list of which is provided below, or; (iii) as an assistance in preparing a bibliography, marking a heading level 1~!biblio and tagging citations within footnotes for inclusion, identifying citations and having a parser attempt to extract them and build a bibliography of the citations provided.</p>
<p>For the heading/section sequence: endnotes, bibliography then book index to occur, the name biblio or bibliography must be given to the bibliography section, like so:</p>
<pre>1~!biblio~ [Note: heading marker::required title missing]</pre>
 <h2>A MARKUP TAGGED METADATA BIBLIOGRAPHY SECTION</h2>
<p>Here instead of writing your full citations directly in footnotes, each time you have new material to cite, you add it to your bibliography section (if it has not been added yet) providing the information you need against an available list of tags (provided below).</p>
<p>The required tags are au: ti: and year: [^10] an short quick example might be as follows:</p>
<pre>1~!biblio~ [Note: heading marker::required title missing]
au: von Hippel, E.
ti: Perspective: User Toolkits for Innovation
lng: (language)
jo: Journal of Product Innovation Management
vo: 18
ed: (editor)
yr: 2001
note:
sn: Hippel, /{User Toolkits}/ (2001)
id: vHippel_2001
% form:
au: Benkler, Yochai
ti: The Wealth of Networks
st: How Social Production Transforms Markets and Freedom
lng: (language)
pb: Harvard University Press
edn: (edition)
yr: 2006
pl: U.S.
url: http://cyber.law.harvard.edu/wealth_of_networks/Main_Page
note:
sn: Benkler, /{Wealth of Networks}/ (2006)
id: Benkler2006
au: Quixote, Don; Panza, Sancho
ti: Taming Windmills, Keeping True
jo: Imaginary Journal
yr: 1605
url: https://en.wikipedia.org/wiki/Don_Quixote
note: made up to provide an example of author markup for an article with two authors
sn: Quixote &amp; Panza, /{Taming Windmills}/ (1605)
id: quixote1605</pre>

<p>Note that the section name !biblio (or !bibliography) is required for the bibliography to be treated specially as such, and placed after the auto-generated endnote section.</p>
<p>Using this method, work goes into preparing the bibliography, the tags author or editor, year and title are required and will be used to sort the bibliography that is placed under the Bibliography section</p>
<p>The metadata tags may include shortname (sn:) and id, if provided, which are used for substitution within text. Every time the given id is found within the text it will be replaced by the given short title of the work (it is for this reason the short title has sisu markup to italicize the title), it should work with any page numbers to be added, the short title should be one that can easily be used to look up the full description in the bibliography.</p>
<pre>The following footnote~{ quixote1605, pp 1000 - 1001, also Benkler2006 p 1. }~</pre>

<p>would be presented as:</p>
<p>Quixote and Panza, <i>Taming Windmills</i> (1605), pp 1000 - 1001 also, Benkler, <i>Wealth of Networks,</i> (2006) p 1 or rather[^11]</p>
<pre>au: author Surname, FirstNames (if multiple semi-colon separator)
    (required unless editor to be used instead)
ti: title  (required)
st: subtitle
jo: journal
vo: volume
ed: editor (required if author not provided)
tr: translator
src: source (generic field where others are not appropriate)
in: in (like src)
pl: place/location (state, country)
pb: publisher
edn: edition
yr: year (yyyy or yyyy-mm or yyyy-mm-dd) (required)
pg: pages
url: http://url
note: note
id: create_short_identifier e.g. authorSurnameYear
    (used in substitutions: when found within text will be
    replaced by the short name provided)
sn: short name e.g. Author, /{short title}/, Year
    (used in substitutions: when an id is found within text
    the short name will be used to replace it)</pre>
 <h2>TAGGING CITATIONS FOR INCLUSION IN THE BIBLIOGRAPHY</h2>
<p>Here whenever you make a citation that you wish be included in the bibliography, you tag the citation as such using special delimiters (which are subsequently removed from the final text produced by sisu)</p>
<p>Here you would write something like the following, either in regular text or a footnote</p>
<pre>See .: Quixote, Don; Panza, Sancho /{Taming Windmills, Keeping True}/ (1605) :.</pre>

<p><b>SiSU</b> will parse for a number of patterns within the delimiters to try make out the authors, title, date etc. and from that create a Bibliography. This is more limited than the previously described method of preparing a tagged bibliography, and using an id within text to identify the work, which also lends itself to greater consistency.</p> <h2>GLOSSARY</h2>
<p>Using the section name 1~!glossary results in the Glossary being treated specially as such, and placed after the auto-generated endnote section (before the bibliography/list of references if there is one).</p>
<p>The Glossary is ordinary text marked up in a manner deemed suitable for that purpose. e.g. with the term in bold, possibly with a hanging indent.</p>
<pre>1~!glossary~ [Note: heading marker::required title missing]
_0_1 *{GPL}* An abbreviation that stands for &quot;General Purpose License.&quot; ...
_0_1 [provide your list of terms and definitions]</pre>

<p>In the given example the first line is not indented subsequent lines are by one level, and the term to be defined is in bold text.</p> <h2>BOOK INDEX</h2>
<p>To make an index append to paragraph the book index term relates to it, using an equal sign and curly braces.</p>
<p>Currently two levels are provided, a main term and if needed a sub-term. Sub-terms are separated from the main term by a colon.</p>
<pre>  Paragraph containing main term and sub-term.
  ={Main term:sub-term}</pre>

<p>The index syntax starts on a new line, but there should not be an empty line between paragraph and index markup.</p>
<p>The structure of the resulting index would be:</p>
<pre>  Main term, 1
    sub-term, 1</pre>

<p>Several terms may relate to a paragraph, they are separated by a semicolon. If the term refers to more than one paragraph, indicate the number of paragraphs.</p>
<pre>  Paragraph containing main term, second term and sub-term.
  ={first term; second term: sub-term}</pre>

<p>The structure of the resulting index would be:</p>
<pre>  First term, 1,
  Second term, 1,
    sub-term, 1</pre>

<p>If multiple sub-terms appear under one paragraph, they are separated under the main term heading from each other by a pipe symbol.</p>
<pre>  Paragraph containing main term, second term and sub-term.
  ={Main term:
      sub-term+2|second sub-term;
    Another term
   }
  A paragraph that continues discussion of the first sub-term</pre>

<p>The plus one in the example provided indicates the first sub-term spans one additional paragraph. The logical structure of the resulting index would be:</p>
<pre>  Main term, 1,
    sub-term, 1-3,
    second sub-term, 1,
  Another term, 1</pre>
 <h2>COMPOSITE DOCUMENTS MARKUP</h2>
<p>It is possible to build a document by creating a master document that requires other documents. The documents required may be complete documents that could be generated independently, or they could be markup snippets, prepared so as to be easily available to be placed within another text. If the calling document is a master document (built from other documents), it should be named with the suffix <b>.ssm</b> Within this document you would provide information on the other documents that should be included within the text. These may be other documents that would be processed in a regular way, or markup bits prepared only for inclusion within a master document <b>.sst</b> regular markup file, or <b>.ssi</b> (insert/information) A secondary file of the composite document is built prior to processing with the same prefix and the suffix <b>._sst</b></p>
<p>basic markup for importing a document into a master document</p>
<pre>&lt;&lt; filename1.sst
&lt;&lt; filename2.ssi</pre>

<p>The form described above should be relied on. Within the <i>Vim</i> editor it results in the text thus linked becoming hyperlinked to the document it is calling in which is convenient for editing.</p> <h2>SUBSTITUTIONS</h2>
<p><b>markup example:</b></p>
<pre>The current Debian is ${debian_stable} the next debian will be ${debian_testing}
Configure substitution in _sisu/sisu_document_make
@make:
:substitute: /${debian_stable}/,'*{Wheezy}*' /${debian_testing}/,'*{Jessie}*'</pre>

<p><b>resulting output:</b></p>
<p>The current <b>Debian</b> is <b>Jessie</b> the next debian will be <b>Stretch</b></p>
<p>Configure substitution in _sisu/sisu_document_make</p> <h2>SISU FILETYPES</h2>
<p><b>SiSU</b> has <i>plaintext</i> and binary filetypes, and can process either type of document.</p> <h2>.SST .SSM .SSI MARKED UP PLAIN TEXT</h2>
<dl> 
<dt><b>SiSU</b></dt> 
<dd>documents are prepared as plain-text (utf-8) files with <b>SiSU</b> markup. They may make reference to and contain images (for example), which are stored in the directory beneath them _sisu/image. 〔b¤SiSU <i>plaintext</i> markup files are of three types that may be distinguished by the file extension used: regular text .sst; master documents, composite documents that incorporate other text, which can be any regular text or text insert; and inserts the contents of which are like regular text except these are marked .ssi and are not processed.  <p><b>SiSU</b> processing can be done directly against a sisu documents; which may be located locally or on a remote server for which a url is provided.</p>  <p><b>SiSU</b> source markup can be shared with the command:</p> <p> <br/> sisu -s [filename]</p> </dd>
</dl> <h2>SISU TEXT - REGULAR FILES (.SST)</h2>
<p>The most common form of document in <b>SiSU,</b> see the section on <b>SiSU</b> markup.</p> <h2>SISU MASTER FILES (.SSM)</h2>
<p>Composite documents which incorporate other <b>SiSU</b> documents which may be either regular <b>SiSU</b> text .sst which may be generated independently, or inserts prepared solely for the purpose of being incorporated into one or more master documents.</p>
<p>The mechanism by which master files incorporate other documents is described as one of the headings under under <b>SiSU</b> markup in the <b>SiSU</b> manual.</p>
<p>Note: Master documents may be prepared in a similar way to regular documents, and processing will occur normally if a .sst file is renamed .ssm without requiring any other documents; the .ssm marker flags that the document may contain other documents.</p>
<p>Note: a secondary file of the composite document is built prior to processing with the same prefix and the suffix ._sst [^12]</p> <h2>SISU INSERT FILES (.SSI)</h2>
<p>Inserts are documents prepared solely for the purpose of being incorporated into one or more master documents. They resemble regular <b>SiSU</b> text files (.sst). Since sisu -5.5.0 (6.1.0) .ssi files can like .ssm files include other .sst or .ssm files. .ssi files cannot be called by the sisu processor directly and can only be incorporated in other documents. Making a file a .ssi file is a quick and convenient way of breaking up a document that is to be included in a master document, and flagging that the file to be incorporated .ssi is not intended that the file should be processed on its own.</p> <h2>SISUPOD, ZIPPED BINARY CONTAINER (SISUPOD.ZIP, .SSP)</h2>
<p>A sisupod is a zipped <b>SiSU</b> text file or set of <b>SiSU</b> text files and any associated images that they contain (this will be extended to include sound and multimedia-files)</p>
<dl> 
<dt><b>SiSU</b></dt> 
<dd><i>plaintext</i> files rely on a recognised directory structure to find contents such as images associated with documents, but all images for example for all documents contained in a directory are located in the sub-directory _sisu/image. Without the ability to create a sisupod it can be inconvenient to manually identify all other files associated with a document. A sisupod automatically bundles all associated files with the document that is turned into a pod. <p>The structure of the sisupod is such that it may for example contain a single document and its associated images; a master document and its associated documents and anything else; or the zipped contents of a whole directory of prepared <b>SiSU</b> documents.</p> <p>The command to create a sisupod is:</p> <p> <br/> sisu -S [filename]</p> <p>Alternatively, make a pod of the contents of a whole directory:</p> <p> <br/> sisu -S</p>  <p><b>SiSU</b> processing can be done directly against a sisupod; which may be located locally or on a remote server for which a url is provided.</p> <p>&lt;http://www.sisudoc.org/sisu/sisu_commands&gt;</p> <p>&lt;http://www.sisudoc.org/sisu/sisu_manual&gt;</p> </dd>
</dl>   <h2>CONFIG.YML</h2>
<p><b>SiSU</b> configration parameters are adjusted in the configuration file, which can be used to override the defaults set. This includes such things as which directory interim processing should be done in and where the generated output should be placed.</p>
<p>The <b>SiSU</b> configuration file is a yaml file, which means indentation is significant.</p>

<p><b>SiSU</b> resource configuration is determined by looking at the following files if they exist:</p>
<p> <br/> ./_sisu/v7/sisurc.yml</p>
<p> <br/> ./_sisu/sisurc.yml</p>
<p> <br/> ~/.sisu/v7/sisurc.yml</p>
<p> <br/> ~/.sisu/sisurc.yml</p>
<p> <br/> /etc/sisu/v7/sisurc.yml</p>
<p> <br/> /etc/sisu/sisurc.yml</p>
<p>The search is in the order listed, and the first one found is used.</p>
<p>In the absence of instructions in any of these it falls back to the internal program defaults.</p>
<p>Configuration determines the output and processing directories and the database access details.</p>
<p>If <b>SiSU</b> is installed a sample sisurc.yml may be found in /etc/sisu/sisurc.yml</p> <h2>SISU_DOCUMENT_MAKE</h2>
<p>Most sisu document headers relate to metadata, the exception is the @make: header which provides processing related information. The default contents of the @make header may be set by placing them in a file sisu_document_make.</p>
<p>The search order is as for resource configuration:</p>
<p> <br/> ./_sisu/v7/sisu_document_make</p>
<p> <br/> ./_sisu/sisu_document_make</p>
<p> <br/> ~/.sisu/v7/sisu_document_make</p>
<p> <br/> ~/.sisu/sisu_document_make</p>
<p> <br/> /etc/sisu/v7/sisu_document_make</p>
<p> <br/> /etc/sisu/sisu_document_make</p>
<p>A sample sisu_document_make can be found in the _sisu/ directory under along with the provided sisu markup samples.</p> <h2>CSS - CASCADING STYLE SHEETS (FOR HTML, XHTML AND XML)</h2>
<p>CSS files to modify the appearance of <b>SiSU</b> html, <i>XHTML</i> or <i>XML</i> may be placed in the configuration directory: ./_sisu/css ; ~/.sisu/css or; /etc/sisu/css and these will be copied to the output directories with the command sisu -CC.</p>
<p>The basic CSS file for html output is html. css, placing a file of that name in directory _sisu/css or equivalent will result in the default file of that name being overwritten.</p>

<p><i>HTML:</i> html. css</p>

<p><i>XML</i> DOM: dom.css</p>

<p><i>XML</i> SAX: sax.css</p>

<p><i>XHTML:</i> xhtml. css</p>
<p>The default homepage may use homepage.css or html. css</p>
<p>Under consideration is to permit the placement of a CSS file with a different name in directory _sisu/css directory or equivalent.[^13]</p> <h2>ORGANISING CONTENT - DIRECTORY STRUCTURE AND MAPPING</h2>
<p><b>SiSU</b> v3 has new options for the source directory tree, and output directory structures of which there are 3 alternatives.</p> <h2>DOCUMENT SOURCE DIRECTORY</h2>
<p>The document source directory is the directory in which sisu processing commands are given. It contains the sisu source files (.sst .ssm .ssi), or (for sisu v3 may contain) subdirectories with language codes which contain the sisu source files, so all English files would go in subdirectory en/, French in fr/, Spanish in es/ and so on. ISO 639-1 codes are used (as varied by po4a). A list of available languages (and possible sub-directory names) can be obtained with the command &quot;sisu --help lang&quot; The list of languages is limited to langagues supported by XeTeX polyglosia.</p> <h2>GENERAL DIRECTORIES</h2>
<pre> ./subject_name/
% files stored at this level e.g. sisu_manual.sst or
% for sisu v3 may be under language sub-directories
% e.g.
 ./subject_name/en
 ./subject_name/fr
 ./subject_name/es
 ./subject_name/_sisu
 ./subject_name/_sisu/css
 ./subject_name/_sisu/image</pre>
  <h2>OUTPUT DIRECTORY ROOT</h2>
<p>The output directory root can be set in the sisurc.yml file. Under the root, subdirectories are made for each directory in which a document set resides. If you have a directory named poems or conventions, that directory will be created under the output directory root and the output for all documents contained in the directory of a particular name will be generated to subdirectories beneath that directory (poem or conventions). A document will be placed in a subdirectory of the same name as the document with the filetype identifier stripped (.sst .ssm)</p>
<p>The last part of a directory path, representing the sub-directory in which a document set resides, is the directory name that will be used for the output directory. This has implications for the organisation of document collections as it could make sense to place documents of a particular subject, or type within a directory identifying them. This grouping as suggested could be by subject (sales_law, english_literature); or just as conveniently by some other classification (X University). The mapping means it is also possible to place in the same output directory documents that are for organisational purposes kept separately, for example documents on a given subject of two different institutions may be kept in two different directories of the same name, under a directory named after each institution, and these would be output to the same output directory. Skins could be associated with each institution on a directory basis and resulting documents will take on the appropriate different appearance.</p> <h2>ALTERNATIVE OUTPUT STRUCTURES</h2>
<p>There are 3 possibile output structures described as being, by language, by filetype or by filename, the selection is made in sisurc.yml</p>
<pre>#% output_dir_structure_by: language; filetype; or filename
output_dir_structure_by: language   #(language &amp; filetype, preferred?)
#output_dir_structure_by: filetype
#output_dir_structure_by: filename  #(default, closest to original v1 &amp; v2)</pre>
 <h2>BY LANGUAGE</h2>
<p>The by language directory structure places output files</p>
<p>The by language directory structure separates output files by language code (all files of a given language), and within the language directory by filetype.</p>
<p>Its selection is configured in sisurc.yml</p>
<p>output_dir_structure_by: language</p>
<pre>    |-- en
    |-- epub
    |-- hashes
    |-- html
    | |-- viral_spiral.david_bollier
    | |-- manifest
    | |-- qrcode
    | |-- odt
    | |-- pdf
    | |-- sitemaps
    | |-- txt
    | |-- xhtml
    | `-- xml
    |-- po4a
    | `-- live-manual
    |     |-- po
    |     |-- fr
    |     `-- pot
    `-- _sisu
        |-- css
        |-- image
        |-- image_sys -&gt; ../../_sisu/image_sys
        `-- xml
            |-- rnc
            |-- rng
            `-- xsd</pre>

<p>#by: language subject_dir/en/manifest/filename.html</p> <h2>BY FILETYPE</h2>
<p>The by filetype directory structure separates output files by filetype, all html files in one directory pdfs in another and so on. Filenames are given a language extension.</p>
<p>Its selection is configured in sisurc.yml</p>
<p>output_dir_structure_by: filetype</p>
<pre>    |-- epub
    |-- hashes
    |-- html
    |-- viral_spiral.david_bollier
    |-- manifest
    |-- qrcode
    |-- odt
    |-- pdf
    |-- po4a
    |-- live-manual
    |     |-- po
    |     |-- fr
    |     `-- pot
    |-- _sisu
    | |-- css
    | |-- image
    | |-- image_sys -&gt; ../../_sisu/image_sys
    | `-- xml
    |     |-- rnc
    |     |-- rng
    |     `-- xsd
    |-- sitemaps
    |-- txt
    |-- xhtml
    `-- xml</pre>

<p>#by: filetype subject_dir/html/filename/manifest.en.html</p> <h2>BY FILENAME</h2>
<p>The by filename directory structure places most output of a particular file (the different filetypes) in a common directory.</p>
<p>Its selection is configured in sisurc.yml</p>
<p>output_dir_structure_by: filename</p>
<pre>    |-- epub
    |-- po4a
    |-- live-manual
    |     |-- po
    |     |-- fr
    |     `-- pot
    |-- _sisu
    | |-- css
    | |-- image
    | |-- image_sys -&gt; ../../_sisu/image_sys
    | `-- xml
    |     |-- rnc
    |     |-- rng
    |     `-- xsd
    |-- sitemaps
    |-- src
    |-- pod
    `-- viral_spiral.david_bollier</pre>

<p>#by: filename subject_dir/filename/manifest.en.html</p> <h2>REMOTE DIRECTORIES</h2>
<pre> ./subject_name/
% containing sub_directories named after the generated files from which they are made
 ./subject_name/src
% contains shared source files text and binary e.g. sisu_manual.sst and sisu_manual.sst.zip
 ./subject_name/_sisu
% configuration file e.g. sisurc.yml
 ./subject_name/_sisu/skin
% skins in various skin directories doc, dir, site, yml
 ./subject_name/_sisu/css
 ./subject_name/_sisu/image
% images for documents contained in this directory
 ./subject_name/_sisu/mm</pre>
 <h2>SISUPOD</h2>
<pre> ./sisupod/
% files stored at this level e.g. sisu_manual.sst
 ./sisupod/_sisu
% configuration file e.g. sisurc.yml
 ./sisupod/_sisu/skin
% skins in various skin directories doc, dir, site, yml
 ./sisupod/_sisu/css
 ./sisupod/_sisu/image
% images for documents contained in this directory
 ./sisupod/_sisu/mm</pre>
 <h2>HOMEPAGES</h2>
<p><b>SiSU</b> is about the ability to auto-generate documents. Home pages are regarded as custom built items, and are not created by <b>SiSU.</b> More accurately, <b>SiSU</b> has a default home page, which will not be appropriate for use with other sites, and the means to provide your own home page instead in one of two ways as part of a site's configuration, these being:</p>
<p>1. through placing your home page and other custom built documents in the subdirectory _sisu/home/ (this probably being the easier and more convenient option)</p>
<p>2. through providing what you want as the home page in a skin,</p>
<p>Document sets are contained in directories, usually organised by site or subject. Each directory can/should have its own homepage. See the section on directory structure and organisation of content.</p> <h2>HOME PAGE AND OTHER CUSTOM BUILT PAGES IN A SUB-DIRECTORY</h2>
<p>Custom built pages, including the home page index.html may be placed within the configuration directory _sisu/home/ in any of the locations that is searched for the configuration directory, namely ./_sisu ; ~/_sisu ; /etc/sisu From there they are copied to the root of the output directory with the command:</p>
<p> <br/> sisu -CC</p>  <h2>MARKUP EXAMPLES</h2>
<p>Current markup examples and document output samples are provided off &lt;http://sisudoc.org&gt; or &lt;http://www.jus.uio.no/sisu&gt; and in the sisu -markup-sample package available off &lt;http://git.sisudoc.org&gt;</p>
<p>For some documents hardly any markup at all is required at all, other than a header, and an indication that the levels to be taken into account by the program in generating its output are.</p> <h2>SISU MARKUP SAMPLES</h2>
<p>A few additional sample books prepared as sisu markup samples, output formats to be generated using <b>SiSU</b> are contained in a separate package sisu -markup-samples. sisu -markup-samples contains books (prepared using sisu markup), that were released by their authors various licenses mostly different Creative Commons licences that do not permit inclusion in the <b>Debian</b> Project as they have requirements that do not meet the <b>Debian</b> Free Software Guidelines for various reasons, most commonly that they require that the original substantive text remain unchanged, and sometimes that the works be used only non-commercially.</p>

<p><i>Accelerando,</i> Charles Stross (2005) accelerando.charles_stross.sst</p>

<p><i>Alice's Adventures in Wonderland,</i> Lewis Carroll (1865) alices_adventures_in_wonderland.lewis_carroll.sst</p>

<p><i>CONTENT,</i> Cory Doctorow (2008) content.cory_doctorow.sst</p>

<p><i>Democratizing Innovation,</i> Eric von Hippel (2005) democratizing_innovation.eric_von_hippel.sst</p>

<p><i>Down and Out in the Magic Kingdom,</i> Cory Doctorow (2003) down_and_out_in_the_magic_kingdom.cory_doctorow.sst</p>

<p><i>For the Win,</i> Cory Doctorow (2010) for_the_win.cory_doctorow.sst</p>

<p><i>Free as in Freedom - Richard Stallman's Crusade for Free Software,</i> Sam Williams (2002) free_as_in_freedom.richard_stallman_crusade_for_free_software.sam_williams.sst</p>

<p><i>Free as in Freedom 2.0 - Richard Stallman and the Free Software Revolution,</i> Sam Williams (2002), Richard M. Stallman (2010) free_as_in_freedom_2.richard_stallman_and_the_free_software_revolution.sam_williams.richard_stallman.sst</p>

<p><i>Free Culture - How Big Media Uses Technology and the Law to Lock Down</i> Culture and Control Creativity, Lawrence Lessig (2004) free_culture.lawrence_lessig.sst</p>

<p><i>Free For All - How Linux and the Free Software Movement Undercut the High</i> Tech Titans, Peter Wayner (2002) free_for_all.peter_wayner.sst</p>

<p><i>GNU GENERAL PUBLIC LICENSE v2,</i> Free Software Foundation (1991) gpl2.fsf.sst</p>

<p><i>GNU GENERAL PUBLIC LICENSE v3,</i> Free Software Foundation (2007) gpl3.fsf.sst</p>

<p><i>Gulliver's Travels,</i> Jonathan Swift (1726 / 1735) gullivers_travels.jonathan_swift.sst</p>

<p><i>Little Brother,</i> Cory Doctorow (2008) little_brother.cory_doctorow.sst</p>

<p><i>The Cathederal and the Bazaar,</i> Eric Raymond (2000) the_cathedral_and_the_bazaar.eric_s_raymond.sst</p>

<p><i>The Public Domain - Enclosing the Commons of the Mind,</i> James Boyle (2008) the_public_domain.james_boyle.sst</p>

<p><i>The Wealth of Networks - How Social Production Transforms Markets and</i> Freedom, Yochai Benkler (2006) the_wealth_of_networks.yochai_benkler.sst</p>

<p><i>Through the Looking Glass,</i> Lewis Carroll (1871) through_the_looking_glass.lewis_carroll.sst</p>

<p><i>Two Bits - The Cultural Significance of Free Software,</i> Christopher Kelty (2008) two_bits.christopher_kelty.sst</p>

<p><i>UN Contracts for International Sale of Goods,</i> UN (1980) un_contracts_international_sale_of_goods_convention_1980.sst</p>

<p><i>Viral Spiral,</i> David Bollier (2008) viral_spiral.david_bollier.sst</p> <h2>SISU SEARCH - INTRODUCTION</h2>
<p>Because the document structure of sites created is clearly defined, and the text <i>object citation system</i> is available hypothetically at least, for all forms of output, it is possible to search the sql database, and either read results from that database, or map the results to the html or other output, which has richer text markup.</p>

<p><b>SiSU</b> can populate a relational sql type database with documents at an object level, including objects numbers that are shared across different output types. Making a document corpus searchable with that degree of granularity. Basically, your match criteria is met by these documents and at these locations within each document, which can be viewed within the database directly or in various output formats.</p>

<p><b>SiSU</b> can populate an sql database (sqlite3 or postgresql) with documents made up of their objects. It also can generate a cgi search form that can be used to query the database.</p>
<p>In order to use the built in search functionality you would take the following steps.</p>
<p>* use sisu to populate an sql database with with a sisu markup content</p>
<p> <br/> * sqlite3 should work out of the box</p>
<p> <br/> * postgresql may require some initial database configuration</p>
<p>* provide a way to query the database, which sisu can assist with by</p>
<p> <br/> * generating a sample ruby cgi search form, required (sisu configuration <br/> recommended)</p>
<p> <br/> * adding a query field for this search form to be added to all html files <br/> (sisu configuration required)</p>  <h2>POPULATE THE DATABASE</h2>
<p>TO populate the sql database, run sisu against a sisu markup file with one of the following sets of flags</p>
<pre>sisu --sqlite filename.sst</pre>

<p>creates an sqlite3 database containing searchable content of just the sisu markup document selected</p>
<pre>sisu --sqlite --update filename.sst</pre>

<p>creates an sqlite3 database containing searchable content of marked up document(s) selected by the user from a common directory</p>
<pre>sisu --pg --update filename.sst</pre>

<p>fills a postgresql database with searchable content of marked up document(s) selected by the user from a common directory</p>
<p>For postgresql the first time the command is run in a given directory the user will be prompted to create the requisite database, at the time of writing the prompt sisu provides is as follows:</p>
<pre>no connection with pg database established, you may need to run:
    createdb &quot;SiSU.7a.current&quot;
  after that don't forget to run:
    sisu --pg --createall
  before attempting to populate the database</pre>

<p>The named database that sisu expects to find must exist and if necessary be created using postgresql tools. If the database exist but the database tables do not, sisu will attempt to create the tables it needs, the equivalent of the requested sisu --pg --createall command.</p>
<p>Once this is done, the sql database is populated and ready to be queried.</p> <h2>SQL TYPE DATABASES</h2>
<p><b>SiSU</b> feeds sisu markup documents into sql type databases <i>PostgreSQL</i> [^14] and/or <i>SQLite</i> [^15] database together with information related to document structure.</p>
<p>This is one of the more interesting output forms, as all the structural data of the documents are retained (though can be ignored by the user of the database should they so choose). All site texts/documents are (currently) streamed to four tables:</p>
<p> <br/> * one containing semantic (and other) headers, including, title, author, <br/> subject, (the <br/> <i>Dublin Core.</i> <br/> ..);</p>
<p> <br/> * another the substantive texts by individual &quot;paragraph&quot; (or object) - along <br/> with structural information, each paragraph being identifiable by its <br/> paragraph number (if it has one which almost all of them do), and the <br/> substantive text of each paragraph quite naturally being searchable (both in <br/> formatted and clean text versions for searching); and</p>
<p> <br/> * a third containing endnotes cross-referenced back to the paragraph from <br/> which they are referenced (both in formatted and clean text versions for <br/> searching).</p>
<p> <br/> * a fourth table with a one to one relation with the headers table contains <br/> full text versions of output, eg. pdf, html, xml, and <br/> <i>ascii.</i></p>
<p>There is of course the possibility to add further structures.</p>
<p>At this level <b>SiSU</b> loads a relational database with documents chunked into objects, their smallest logical structurally constituent parts, as text objects, with their object citation number and all other structural information needed to construct the document. Text is stored (at this text object level) with and without elementary markup tagging, the stripped version being so as to facilitate ease of searching.</p>
<p>Being able to search a relational database at an object level with the <b>SiSU</b> citation system is an effective way of locating content generated by <b>SiSU.</b> As individual text objects of a document stored (and indexed) together with object numbers, and all versions of the document have the same numbering, complex searches can be tailored to return just the locations of the search results relevant for all available output formats, with live links to the precise locations in the database or in html/xml documents; or, the structural information provided makes it possible to search the full contents of the database and have headings in which search content appears, or to search only headings etc. (as the <i>Dublin Core</i> is incorporated it is easy to make use of that as well).</p>  <h2>NAME</h2>
<p><b>SiSU</b> - Structured information, Serialized Units - a document publishing system, postgresql dependency package</p> <h2>DESCRIPTION</h2>
<p>Information related to using postgresql with sisu (and related to the sisu_postgresql dependency package, which is a dummy package to install dependencies needed for <b>SiSU</b> to populate a postgresql database, this being part of <b>SiSU</b> - man sisu) .</p> <h2>SYNOPSIS</h2><p> sisu -D [instruction] [filename/wildcard if required]</p>
<p> <br/> sisu -D --pg --[instruction] [filename/wildcard if required]</p> <h2>COMMANDS</h2>
<p>Mappings to two databases are provided by default, postgresql and sqlite, the same commands are used within sisu to construct and populate databases however -d (lowercase) denotes sqlite and -D (uppercase) denotes postgresql, alternatively --sqlite or --pgsql may be used</p>

<p><b>-D or --pgsql</b> may be used interchangeably.</p> <h2>CREATE AND DESTROY DATABASE</h2>
<dl> 
<dt><b>--pgsql --createall</b></dt> 
<dd>initial step, creates required relations (tables, indexes) in existing (postgresql) database (a database should be created manually and given the same name as working directory, as requested) (rb.dbi)</dd> 
<dt><b>sisu -D --createdb</b></dt> 
<dd>creates database where no database existed before</dd> 
<dt><b>sisu -D --create</b></dt> 
<dd>creates database tables where no database tables existed before</dd> 
<dt><b>sisu -D --Dropall</b></dt> 
<dd>destroys database (including all its content)! kills data and drops tables, indexes and database associated with a given directory (and directories of the same name).</dd> 
<dt><b>sisu -D --recreate</b></dt> 
<dd>destroys existing database and builds a new empty database structure</dd>
</dl> <h2>IMPORT AND REMOVE DOCUMENTS</h2>
<dl> 
<dt><b>sisu -D --import -v [filename/wildcard]</b></dt> 
<dd>populates database with the contents of the file. Imports documents(s) specified to a postgresql database (at an object level).</dd> 
<dt><b>sisu -D --update -v [filename/wildcard]</b></dt> 
<dd>updates file contents in database</dd> 
<dt><b>sisu -D --remove -v [filename/wildcard]</b></dt> 
<dd>removes specified document from postgresql database.</dd>
</dl>  <h2>NAME</h2>
<p><b>SiSU</b> - Structured information, Serialized Units - a document publishing system.</p> <h2>DESCRIPTION</h2>
<p>Information related to using sqlite with sisu (and related to the sisu_sqlite dependency package, which is a dummy package to install dependencies needed for <b>SiSU</b> to populate an sqlite database, this being part of <b>SiSU</b> - man sisu) .</p> <h2>SYNOPSIS</h2><p> sisu -d [instruction] [filename/wildcard if required]</p>
<p> <br/> sisu -d --(sqlite|pg) --[instruction] [filename/wildcard if required]</p> <h2>COMMANDS</h2>
<p>Mappings to two databases are provided by default, postgresql and sqlite, the same commands are used within sisu to construct and populate databases however -d (lowercase) denotes sqlite and -D (uppercase) denotes postgresql, alternatively --sqlite or --pgsql may be used</p>

<p><b>-d or --sqlite</b> may be used interchangeably.</p> <h2>CREATE AND DESTROY DATABASE</h2>
<dl> 
<dt><b>--sqlite --createall</b></dt> 
<dd>initial step, creates required relations (tables, indexes) in existing (sqlite) database (a database should be created manually and given the same name as working directory, as requested) (rb.dbi)</dd> 
<dt><b>sisu -d --createdb</b></dt> 
<dd>creates database where no database existed before</dd> 
<dt><b>sisu -d --create</b></dt> 
<dd>creates database tables where no database tables existed before</dd> 
<dt><b>sisu -d --dropall</b></dt> 
<dd>destroys database (including all its content)! kills data and drops tables, indexes and database associated with a given directory (and directories of the same name).</dd> 
<dt><b>sisu -d --recreate</b></dt> 
<dd>destroys existing database and builds a new empty database structure</dd>
</dl> <h2>IMPORT AND REMOVE DOCUMENTS</h2>
<dl> 
<dt><b>sisu -d --import -v [filename/wildcard]</b></dt> 
<dd>populates database with the contents of the file. Imports documents(s) specified to an sqlite database (at an object level).</dd> 
<dt><b>sisu -d --update -v [filename/wildcard]</b></dt> 
<dd>updates file contents in database</dd> 
<dt><b>sisu -d --remove -v [filename/wildcard]</b></dt> 
<dd>removes specified document from sqlite database.</dd>
</dl> <h2>CGI SEARCH FORM</h2>
<p>For the search form, which is a single search page</p>
<p>* configure the search form</p>
<p>* generate the sample search form with the sisu command, (this will be based on the configuration settings and existing found sisu databases)</p>
<p>For postgresql web content you may need to edit the search cgi script. Two things to look out for are that the user is set as needed, and that the any different databases that you wish to be able to query are listed.</p>
<p>correctly, you may want www-data rather than your username.</p>
<pre>@user='www-data'</pre>

<p>* check the search form, copy it to the appropriate cgi directory and set the correct permissions</p>
<p>For a search form to appear on each html page, you need to:</p>
<p>* rely on the above mentioned configuration of the search form</p>
<p>* configure the html search form to be on</p>
<p>* run the html command</p> <h2>SETUP SEARCH FORM</h2>
<p>You will need a web server, httpd with cgi enabled, and a postgresql database to which you are able to create databases.</p>
<p>Setup postgresql, make sure you are able to create and write to the database, e.g.:</p>
<pre>sudo su postgres
  createuser -d -a ralph</pre>

<p>You then need to create the database that sisu will use, for sisu manual in the directory manual/en for example, (when you try to populate a database that does not exist sisu prompts as to whether it exists):</p>
<pre>createdb SiSU.7a.manual</pre>

<p><b>SiSU</b> is then able to create the required tables that allow you to populate the database with documents in the directory for which it has been created:</p>
<pre>sisu --pg --createall -v</pre>

<p>You can then start to populate the database, in this example with a single document:</p>
<pre>sisu --pg --update -v en/sisu_manual.ssm</pre>

<p>To create a sample search form, from within the same directory run:</p>
<pre>sisu --sample-search-form --db-pg</pre>

<p>and copy the resulting cgi form to your cgi-bin directory</p>
<p>A sample setup for nginx is provided that assumes data will be stored under /srv/www and cgi scripts under /srv/cgi</p> <h2>SEARCH - DATABASE FRONTEND SAMPLE, UTILISING DATABASE AND SISU FEATURES,</h2>
<p>INCLUDING OBJECT CITATION NUMBERING (BACKEND CURRENTLY POSTGRESQL)</p>

<p>Sample search frontend &lt;http://search.sisudoc.org&gt; [^16] A small database and sample query front-end (search from) that makes use of the citation system, .I object citation numbering to demonstrates functionality.[^17]</p>

<p><b>SiSU</b> can provide information on which documents are matched and at what locations within each document the matches are found. These results are relevant across all outputs using <i>object citation numbering,</i> which includes html, <i>XML,</i> <i>EPUB,</i> <i>LaTeX,</i> <i>PDF</i> and indeed the <i>SQL</i> database. You can then refer to one of the other outputs or in the <i>SQL</i> database expand the text within the matched objects (paragraphs) in the documents matched.</p>
<p>Note you may set results either for documents matched and object number locations within each matched document meeting the search criteria; or display the names of the documents matched along with the objects (paragraphs) that meet the search criteria.[^18]</p>
<dl> 
<dt><b>sisu -F --webserv-webrick</b></dt> 
<dd>builds a cgi web search frontend for the database created <p>The following is feedback on the setup on a machine provided by the help command:</p> <p> <br/> sisu --help sql</p> <pre>Postgresql
  user:             ralph
  current db set:   SiSU_sisu
  port:             5432
  dbi connect:      DBI:Pg:database=SiSU_sisu;port=5432
sqlite
  current db set:   /home/ralph/sisu_www/sisu/sisu_sqlite.db
  dbi connect       DBI:SQLite:/home/ralph/sisu_www/sisu/sisu_sqlite.db</pre>  <p>Note on databases built</p> <p>By default, [unless otherwise specified] databases are built on a directory basis, from collections of documents within that directory. The name of the directory you choose to work from is used as the database name, i.e. if you are working in a directory called /home/ralph/ebook the database SiSU_ebook is used. [otherwise a manual mapping for the collection is necessary]</p> </dd>
</dl> <h2>SEARCH FORM</h2>
<dl> 
<dt><b>sisu -F</b></dt> 
<dd>generates a sample search form, which must be copied to the web-server cgi directory</dd> 
<dt><b>sisu -F --webserv-webrick</b></dt> 
<dd>generates a sample search form for use with the webrick server, which must be copied to the web-server cgi directory</dd> 
<dt><b>sisu -W</b></dt> 
<dd>starts the webrick server which should be available wherever sisu is properly installed <p>The generated search form must be copied manually to the webserver directory as instructed</p> </dd>
</dl>  <h2>NAME</h2>
<p><b>SiSU</b> - Structured information, Serialized Units - a document publishing system</p> <h2>SYNOPSIS</h2>
<p>sisu_webrick [port]</p>
<p>or</p>
<p>sisu -W [port]</p> <h2>DESCRIPTION</h2>
<p>sisu_webrick is part of <b>SiSU</b> (man sisu) sisu_webrick starts <b>Ruby</b> <b>SiSU</b> output is written, providing a list of these directories (assuming <b>SiSU</b> is in use and they exist).</p>
<p>The default port for sisu_webrick is set to 8081, this may be modified in the yaml file: ~/.sisu/sisurc.yml a sample of which is provided as /etc/sisu/sisurc.yml (or in the equivalent directory on your system).</p> <h2>SUMMARY OF MAN PAGE</h2>
<p>sisu_webrick, may be started on it's own with the command: sisu_webrick [port] or using the sisu command with the -W flag: sisu -W [port]</p>
<p>where no port is given and settings are unchanged the default port is 8081</p> <h2>DOCUMENT PROCESSING COMMAND FLAGS</h2>
<p>sisu -W [port] starts <b>Ruby</b> Webrick web-server, serving <b>SiSU</b> output directories, on the port provided, or if no port is provided and the defaults have not been changed in ~/.sisu/sisurc.yaml then on port 8081</p> <h2>SUMMARY OF FEATURES</h2>
<p>* sparse/minimal markup (clean utf-8 source texts). Documents are prepared in a single <i>UTF-8</i> file using a minimalistic mnemonic syntax. Typical literature, documents like &quot;War and Peace&quot; require almost no markup, and most of the headers are optional.</p>
<p>* markup is easily readable/parsable by the human eye, (basic markup is simpler and more sparse than the most basic <i>HTML</i> ) , [this may also be converted to <i>XML</i> representations of the same input/source document].</p>
<p>* markup defines document structure (this may be done once in a header pattern-match description, or for heading levels individually); basic text attributes (bold, italics, underscore, strike-through etc.) as required; and semantic information related to the document (header information, extended beyond the Dublin core and easily further extended as required); the headers may also contain processing instructions. <b>SiSU</b> markup is primarily an abstraction of document structure and document metadata to permit taking advantage of the basic strengths of existing alternative practical standard ways of representing documents [be that browser viewing, paper publication, sql search etc.] (html, epub, xml, odf, latex, pdf, sql)</p>
<p>* for output produces reasonably elegant output of established industry and institutionally accepted open standard formats.[3] takes advantage of the different strengths of various standard formats for representing documents, amongst the output formats currently supported are:</p>
<p>* <i>HTML</i> - both as a single scrollable text and a segmented document</p>
<p>* <i>XHTML</i></p>
<p>* <i>EPUB</i></p>
<p>* <i>XML</i> - both in sax and dom style xml structures for further development as required</p>
<p>* <i>ODT</i> - Open Document Format text, the iso standard for document storage</p>
<p>* <i>LaTeX</i> - used to generate pdf</p>
<p>* <i>PDF</i> (via <i>LaTeX</i> )</p>
<p>* <i>SQL</i> - population of an sql database ( <i>PostgreSQL</i> or <i>SQLite</i> ) , (at the same object level that is used to cite text within a document)</p>
<p>Also produces: concordance files; document content certificates (md5 or sha256 digests of headings, paragraphs, images etc.) and html manifests (and sitemaps of content). (b) takes advantage of the strengths implicit in these very different output types, (e.g. PDFs produced using typesetting of <i>LaTeX,</i> databases populated with documents at an individual object/paragraph level, making possible <i>granular search</i> (and related possibilities))</p>
<p>* ensuring content can be cited in a meaningful way regardless of selected output format. Online publishing (and publishing in multiple document formats) lacks a useful way of citing text internally within documents (important to academics generally and to lawyers) as page numbers are meaningless across browsers and formats. sisu seeks to provide a common way of pinpoint the text within a document, (which can be utilized for citation and by search engines). The outputs share a common numbering system that is meaningful (to man and machine) across all digital outputs whether paper, screen, or database oriented, (pdf, <i>HTML,</i> <i>EPUB,</i> xml, sqlite, postgresql) , this numbering system can be used to reference content.</p>
<p>* Granular search within documents. <i>SQL</i> databases are populated at an object level (roughly headings, paragraphs, verse, tables) and become searchable with that degree of granularity, the output information provides the object/paragraph numbers which are relevant across all generated outputs; it is also possible to look at just the matching paragraphs of the documents in the database; [output indexing also work well with search indexing tools like hyperestraier].</p>
<p>* long term maintainability of document collections in a world of changing formats, having a very sparsely marked-up source document base. there is a considerable degree of future-proofing, output representations are &quot;upgradeable&quot;, and new document formats may be added. e.g. addition of odf (open document text) module in 2006, epub in 2009 and in future html5 output sometime in future, without modification of existing prepared texts</p>
<p>* <i>SQL</i> search aside, documents are generated as required and static once generated.</p>
<p>* documents produced are static files, and may be batch processed, this needs to be done only once but may be repeated for various reasons as desired (updated content, addition of new output formats, updated technology document presentations/representations)</p>
<p>* document source ( <i>plaintext</i> utf-8) if shared on the net may be used as input and processed locally to produce the different document outputs</p>
<p>* document source may be bundled together (automatically) with associated documents (multiple language versions or master document with inclusions) and images and sent as a zip file called a sisupod, if shared on the net these too may be processed locally to produce the desired document outputs</p>
<p>* generated document outputs may automatically be posted to remote sites.</p>
<p>* for basic document generation, the only software dependency is <b>Ruby,</b> and a few standard Unix tools (this covers <i>plaintext,</i> <i>HTML,</i> <i>EPUB,</i> <i>XML,</i> <i>ODF,</i> <i>LaTeX</i> ) . To use a database you of course need that, and to convert the <i>LaTeX</i> generated to pdf, a latex processor like tetex or texlive.</p>
<p>* as a developers tool it is flexible and extensible</p>
<p>Syntax highlighting for <b>SiSU</b> markup is available for a number of text editors.</p>

<p><b>SiSU</b> is less about document layout than about finding a way with little markup to be able to construct an abstract representation of a document that makes it possible to produce multiple representations of it which may be rather different from each other and used for different purposes, whether layout and publishing, or search of content</p>
<p>i.e. to be able to take advantage from this minimal preparation starting point of some of the strengths of rather different established ways of representing documents for different purposes, whether for search (relational database, or indexed flat files generated for that purpose whether of complete documents, or say of files made up of objects), online viewing (e.g. html, xml, pdf) , or paper publication (e.g. pdf) ...</p>
<p>the solution arrived at is by extracting structural information about the document (about headings within the document) and by tracking objects (which are serialized and also given hash values) in the manner described. It makes possible representations that are quite different from those offered at present. For example objects could be saved individually and identified by their hashes, with an index of how the objects relate to each other to form a document.</p>
<dl> 
<dt><b>*1.</b></dt> 
<dd>square brackets  </dd> 
<dt><b>*2.</b></dt> 
<dd>square brackets  </dd> 
<dt><b>+1.</b></dt> 
<dd>square brackets  </dd> 
<dt><b>1.</b></dt> 
<dd>&lt;http://www.jus.uio.no/sisu/man/&gt;  </dd> 
<dt><b>2.</b></dt> 
<dd>&lt;http://www.jus.uio.no/sisu/man/sisu.1.html&gt;  </dd> 
<dt><b>3.</b></dt> 
<dd>From sometime after SiSU 0.58 it should be possible to describe SiSU markup using SiSU, which though not an original design goal is useful.  </dd> 
<dt><b>4.</b></dt> 
<dd>files should be prepared using UTF-8 character encoding  </dd> 
<dt><b>5.</b></dt> 
<dd>a footnote or endnote  </dd> 
<dt><b>6.</b></dt> 
<dd>self contained endnote marker &amp; endnote in one  </dd> 
<dt><b>*.</b></dt> 
<dd>unnumbered asterisk footnote/endnote, insert multiple asterisks if required  </dd> 
<dt><b>**.</b></dt> 
<dd>another unnumbered asterisk footnote/endnote  </dd> 
<dt><b>*3.</b></dt> 
<dd>editors notes, numbered asterisk footnote/endnote series  </dd> 
<dt><b>+2.</b></dt> 
<dd>editors notes, numbered plus symbol footnote/endnote series  </dd> 
<dt><b>7.</b></dt> 
<dd>&lt;http://www.sisudoc.org/&gt;  </dd> 
<dt><b>8.</b></dt> 
<dd>&lt;http://www.ruby-lang.org/en/&gt;  </dd> 
<dt><b>9.</b></dt> 
<dd>Table from the Wealth of Networks by Yochai Benkler &lt;http://www.jus.uio.no/sisu/the_wealth_of_networks.yochai_benkler&gt;  </dd> 
<dt><b>10.</b></dt> 
<dd>for which you may alternatively use the full form author: title: and year:  </dd> 
<dt><b>11.</b></dt> 
<dd>Quixote and Panza, Taming Windmills (1605), pp 1000 - 1001 also, Benkler, Wealth of Networks (2006), p 1  </dd> 
<dt><b>12.</b></dt> 
<dd>is not a regular file to be worked on, and thus less likely that people will have &quot;accidents&quot;, working on a .ssc file that is overwritten by subsequent processing. It may be however that when the resulting file is shared .ssc is an appropriate suffix to use.  </dd> 
<dt><b>13.</b></dt> 
<dd>SiSU has worked this way in the past, though this was dropped as it was thought the complexity outweighed the flexibility, however, the balance was rather fine and this behaviour could be reinstated.  </dd> 
<dt><b>14.</b></dt> 
<dd>&lt;http://www.postgresql.org/&gt; &lt;http://advocacy.postgresql.org/&gt; &lt;http://en.wikipedia.org/wiki/Postgresql&gt;  </dd> 
<dt><b>15.</b></dt> 
<dd>&lt;http://www.hwaci.com/sw/sqlite/&gt; &lt;http://en.wikipedia.org/wiki/Sqlite&gt;  </dd> 
<dt><b>16.</b></dt> 
<dd>&lt;http://search.sisudoc.org&gt;  </dd> 
<dt><b>17.</b></dt> 
<dd>(which could be extended further with current back-end). As regards scaling of the database, it is as scalable as the database (here Postgresql) and hardware allow.  </dd> 
<dt><b>18.</b></dt> 
<dd>of this feature when demonstrated to an IBM software innovations evaluator in 2004 he said to paraphrase: this could be of interest to us. We have large document management systems, you can search hundreds of thousands of documents and we can tell you which documents meet your search criteria, but there is no way we can tell you without opening each document where within each your matches are found.   </dd>
</dl> <h2>SEE ALSO</h2><p> sisu(1), <br/> sisu-epub(1), <br/> sisu-harvest(1), <br/> sisu-html(1), <br/> sisu-odf(1), <br/> sisu-pdf(1), <br/> sisu-pg(1), <br/> sisu-sqlite(1), <br/> sisu-txt(1). <br/> sisu_vim(7)</p> <h2>HOMEPAGE</h2><p> More information about SiSU can be found at &lt;http://www.sisudoc.org/&gt; or &lt;http://www.jus.uio.no/sisu/&gt;</p> <h2>SOURCE</h2><p> &lt;http://git.sisudoc.org/&gt;</p> <h2>AUTHOR</h2><p> SiSU is written by Ralph Amissah &lt;ralph@amissah.com&gt;</p>
