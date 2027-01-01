---
title: "docbook2texi(1)"
name: "docbook2texi"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docbook2texi/"
description: "jw, docbook2dvi, docbook2html, docbook2man, docbook2pdf, docbook2ps, docbook2rtf, docbook2tex, docbook2texi, docbook2txt – (Jade Wrapper) converts SGML files to other formats"
---

<p>jw, docbook2dvi, docbook2html, docbook2man, docbook2pdf, docbook2ps, docbook2rtf, docbook2tex, docbook2texi, docbook2txt – (Jade Wrapper) converts SGML files to other formats</p> <h2>SYNOPSIS</h2>
<p>jw [ -f frontend | --frontend frontend ] [ -b backend | --backend backend ] [ -c file | --cat file ] [ -n | --nostd ] [ -d file|default|none | --dsl file|default|none ] [ -l file | --dcl file ] [ -s path | --sgmlbase path ] [ -p program | --parser program ] [ -o directory | --output directory ] [ -V variable[=value] ] [ -u | --nochunks ] [ -i section | --include section ] [ -w type|list | --warning type|list ] [ -e type|list | --error type|list ] [ -h | --help ] [ -v | --version ] SGML-file</p><p>docbook2dvi SGML-file</p><p>docbook2html SGML-file</p><p>docbook2man SGML-file</p><p>docbook2pdf SGML-file</p><p>docbook2ps SGML-file</p><p>docbook2rtf SGML-file</p><p>docbook2tex SGML-file</p><p>docbook2texi SGML-file</p><p>docbook2txt SGML-file</p><h2>DESCRIPTION</h2>
<p>The <b>jw</b> shell script allows to convert a DocBook file (or some other SGML-based format) to other formats (including HTML, RTF, PS and PDF) with an easy-to-understand syntax. It hides most of Jade's or OpenJade complexity and adds comfortable features.</p>
<p>Other scripts like <b>docbook2html</b>, <b>docbook2rtf</b> or <b>docbook2ps</b> provide different ways of calling <b>jw</b> that might be easier to remember.</p>
<p>For the moment, jw does not handle XML, but only SGML.</p>
<p>This utility assumes that several other components are installed. The list includes:</p>
<dl> 
<dt>•</dt> 
<dd>the ISO character entities for SGML</dd> 
<dt>•</dt> 
<dd>James Clark's DSSSL engine, jade, or an equivalent parser like OpenJade</dd> 
<dt>•</dt> 
<dd>the DocBook DTD from the OASIS consortium</dd> 
<dt>•</dt> 
<dd>Norman Walsh's DocBook modular style sheets (or some other set of DSSSL style sheets)</dd> 
<dt>•</dt> 
<dd>Sebastian Rahtz's jadetex set of TeX macros for jade (for backends intended to &quot;printing&quot; formats like PDF, RTF or PostScript)</dd> 
<dt>•</dt> 
<dd>A perl interpreter (for backends that use perl)</dd> 
<dt>•</dt> 
<dd>SGMLSpm from CPAN (for backends that use sgmls)</dd> 
<dt>•</dt> 
<dd>Lynx HTML browser (for the <i>txt</i> backend)</dd>
</dl>
<p>The jw script is basically called like this:</p>

