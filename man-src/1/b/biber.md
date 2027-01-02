---
title: "biber(1)"
name: "biber"
section: "1"
letter: "b"
url: "/docs/linux/man/1-biber/"
description: "\"biber\" – A bibtex replacement for users of biblatex"
---

<p>&quot;biber&quot; – A bibtex replacement for users of biblatex</p> <h2>SYNOPSIS</h2>
<pre><code>  biber [options] file[.bcf]
  biber [options] --tool &lt;datasource&gt;
  Creates "file.bbl" using control file "file.bcf" (".bcf" extension is
  optional). Normally use with biblatex requires no options as they are
  all set in biblatex and passed via the ".bcf" file
  In "tool" mode (see B&lt;--tool&gt; option), takes a datasource (defaults to
  "bibtex" datasource) and outputs a copy of the datasource with any command-line
  or config file options applied.
  Please run "biber --help" for option details</code></pre><h2>DESCRIPTION</h2>
<p>&quot;biber&quot; provides a replacement of the bibtex processor for users of biblatex.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--annotation-marker=[marker]</b></dt> 
<dd>Sets the suffix which can be appended to a BibTeX data source field name to indicate that the value of the field is a data annotation. The default is &quot;+an&quot;.</dd> 
<dt><b>--cache</b></dt> 
<dd>If running as a PAR::Packer binary, show the cache location and exit.</dd> 
<dt><b>--clrmacros</b></dt> 
<dd>Clears any BibTeX macros (@STRING) between BibLaTeX refsections. This prevents BibTeX warnings about macro redefinitions if you are using the same datasource several times for different refsections.</dd> 
<dt><b>--collate-options|-c [options]</b></dt> 
<dd>Options to pass to the &quot;Unicode::Collate&quot; object used for sorting (default is &quot;--collate-options level=4 --collate-options variable='non-ignorable'&quot;). See &quot;perldoc Unicode::Collate&quot; for details.</dd> 
<dt><b>--configfile|-g [file]</b></dt> 
<dd>Use <i>file</i> as the configuration file for &quot;biber&quot; instead of looking in the default locations which are, in order: <p>* &quot;biber.conf&quot; or &quot;.biber.conf&quot; in the current directory</p> <p>* &quot;$HOME/.biber.conf&quot;</p> <p>* &quot;$ENV{XDG_CONFIG_HOME}/biber/biber.conf&quot;</p> <p>* &quot;$HOME/.config/biber/biber.conf&quot;</p> <p>* &quot;$HOME/Library/biber/biber.conf&quot; (Mac OSX only)</p> <p>* &quot;$ENV{APPDATA}/biber.conf&quot; (Windows only)</p> <p>* The output of &quot;kpsewhich biber.conf&quot; (if available on the system).</p> <p>In tool mode, (<b>--tool</b>) the <i>biber-tool.conf</i> installed with Biber is always used to set default options if a user-defined config file is not specified. Use the <b>--tool-config</b> option to view the location of the default tool mode config file which may be useful as a source for writing your own.</p> </dd> 
<dt><b>--convert-control</b></dt> 
<dd>Converts the <i>.bcf</i> control file into html using an XSLT transform. Can be useful for debugging. File is named by appending &quot;.html&quot; to <i>.bcf</i> file.</dd> 
<dt><b>--decodecharsset=[recode set name]</b></dt> 
<dd>The set of characters included in the conversion routine when decoding LaTeX macros into UTF-8 (which happens when <b>--bblencoding|-E</b> is set to UTF-8). Set to &quot;full&quot; to try harder with a much larger set or &quot;base&quot; to use a smaller basic set. Default is &quot;base&quot;. You may want to try &quot;full&quot; if you have less common UTF-8 characters in your data source. The recode sets are defined in the reencoding data file which can be customised. See the <b>--recodedata</b> option and the PDF manual. The virtual set name &quot;null&quot; may be specified which effectively turns off macro decoding.</dd> 
<dt><b>--debug|-D</b></dt> 
<dd>Turn on debugging for &quot;biber&quot;.</dd> 
<dt><b>--dieondatamodel</b></dt> 
<dd>Exit immediately with error if using &quot;--validate-datamodel&quot; and a datamodel validation error is found. Default is to warn and continue.</dd> 
<dt><b>--dot-include=section,field,xdata,crossref,xref,related</b></dt> 
<dd>Specifies the element to include in GraphViz DOT output format if the output format is 'dot'. You can also choose to display crossref, xref, xdata and/or related entry connections. The default if not specified is &quot;--dot-include=section,xdata,crossref,xref&quot;.</dd> 
<dt><b>--fixinits</b></dt> 
<dd>Try to fix broken multiple initials when they have no space between them in BibTeX data sources. That is, &quot;A.B. Clarke&quot; becomes &quot;A. B. Clarke&quot; before name parsing. This can slightly mess up things like &quot;{U.K. Government}&quot; and other esoteric cases.</dd> 
<dt><b>--help|-h</b></dt> 
<dd>Show this help message.</dd> 
<dt><b>--input-directory [directory]</b></dt> 
<dd><i>.bcf</i> and data files will be looked for first in the <i>directory</i>. See the biber PDF documentation for the other possibilities and how this interacts with the &quot;--output-directory&quot; option.</dd> 
<dt><b>--input-encoding|-e [encoding]</b></dt> 
<dd>Specify the encoding of the data source file(s). Default is &quot;UTF-8&quot; Normally it's not necessary to set this as it's passed via the .bcf file from biblatex's &quot;bibencoding&quot; option. See &quot;perldoc Encode::Supported&quot; for a list of supported encodings. The legacy option <b>--bibencoding</b> is supported as an alias.</dd> 
<dt><b>--input-format=bibtex|biblatexml</b></dt> 
<dd>Biber input format. This option only means something in tool mode (see <b>tool</b> option) since normally the input format of a data source is specified in the <i>.bcf</i> file and therefore from the <b>\addbibresouce</b> macro in BibLaTeX. The default value when in tool mode is 'bibtex'</dd> 
<dt><b>--isbn10</b></dt> 
<dd>Force all ISBNs to 10-digit versions on output. This will convert the ISBN internally to an ISBN object which will not have hyphens on output. If you use this option and want an ISBN with hyphens in the correct place on output, use the <b>--isbn-normalise</b> option.</dd> 
<dt><b>--isbn13</b></dt> 
<dd>Force all ISBNs to 13-digit versions on output. This will convert the ISBN internally to an ISBN object which will not have hyphens on output. If you use this option and want an ISBN with hyphens in the correct place on output, use the <b>--isbn-normalise</b> option.</dd> 
<dt><b>--isbn-normalise</b></dt> 
<dd>Normalise ISBNs with hyphens in the correct places on output.</dd> 
<dt><b>--logfile [file]</b></dt> 
<dd>Use <i>file.blg</i> as the name of the logfile.</dd> 
<dt><b>--listsep=[sep]</b></dt> 
<dd>Use <i>sep</i> as the separator for BibTeX data source list fields. Defaults to BibTeX's usual 'and'.</dd> 
<dt><b>--mincrossrefs|-m [number]</b></dt> 
<dd>Set threshold for crossrefs.</dd> 
<dt><b>--named-annotation-marker=[marker]</b></dt> 
<dd>Sets the separator between the &quot;--annotation-marker&quot; and the name of a named annotation. The default is &quot;:&quot;.</dd> 
<dt><b>--namesep=[sep]</b></dt> 
<dd>Use <i>sep</i> as the separator for BibTeX data source name fields. Defaults to BibTeX's usual 'and'.</dd> 
<dt><b>--no-bblxml-schema</b></dt> 
<dd>When writing bblxml output, don't generate an RNG XML schema from the data model.</dd> 
<dt><b>--no-bltxml-schema</b></dt> 
<dd>When reading or writing biblatexml data sources, don't generate an RNG XML schema from the data model.</dd> 
<dt><b>--noconf</b></dt> 
<dd>Don't look for a configfile.</dd> 
<dt><b>--no-default-datamodel</b></dt> 
<dd>Do not load the default datamodel coming from either the <i>.bcf</i> or, when in tool mode, from the default tool mode config file. Use of this option implies that you will provide a complete datamodel in a config file. This option is useful when you wish to make major modifications to the datamodel because the simple add/modify operations to the default datamodel via a user config file are not enough. For example, to remove things from the default datamodel, you would use this option and supply a complete, reduced datamodel in the user config file.</dd> 
<dt><b>--nodieonerror</b></dt> 
<dd>Don't exit on errors, just log and continue as far as possible. This can be useful if the error is something from, for example, the underlying BibTeX parsing C library which can complain about parsing errors which can be ignored.</dd> 
<dt><b>--glob-datasources</b></dt> 
<dd>By default, glob (expand according to pattern) any data source filenames. Allows data sources to be specified like <b>*.bib</b> to load all <b>.bib</b> files in a directory. Can be overridden on a per-dataource basis with the <b>glob</b> option to <b>\addbibresource</b> in biblatex.</dd> 
<dt><b>--nolog</b></dt> 
<dd>Do not write any logfile.</dd> 
<dt><b>--noskipduplicates</b></dt> 
<dd>Don't skip duplicate bibliography keys if found. The detection of duplicate keys is done across all data sources. Sometimes you might need duplicates when using several data sources across several refsections in which case you might need to use this option.</dd> 
<dt><b>--nostdmacros</b></dt> 
<dd>Don't automatically define any standard macros like month abbreviations. If you also define these yourself, this option can be used to suppress macro redefinition warnings.</dd> 
<dt><b>--noremove-tmp-dir</b></dt> 
<dd>Do not remove the temporary directory used for various intermediate files and data before exit (default is false). Name of the directory can be obtained with the <b>--show-tmp-dir</b> option.</dd> 
<dt><b>--noxname</b></dt> 
<dd>Disable extended name processing in bibtex data sources. Can be useful if you don't use this and it causes problems due to auto-detection of extended name format.</dd> 
<dt><b>--onlylog</b></dt> 
<dd>Do not write any message to screen.</dd> 
<dt><b>--others-string=[string]</b></dt> 
<dd>Use <i>string</i> as the final name in a name field which implies &quot;et al&quot;. Defaults to BibTeX's usual 'others'.</dd> 
<dt><b>--output-align</b></dt> 
<dd>Align field values in neat columns in output. Effect depends on the output format. Default is false. The legacy option <b>--tool-align</b> is supported as an alias.</dd> 
<dt><b>--output-all-macrodefs</b></dt> 
<dd>When outputting bibtex format, whether to output all found macro (@STRING entries) definitions rather than just definitions for macros which are actually used in the output entries. Default is false.</dd> 
<dt><b>--output-annotation-marker=[marker]</b></dt> 
<dd>As <b>--annotation-marker</b> but for tool mode bibtex output. The default is &quot;+an&quot;.</dd> 
<dt><b>--output-named-annotation-marker=[marker]</b></dt> 
<dd>As <b>--named-annotation-marker</b> but for tool mode bibtex output. The default is &quot;:&quot;.</dd> 
<dt><b>--output-directory [directory]</b></dt> 
<dd>Output files (including log files) are output to <i>directory</i> instead of the current directory. Input files are also looked for in <i>directory</i> before current directory unless &quot;--input-directory&quot; is also specified in which case input files are only looked for in the directory specified by &quot;--input-directory&quot;.</dd> 
<dt><b>--output-encoding|-E [encoding]</b></dt> 
<dd>Specify the encoding of the output &quot;.bbl&quot; file. Default is &quot;UTF-8&quot;. Normally it's not necessary to set this as it's passed via the .bcf file from biblatex's &quot;texencoding&quot; option. See &quot;perldoc Encode::Supported&quot; for a list of supported encodings. The legacy option <b>--bblencoding</b> is supported as an alias.</dd> 
<dt><b>--output-fieldcase=upper|lower|title</b></dt> 
<dd>Case for field names output. Effect depends on the output format. Defaults to 'upper'. The legacy option <b>--tool-fieldcase</b> is supported as an alias.</dd> 
<dt><b>--output-field-order=[field1, ... fieldn]</b></dt> 
<dd>When outputting bibtex format data in tool mode, this option allows the customisation of the order of fields within entries. The value is a comma-separated string of field names or classes of fields. Fields not mentioned in the list are output in sorted name order after the explicitly specified fields. The classes of fields are: <p>'names' - All name list fields 'lists' - All non-name list fields 'dates' - All date fields</p> <p>By default, its value is 'options,abstract,names,lists,dates'.</p> </dd> 
<dt><b>--output-field-replace=[field1:replacefield1, ... fieldn:replacefieldn]</b></dt> 
<dd>When outputting bibtex format output &quot;replacefieldn&quot; instead of &quot;fieldn&quot;. This can be used to output legacy formats which undo the default driver source map e.g <b>--output-field-replace=location:address,journaltitle:journal</b>. See <b>--output-legacy-dates</b> if legacy (YEAR/MONTH) date fields are required in bibtex format output.</dd> 
<dt><b>--output-file|-O [file]</b></dt> 
<dd>Output to <i>file</i> instead of <i>basename.bbl</i> <i>file</i> is relative to <b>--output-directory</b>, if set (absolute paths in this case are stripped to filename only). <i>file</i> can be absolute if <b>--output-directory</b> is not set. <i>file</i> can be '-' to output directly to STDOUT. The legacy option <b>--outfile</b> is supported as an alias.</dd> 
<dt><b>--output-format=dot|bibtex|biblatexml|bbl|bblxml|bibjson</b></dt> 
<dd>Biber output format. Default if not specified is of course, <i>bbl</i>. Use <i>dot</i> to output a GraphViz DOT file instead of <i>.bbl</i>. This is a directed graph of the bibliography data showing entries and, as requested, sections and fields. You must process this file with &quot;dot&quot;, e.g. &quot;dot -Tsvg test.dot -o test.svg&quot; to render the graph. See the <b>--dot-include</b> option to select what is included in the DOT output. <i>bblxml</i> is an XML version of the <i>bbl</i> format which you could transform using XSLT. By default, when outputting <i>bblxml</i>, a RelaxNG XML schema is generated from the active data model and saved with a <i>rng</i> extension along with the output file name (unless the <b>--no-bblxml-schema</b> option is specified). You may validate the <i>bblxml</i> using the schema with the <b>--validate-bblxml</b> option. The legacy option <b>--outformat</b> is supported as an alias.</dd> 
<dt><b>--output-indent=[num][t]</b></dt> 
<dd>Indentation for body of entries in output. Effect depends on the output format. Defaults to 2. The &quot;num&quot; can be followed by 't' to specify tabs instead of spaces. The legacy option <b>--tool-indent</b> is supported as an alias.</dd> 
<dt><b>--output-legacy-dates</b></dt> 
<dd>When outputting bibtex format, output YEAR/MONTH fields instead of DATE. This is not possible if the input is not convertible to legacy format, meaning that any date to be output with legacy fields can only have a YEAR part and perhaps a MONTH part. If a DAY or ENDYEAR part are found, the date is not convertible and the legacy output format will be skipped. Default is false.</dd> 
<dt><b>--output-listsep=[sep]</b></dt> 
<dd>As <b>--listsep</b> but for tool mode bibtex output. Defaults to BibTeX's usual 'and'.</dd> 
<dt><b>--output-namesep=[sep]</b></dt> 
<dd>As <b>--namesep</b> but for tool mode bibtex output. Defaults to BibTeX's usual 'and'.</dd> 
<dt><b>--output-no-macrodefs</b></dt> 
<dd>When outputting BibTeX format, don't output macro definitions (@STRING entries). You might not want to output macro definitions if you keep them in a separate file.</dd> 
<dt><b>--output-resolve</b></dt> 
<dd>Convenience option to set all of the <b>--output-resolve-*</b> options to 'true'. The legacy option <b>--tool-resolve</b> is supported as an alias.</dd> 
<dt><b>--output-resolve-xdata</b></dt> 
<dd>Whether to resolve XDATA inheritance in tool mode or when <b>--output-format=bibtex</b> in non tool mode. Defaults to 'false'.</dd> 
<dt><b>--output-resolve-crossrefs</b></dt> 
<dd>Whether to resolve CROSSREF/XREF inheritance in tool mode or when <b>--output-format=bibtex</b> in non tool mode. Defaults to 'false'.</dd> 
<dt><b>--output-resolve-sets</b></dt> 
<dd>Whether to resolve data sets in tool mode or when <b>--output-format=bibtex</b> in non tool mode. Defaults to 'false'.</dd> 
<dt><b>--output-safechars</b></dt> 
<dd>Try to convert UTF-8 chars into LaTeX macros when writing the output. This can prevent unknown char errors when using PDFLaTeX and inputenc as this doesn't understand all of UTF-8. Note, it is better to switch to XeTeX or LuaTeX to avoid this situation. By default uses the --output-safecharsset &quot;base&quot; set of characters. The legacy option <b>--bblsafechars</b> is supported as an alias.</dd> 
<dt><b>--output-safecharsset=[recode set name]</b></dt> 
<dd>The set of characters included in the conversion routine for <b>--output-safechars</b>. Set to &quot;full&quot; to try harder with a much larger set or &quot;base&quot; to use a basic set. Default is &quot;base&quot; which is fine for most use cases. You may need to load more macro packages to deal with the results of &quot;full&quot; (Dings, Greek characters, special symbols etc.). The recode sets are defined in the reencoding data file which can be customised. See the <b>--recodedata</b> option and the PDF manual. The legacy option <b>--bblsafecharsset</b> is supported as an alias. The virtual set name &quot;null&quot; may be specified which effectively turns off macro encoding.</dd> 
<dt><b>--output-xdatamarker=[marker]</b></dt> 
<dd>As <b>--xdatamarker</b> but for tool mode output. Default is 'xdata'.</dd> 
<dt><b>--output-xdatasep=[sep]</b></dt> 
<dd>As <b>--xdatasep</b> but for tool mode output. Default is '-'.</dd> 
<dt><b>--output-xname</b></dt> 
<dd>When output is a .bib BibTeX file in tool mode, whether to output names in the eXtended BibTeX name field format.</dd> 
<dt><b>--output-xnamesep=[sep]</b></dt> 
<dd>As <b>--xnamesep</b> but for tool mode bibtex output. Default is '='.</dd> 
<dt><b>--quiet|-q</b></dt> 
<dd>Log only errors. If this option is used more than once, don't even log errors.</dd> 
<dt><b>--recodedata=[file]</b></dt> 
<dd>The data file to use for the reencoding between UTF-8 and LaTeX macros. It defines the sets specified with the <b>--output-safecharsset</b> and <b>--decodecharsset</b> options. It defaults to <i>recode_data.xml</i> in the same directory as Biber's <i>Recode.pm</i> module. See the PDF documentation for the format of this file. If this option is used, then <i>file</i> should be somewhere &quot;kpsewhich&quot; can find it.</dd> 
<dt><b>--show-tmp-dir</b></dt> 
<dd>Prints the location of the temporary directory used for various intermediate files and data. Only useful if <b>--noremove-tmp-dir</b> is set to true.</dd> 
<dt><b>--sortdebug</b></dt> 
<dd>Add comments to output with sorting keys. Useful for debugging.</dd> 
<dt><b>--sortcase=true|false</b></dt> 
<dd>Case-sensitive sorting (default is true).</dd> 
<dt><b>--sortlocale|-l [locale]</b></dt> 
<dd>Set the locale to be used for sorting. The locale is used to add CLDR tailoring to the sort (if available for the locale).</dd> 
<dt><b>--sortupper=true|false</b></dt> 
<dd>Whether to sort uppercase before lowercase when sorting (default is true).</dd> 
<dt><b>--ssl-nointernalca</b></dt> 
<dd>Don't try to use the default Mozilla CA certificates when using HTTPS to fetch remote data. This assumes that the user will set one of the perl LWP::UserAgent module environment variables to find the CA certs.</dd> 
<dt><b>--ssl-noverify-host</b></dt> 
<dd>Turn off host verification when using HTTPS to fetch remote data sources. You may need this if the SSL certificate is self-signed, for example.</dd> 
<dt><b>--strip-comments</b></dt> 
<dd>In tool mode, strip all comments from the output file.</dd> 
<dt><b>--tool</b></dt> 
<dd>Run in tool mode. This mode is datasource centric rather than document centric. biber reads a datasource (and a config file if specified), applies the command-line and config file options to the datasource and writes a new datasource. Essentially, this allows you to change your data sources using biber's transformation options (such as source mapping, sorting etc.)</dd> 
<dt><b>--tool-config</b></dt> 
<dd>Show the location of the default tool mode config file and exit. Useful when you need to copy this file and customise it.</dd> 
<dt><b>--tool-noremove-missing-dependants</b></dt> 
<dd>Use this option in tool mode if you don't want to remove &quot;XREF&quot;, &quot;CROSSREF&quot; and &quot;XDATA&quot; fields from the output which point to a missing entry. Useful if you have split datafiles where the e.g. &quot;CROSSREF&quot;s are in another file that you are not including in the tool mode run.</dd> 
<dt><b>--trace|-T</b></dt> 
<dd>Turn on tracing. Also turns on <b>--debug|-D</b> and additionally provides a lot of low-level tracing information in the log.</dd> 
<dt><b>-u</b></dt> 
<dd>Alias for <b>--input-encoding=UTF-8</b></dd> 
<dt><b>-U</b></dt> 
<dd>Alias for <b>--output-encoding=UTF-8</b></dd> 
<dt><b>--validate-bblxml</b></dt> 
<dd>Schema validate bblXML output against a schema auto-generated from the BibLaTeX datamodel. The schema will be auto-generated with the name of the <i>.bbl</i> file with a <i>.rng</i> extension. The generated schema can be kept and used with standard XML editors to validate the output during XSL development.</dd> 
<dt><b>--validate-bltxml</b></dt> 
<dd>Schema validate BibLaTeXML datasources against a schema auto-generated from the BibLaTeX datamodel. The schema will be auto-generated with the name of the <i>.bcf</i> file with a <i>.rng</i> extension. The generated schema can be kept and used with standard XML editors to validate the datasource during datasource development. The schema validation does not validate all semantic aspects of the datamodel (i.e. the data model constraints)---for this use the &quot;--validate-datamodel&quot; option.</dd> 
<dt><b>--validate-config</b></dt> 
<dd>Schema validate the biber config file.</dd> 
<dt><b>--validate-control</b></dt> 
<dd>Schema validate the <i>.bcf</i> biblatex control file.</dd> 
<dt><b>--validate-datamodel|-V</b></dt> 
<dd>Validate the data against a data model. By default, the data model used is the one in the <i>.bcf</i> file (normal mode) or in the default config file whose path can be shown with the &quot;--tool-config&quot; option (tool mode). Use &quot;--no-default-datamodel&quot; to ignore the default data model completely if you are using a complete data model via your own config file (with &quot;--configfile&quot;).</dd> 
<dt><b>--version|-v</b></dt> 
<dd>Display version number.</dd> 
<dt><b>--winunicode|-W</b></dt> 
<dd>In Windows 10 1803+, turning on the 'Use Unicode UTF8 for worldwide language support' option makes Windows use UTF-8 instead of UTF-16 for many system APIs. If that option is enabled, use this option to turn off biber's UTF-16 filename support on Windows. This will result in much improved handling of Unicode filenames.</dd> 
<dt><b>--wraplines|-w=[column]</b></dt> 
<dd>Wrap lines in the <i>.bbl</i> file (or output <i>.bib</i> file in tool mode) at column <i>column</i> (default 80).</dd> 
<dt><b>--xdatamarker=[marker]</b></dt> 
<dd>Use <i>marker</i> as the string before &quot;--xdatasep&quot; which introduces an XDATA reference in BibTeX format data sources. Not used in BibLaTeXML data sources as it has a dedicated XML attribute &quot;xdata&quot;' for this. Default is 'xdata'.</dd> 
<dt><b>--xdatasep=[sep]</b></dt> 
<dd>Use <i>sep</i> as the separator between XDATA sub-entry parts in the eXtended name format. See biber docs. Default is '-'.</dd> 
<dt><b>--xnamesep=[sep]</b></dt> 
<dd>Use <i>sep</i> as the separator between namepart names and the namepart values in the eXtended name format. Also applies to XDATA references as the separator between &quot;--xdatamarker&quot; and the XDATA reference. See biber docs. Default is '='.</dd> 
<dt><b>--xsvsep=[sep]</b></dt> 
<dd>Use <i>sep</i> as the separator for fields of format type &quot;xsv&quot; in the data model. A Perl regexp can be specified. Defaults to a single comma surround by optional whitespace (\s*,\s*).</dd>
</dl> <h2>AUTHOR</h2>
<p>Philip Kime, &quot;Philip at kime.org.uk&quot;</p> <h2>BUGS &amp; DOCUMENTATION</h2>
<p>To see the full documentation, run <b>texdoc biber</b> or get the <i>biber.pdf</i> manual from SourceForge.</p>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 François Charette and Philip Kime, all rights reserved. Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