<pre>jw mydoc.sgml</pre>
<p>where <i>mydoc.sgml</i> is a SGML file.</p>
<p>The command line above uses default options: it converts from DocBook (the default frontend) to HTML (the default backend), does not put the result in a subdirectory (unless specified otherwise in the style sheets), etc.</p>
<p>In this example, the &quot;mydoc&quot; file name as well as the &quot;.sgml&quot; extension can be replaced by anything else. Current extensions for SGML DocBook files include &quot;.sgml&quot;, &quot;.sgm&quot;, &quot;.docbook&quot;, and &quot;.db&quot;. The processed file <i>mydoc.sgml</i> can be in any other directory than the current one.</p>
<p>Here we have chosen to generate HTML output. In fact we can use any of the backends stored in the <i>backends/</i> subdirectory of the DocBook-utils distribution directory (usually <i>/usr/share/docbook-utils</i>). Similarly, you can use any frontend defined in the <i>frontends/</i> subdirectory to convert from another input format.</p>
<p>This sample command creates one or many HTML files with arbitrary file names in the current directory. This default behavior can be changed through command line options and/or customization style sheets.</p> <h2>OPTIONS</h2>
<p>The following options apply to the conversion script:</p>
<dl> 
<dt><b> -f </b><i>frontend</i><b> | --frontend </b><i>frontend</i><b> </b></dt> 
<dd>Allows to specify another frontend than default <i>docbook</i>. The list of currently available frontends is:</dd>
</dl> <dl> 
<dt><b></b><i>docbook</i><b></b></dt> 
<dd>Converts docbook with Norman Walsh's style sheets. This frontend searches in the subdirectories of the base SGML directory for a file named <i>html/docbook.dsl</i> or <i>print/docbook.dsl</i> (depending on the backend's type: html or print).</dd>
</dl> <dl> 
<dt><b> -b </b><i>backend</i><b> | --backend </b><i>backend</i><b> </b></dt> 
<dd>Allows to specify another backend than default <i>HTML</i>. The list of currently available backends is:</dd>
</dl> <dl> 
<dt><b></b><i>dvi</i><b></b></dt> 
<dd>Converts to DVI (DeVice Independant files) by calling <b>Jade</b> or <b>OpenJade</b>.</dd> 
<dt><b></b><i>html</i><b></b></dt> 
<dd>Converts to HTML (HyperText Markup Language) by calling <b>Jade</b> or <b>OpenJade</b>.</dd> 
<dt><b></b><i>man</i><b></b></dt> 
<dd>Converts a refentry to a Unix manual page by calling docbook2man. Does not work with other SGML document types than DocBook.</dd> 
<dt><b></b><i>pdf</i><b></b></dt> 
<dd>Converts to PDF (Portable Document Format) by calling <b>Jade</b> or <b>OpenJade</b>.</dd> 
<dt><b></b><i>ps</i><b></b></dt> 
<dd>Converts to PostScript by calling <b>Jade</b> or <b>OpenJade</b>.</dd> 
<dt><b></b><i>rtf</i><b></b></dt> 
<dd>Converts to RTF (Rich Text Format) by calling <b>Jade</b> or <b>OpenJade</b>. The resulting file can then be inported into <b>MS Word</b> or one of its Linux replacement programs.</dd> 
<dt><b></b><i>tex</i><b></b></dt> 
<dd>Converts to TeX by calling <b>Jade</b> or <b>OpenJade</b>.</dd> 
<dt><b></b><i>texi</i><b></b></dt> 
<dd>Converts to GNU TeXinfo pages by calling docbook2texi. Does not work with other SGML document types than DocBook.</dd> 
<dt><b></b><i>txt</i><b></b></dt> 
<dd>Converts to a bare text file by calling <b>Jade</b> or <b>OpenJade</b>, then <b>Lynx</b>.</dd>
</dl> <dl> 
<dt><b> -c </b><i>file</i><b> | --cat </b><i>file</i><b> </b></dt> 
<dd>Allows to use an extra SGML Open Catalog that will list other files like customization style sheets, adaptations to the DocBook Document Type Definition, special character entities, etc. This catalog is added to the list of catalogs determined by the script (see option <b>--nostd</b> below)</dd> 
<dt><b> -n | --nostd </b></dt> 
<dd>Do not use the standard SGML Open Catalogs. Normally, the standard catalogs list is determined like this:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>if the centralized catalog exists, then use it. The centralized catalog is a list of all catalogs that might be necessary that usually resides in <i>/etc/sgml</i>. Its name is provided by the frontend, for example the <i>docbook</i> frontend returns <i>/etc/sgml/sgml-docbook.cat</i>.</dd> 
<dt>•</dt> 
<dd>Otherwise, take all the files named <i>catalog</i> from the subdirectories of the SGML base directory (usually <i>/usr/share/sgml</i>).</dd>
</dl><p>This option is useful in conjunction with the <b>--cat</b> option to use only the catalogs that are specified on the command line.</p><dl> 
<dt><b> -d </b><i>file</i><b>|default|none | --dsl </b><i>file</i><b>|default|none </b></dt> 
<dd>Allows to use a customized style sheet instead of the default one. <p>A &quot;target&quot; starting with a hash mark &quot;#&quot; can be appended to the file name. As a result, only the corresponding part of the style sheet is executed (the &quot;style specification&quot; whose &quot;identificator&quot; is equal to the target's name). A common use of this mechanism is to define &quot;#html&quot; and &quot;#print&quot; targets to trigger the corresponding part of a replacement style sheet which is common for both HTML and printout conversion.</p> <p>By replacing the file name with &quot;default&quot;, the default style sheet provided with the frontend is used. For example, the <i>docbook</i> frontend returns <i>./docbook.dsl#html</i> (or <i>./docbook.dsl#print</i>) in the SGML base directory.</p> <p>By replacing the file name with &quot;none&quot;, no replacement style sheet is used, not even the default style sheet. The style sheet which is used is also determined by the frontend. For example, the <i>docbook</i> frontend returns Norman Walsh's <i>html/docbook.dsl</i> (or <i>print/docbook.dsl</i>) found somewhere below the SGML base directory.</p> <p>If no --dsl option is specified, then &quot;--dsl default&quot; is used.</p> </dd> 
<dt><b> -l </b><i>file</i><b> | --dcl </b><i>file</i><b> </b></dt> 
<dd>Allows to use a customized SGML declaration instead of the default one. The file name of the default SGML declaration is not set for SGML files, and is set to <i>xml.dcl</i> in the SGML base directory for XML files.</dd> 
<dt><b> -s </b><i>path</i><b> | --sgmlbase </b><i>path</i><b> </b></dt> 
<dd>Allows to use another location for the SGML base directory. This is the directory below which all SGML DTDs, style sheets, entities, etc are installed. The default value is <i>/usr/share/sgml</i>.</dd> 
<dt><b> -p </b><i>program</i><b> | --parser </b><i>program</i><b> </b></dt> 
<dd>Specify the parser to use (<b>Jade</b> or <b>OpenJade</b>) if several are installed. If this option is not specified, the script first tries to use Jade, then it tries <b>OpenJade</b>.</dd> 
<dt><b> -o </b><i>directory</i><b> | --output </b><i>directory</i><b> </b></dt> 
<dd>Set output directory where all the resulting files will be stored. If the style sheets define a subdirectory where to store the resulting files too, the subdirectory defined by the style sheets will be placed below the subdirectory defined by this option.</dd> 
<dt><b> -V </b><i>variable</i><b>=[</b><i>value</i><b>] </b></dt> 
<dd>Set a variable (to a value, if one is specified).</dd> 
<dt><b> -u | --nochunks </b></dt> 
<dd>Output only one big file. This option is useful only when generating HTML, because the output can be split into several files. This option overrides the setting that may be done in the style sheets.</dd> 
<dt><b> -i </b><i>section</i><b> | --include </b><i>section</i><b> </b></dt> 
<dd>Declare a SGML marked section as &quot;include&quot;. A SGML marked section is a kind of conditional part of a document. If it is declared &quot;ignore&quot;, it will be left ignored, otherwise it will be processed. An example of such a marked section would be:</dd>
</dl>

<pre>            &lt;DOCTYPE mydoc [
              &lt;!ENTITY % confidential &quot;ignore&quot;&gt;
            ]&gt;
            &lt;mydoc&gt;
              ...
              &lt;![ %confidential [ Some confidential text... ]]&gt;
              ...
            &lt;/mydoc&gt;
            </pre>
<dl> 
<dt><b> -w </b><i>type</i><b>|list | --warning </b><i>type</i><b>|list </b></dt> 
<dd>Enables or disables the display of given types of warnings. Several -w options might be entered on the command line. Warning types that start with &quot;no-&quot; disable the corresponding warnings, the other types enable them. <p>If the warning type is replaced with &quot;list&quot;, then a list of allowed warning types is displayed.</p> </dd> 
<dt><b> -e </b><i>type</i><b>|list | --error </b><i>type</i><b>|list </b></dt> 
<dd>Disables given types of errors. Several -e options might be entered on the command line. All error types start with &quot;no-&quot;. <p>If the error type is replaced with &quot;list&quot;, then a list of allowed error types is displayed.</p> </dd> 
<dt><b> -h | --help </b></dt> 
<dd>Print a short help message and exit</dd> 
<dt><b> -v | --version </b></dt> 
<dd>Print the version identifier and exit</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b></b><i>/etc/sgml/sgml-docbook.cat</i><b></b></dt> 
<dd>Centralized SGML open catalog. This file name might vary if another frontend than <i>docbook</i> is used.</dd> 
<dt><b></b><i>/usr/share/docbook-utils/backends</i><b></b></dt> 
<dd>The various backends</dd> 
<dt><b></b><i>/usr/share/docbook-utils/frontends</i><b></b></dt> 
<dd>The various frontends</dd> 
<dt><b></b><i>/usr/share/perl5/sgmlspl-specs</i><b></b></dt> 
<dd>The various helper scripts like docbook2man or docbook2texi</dd>
</dl> <h2>AUTHORS</h2>
<p>Eric Bischoff (jw shell script and a few backends), Jochem Huhmann (the <i>man</i> and <i>texi</i> backends)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docbook2man-spec-pl/">docbook2man-spec.pl</a></b>(1), <b><a href="/docs/linux/man/1-docbook2texi-spec-pl/">docbook2texi-spec.pl</a></b>(1), <b><a href="/docs/linux/man/8-install-catalog/">install-catalog</a></b>(8), <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a></b>(1), docbook-utils homepage &lt;URL:http://sources.redhat.com/docbook-tools/&gt;.</p>
