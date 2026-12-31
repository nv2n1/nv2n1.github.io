---

title: "ssconvert(1)"
name: "ssconvert"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssconvert/"
description: "ssconvert – a command line spreadsheet format converter"
---

<p>ssconvert – a command line spreadsheet format converter</p>
 <h2>SYNOPSIS</h2>
<p>ssconvert [OPTIONS] infile outfile</p><p>ssconvert [OPTIONS] --merge-to outfile infile1 infile2 ...</p><h2>DESCRIPTION</h2>
<p><b>ssconvert</b> is a command line utility to convert spreadsheet files between various spreadsheet file formats. It is a companion utility to <b>Gnumeric</b>, the powerful spreadsheet program created by the GNOME project.</p>
<p><b>ssconvert</b> accepts either file names or URIs as <i>infile</i> <i>outfile</i>. The special URIs <i>fd://0</i> and <i>fd://1</i> can be used for standard input and standard output respectively.</p>
 <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with single letter options starting with a single dash (`-') and longer options starting with two dashes (`--').</p>
 <h3>Main options</h3>
<dl> 
<dt><b>--recalc</b></dt> 
<dd>Recalculate all cells before writing the result.</dd> 
<dt><b>--set <i>CELL=CONTENTS</i></b></dt> 
<dd>Set the value of <i>CELL</i> to <i>CONTENTS</i>. To put an expression in a cell, add an extra =, for example --set &quot;A11==A10+1&quot;. This option may be repeated as many times as needed. The workbook will be recalculated after all cells have been set, provided that the workbook is set for automatic recalculation. If not, recalculation can be forced with --recalc.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be slightly more verbose about what is going on.</dd> 
<dt><b>--list-exporters</b></dt> 
<dd>List the available exporters (file formats that can be written).</dd> 
<dt><b>-T, --export-type=<i>ID</i></b></dt> 
<dd>Specify which exporter to use; see below for a list. This is only necessary when the right format does not follow from the output file name. The list of available export formats can be generated using the --list-exporters option. However, when image export is requested using the --export-graphs option, the list of image formats should be consulted instead. That list can be generated using the --list-image-formats option.</dd> 
<dt><b>-O, --export-options=<i>optionsstring</i></b></dt> 
<dd>Specify parameters for the chosen exporter. <i>optionsstring</i> is a list of <i>parameter</i>=<i>value</i> pairs, separated by spaces. The parameter names and values allowed are specific to the exporter and are documented below. Multiple parameters can be specified</dd> 
<dt><b>--export-graphs</b></dt> 
<dd>Export the graphs (or charts) inside the input spreadsheet to numbered image files (SVG by default). The list of available image formats can be printed with --list-image-formats</dd> 
<dt><b>--list-importers</b></dt> 
<dd>List the available importers (file formats that can be read). <b>-I, --import-type=<i>ID</i></b> Specify which importer to use; see below for a list. This is only necessary when the right format does not follow from the input file name.</dd> 
<dt><b>--list-image-formats</b></dt> 
<dd>List the available image formats for graph export</dd> 
<dt><b>-E, --import-encoding=<i>STRING</i></b></dt> 
<dd>Specify an encoding for imported content.</dd> 
<dt><b>-M, --merge-to=<i>FILENAME</i></b></dt> 
<dd>Merge a collection of workbooks into one. Sheet size will expand to the largest in all the workbooks. Names in the scope of individual workbooks will end up in the scope of the merged workbook. The merge will be aborted if there are name conflicts.</dd> 
<dt><b>-S, --export-file-per-sheet</b></dt> 
<dd>Export a file for each sheet if the exporter only supports one sheet at a time. The output filename is treated as a template in which sheet number is substituted for %n, sheet name is substituted for %s, and sheet object name is substituted for %o in case of graph export. If there are no substitutions, a default of &quot;.%n&quot; is added.  </dd>
</dl> <h3>Help options</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>Display ssconvert's version.</dd> 
<dt><b>-h, --help, --usage</b></dt> 
<dd>Display a brief usage message.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options.</dd> 
<dt><b>--help-libspreadsheet</b></dt> 
<dd>Show Gnumeric options.  </dd>
</dl> <h2>LIST OF IMPORTER/EXPORTER IDS</h2>
<p>The following IDs can be can be used both for import (reading) and export (writing).</p>
<dl> 
<dt><b>Gnumeric_XmlIO:sax</b></dt> 
<dd>Gnumeric's XML file format (*.gnumeric)</dd> 
<dt><b>Gnumeric_OpenCalc:openoffice</b></dt> 
<dd>OpenDocument ⟨URL: http://en.wikipedia.org/wiki/OpenDocument ⟩ or OpenOffice Calc ⟨URL: http://en.wikipedia.org/wiki/OpenOffice.org_Calc ⟩ (*.sxc, *.ods) format. As an exporter, this is ODF/OpenOffice without foreign elements (*.ods).</dd> 
<dt><b>Gnumeric_dif:dif</b></dt> 
<dd>Data Interchange Format ⟨URL: http://en.wikipedia.org/wiki/Data_Interchange_Format ⟩ (*.dif)</dd> 
<dt><b>Gnumeric_paradox:paradox</b></dt> 
<dd>Paradox database ⟨URL: http://en.wikipedia.org/wiki/Paradox_%28database%29 ⟩ or primary index file (*.db, *.px)</dd> 
<dt><b>Gnumeric_stf:stf_assistant</b></dt> 
<dd>Text (configurable)</dd> 
<dt><b>Gnumeric_sylk:sylk</b></dt> 
<dd>MultiPlan ⟨URL: http://en.wikipedia.org/wiki/Multiplan ⟩ Symbolic Link (SYLK) ⟨URL: http://en.wikipedia.org/wiki/SYmbolic_LinK_%28SYLK%29 ⟩ (*.slk)</dd> 
<dt><b>Gnumeric_Excel:xlsx</b></dt> 
<dd>Microsoft Excel (tm) 2007 (&quot;Office Open XML&quot;, OOXML ⟨URL: http://en.wikipedia.org/wiki/XLSX ⟩ ) format  </dd>
</dl> <h2>LIST OF IMPORTANT IMPORTER IDS</h2>
<dl> 
<dt><b>Gnumeric_stf:stf_csvtab</b></dt> 
<dd>Comma or tab separated values (CSV/TSV) (*.csv)</dd> 
<dt><b>Gnumeric_html:html</b></dt> 
<dd>HTML (*.html, *.htm)</dd> 
<dt><b>Gnumeric_Excel:excel</b></dt> 
<dd>Microsoft Excel (tm) (*.xls)</dd> 
<dt><b>Gnumeric_Excel:excel_xml</b></dt> 
<dd>Microsoft Excel (tm) 2003 SpreadsheetML  </dd>
</dl> <h2>LIST OF OTHER IMPORTER IDS</h2>
<dl> 
<dt><b>Gnumeric_QPro:qpro</b></dt> 
<dd>Quattro Pro ⟨URL: http://en.wikipedia.org/wiki/Quattro_Pro ⟩ (*.wb1, *.wb2, *.wb3)</dd> 
<dt><b>Gnumeric_applix:applix</b></dt> 
<dd>Applix (*.as)</dd> 
<dt><b>Gnumeric_lotus:lotus</b></dt> 
<dd>Lotus 1-2-3 ⟨URL: http://en.wikipedia.org/wiki/Lotus_1-2-3 ⟩ (*.wk1, *.wks, *.123)</dd> 
<dt><b>Gnumeric_mps:mps</b></dt> 
<dd>MPS (Mathematical Programming System) format ⟨URL: http://en.wikipedia.org/wiki/MPS_%28format%29 ⟩ Linear programming and mixed integer programming file format (*.mps)</dd> 
<dt><b>Gnumeric_oleo:oleo</b></dt> 
<dd>GNU Oleo ⟨URL: http://en.wikipedia.org/wiki/GNU_Oleo ⟩ (*.oleo)</dd> 
<dt><b>Gnumeric_plan_perfect:pln</b></dt> 
<dd>PlanPerfect Format (PLN)</dd> 
<dt><b>Gnumeric_psiconv:psiconv</b></dt> 
<dd>Psion (*.psisheet)</dd> 
<dt><b>Gnumeric_sc:sc</b></dt> 
<dd>SC/xspread</dd> 
<dt><b>Gnumeric_xbase:xbase</b></dt> 
<dd>xBase ⟨URL: http://en.wikipedia.org/wiki/XBase ⟩ (*.dbf) file format  </dd>
</dl> <h2>LIST OF IMPORTANT EXPORTER IDS</h2>
<dl> 
<dt><b>Gnumeric_OpenCalc:odf</b></dt> 
<dd>ODF/OpenOffice with foreign elements (*.ods)</dd> 
<dt><b>Gnumeric_glpk:glpk</b></dt> 
<dd>GLPK Linear Program Solver</dd> 
<dt><b>Gnumeric_html:html40</b></dt> 
<dd>HTML 4.0 (*.html)</dd> 
<dt><b>Gnumeric_html:html40frag</b></dt> 
<dd>HTML (*.html) fragment</dd> 
<dt><b>Gnumeric_html:xhtml</b></dt> 
<dd>XHTML (*.html)</dd> 
<dt><b>Gnumeric_html:xhtml_range</b></dt> 
<dd>XHTML range - for export to clipboard</dd> 
<dt><b>Gnumeric_pdf:pdf_assistant</b></dt> 
<dd>Portable Document Format (*.PDF)</dd> 
<dt><b>Gnumeric_stf:stf_csv</b></dt> 
<dd>Comma separated values (CSV)</dd> 
<dt><b>Gnumeric_Excel:excel_dsf</b></dt> 
<dd>Microsoft Excel (tm) 97/2000/XP &amp; 5.0/95  </dd>
</dl> <h2>LIST OF OTHER EXPORTER IDS</h2>
<dl> 
<dt><b>Gnumeric_Excel:excel_biff7</b></dt> 
<dd>Microsoft Excel (tm) 5.0/95</dd> 
<dt><b>Gnumeric_Excel:excel_biff8</b></dt> 
<dd>Microsoft S Excel (tm) 97/2000/XP</dd> 
<dt><b>Gnumeric_GnomeGlossary:po</b></dt> 
<dd>Gnome Glossary PO file format</dd> 
<dt><b>Gnumeric_html:html32</b></dt> 
<dd>HTML 3.2 (*.html)</dd> 
<dt><b>Gnumeric_html:latex</b></dt> 
<dd>LaTeX 2e (*.tex)</dd> 
<dt><b>Gnumeric_html:latex_table</b></dt> 
<dd>LaTeX 2e (*.tex) table fragment</dd> 
<dt><b>Gnumeric_html:roff</b></dt> 
<dd>TROFF ⟨URL: http://en.wikipedia.org/wiki/Troff ⟩ (*.me) format.</dd> 
<dt><b>Gnumeric_lpsolve:lpsolve</b></dt> 
<dd>LPSolve ⟨URL: http://sourceforge.net/projects/lpsolve/ ⟩ Mixed Integer Linear Programming (MILP) solver  </dd>
</dl> <h2>OPTIONS FOR THE PORTABLE DOCUMENT FORMAT (*.pdf) EXPORTER</h2>
<dl> 
<dt><b>sheet</b></dt> 
<dd>Name of the workbook sheet to operate on. You can specify several sheets by repeating this option. This is ignored if the <b>object</b> option is given.  </dd> 
<dt><b>active-sheet</b></dt> 
<dd>Select the active sheet to operate on. The value for this option is irrelevant, but the equal sign is mandatory.  </dd> 
<dt><b>object</b></dt> 
<dd>Name of the sheet object to print. If this option is given any <b>sheet</b> option is ignored. Only the first <b>object</b> given is exported.  </dd> 
<dt><b>paper</b></dt> 
<dd>Paper size. Valid values include &quot;<b>A4</b>&quot; for ISO A4 and &quot;<b>na_letter_8.5x11in</b>&quot; for US Letter. If an individual graph is specified through the <b>object</b> option, then a paper size of &quot;<b>fit</b>&quot; reduces the size of the paper to the size of the graph.  </dd>
</dl> <h2>OPTIONS FOR THE CONFIGURABLE TEXT (*.txt) EXPORTER</h2>
<dl> 
<dt><b>sheet</b></dt> 
<dd>Name of the workbook sheet to operate on. You can specify several sheets by repeating this option.  </dd> 
<dt><b>active-sheet</b></dt> 
<dd>Select the active sheet to operate on. The value for this option is irrelevant, but the equal sign is mandatory.  </dd> 
<dt><b>eol</b></dt> 
<dd>End Of Line convention; how lines are terminated. &quot;<b>unix</b>&quot; for linefeed, &quot;<b>mac</b>&quot; for carriage return; &quot;<b>windows</b>&quot; for carriage return plus linefeed.  </dd> 
<dt><b>charset</b></dt> 
<dd>The character encoding of the output. Defaults to UTF-8.  </dd> 
<dt><b>locale</b></dt> 
<dd>The locale to use for number and date formatting. Defaults to the current locale as reported by <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1). Consult <b>locale -a</b> output for acceptable values.  </dd> 
<dt><b>quote</b></dt> 
<dd>The character or string used for quoting fields. Defaults to &quot;<b>\&quot;</b>&quot; (quotation mark / double quote).  </dd> 
<dt><b>separator</b></dt> 
<dd>The string used to separate fields. Defaults to space.  </dd> 
<dt><b>format</b></dt> 
<dd>How cells should be formatted. Acceptable values: &quot;<b>automatic</b>&quot; (apply automatic formatting; default), &quot;<b>raw</b>&quot; (output data raw, unformatted), or &quot;<b>preserve</b>&quot; (preserve the formatting from the source document). <p>This deals with the difference between a cell's contents and the way those contents are formatted.</p> <p>Consider a cell in a Gnumeric input document that was input as &quot;4/19/73&quot; in a US locale, with a format set to &quot;d-mmm-yyyy&quot; and thus formatted as &quot;19-Apr-1973&quot;.</p> <p>With the default <b>format</b> setting of &quot;<b>automatic</b>&quot; it will be output as &quot;1973/04/19&quot;. With &quot;<b>preserve</b>&quot;, the formatting will be preserved and it will be output as &quot;19-Apr-1973&quot;. With &quot;<b>raw</b>&quot; it will be output as &quot;26773&quot; (Gnumeric's internal representation: days since an epoch).</p>  </dd> 
<dt><b>transliterate-mode</b></dt> 
<dd>How to handle unrepresentable characters (characters that cannot be represented in the chosen output character set). Acceptable values: &quot;<b>transliterate</b>&quot;, or &quot;<b>escape</b>&quot;.  </dd> 
<dt><b>quoting-mode</b></dt> 
<dd>When does data need to be quoted? &quot;<b>never</b>&quot;, &quot;<b>auto</b>&quot; (puts quotes where needed), or &quot;<b>always</b>&quot;. Defaults to &quot;<b>auto</b>&quot;.  </dd> 
<dt><b>quoting-on-whitespace</b></dt> 
<dd>Controls whether initial or terminal whitespace forces quoting. Defaults to <b>TRUE</b>.   </dd>
</dl> <h2>EXAMPLE</h2>
<p>To convert the Gnumeric file <i>foo.gnumeric</i> to a Microsoft Excel(TM) format file <i>foo.xls</i>:</p>
<p><b>ssconvert</b> <i>foo.gnumeric</i> <i>foo.xls</i></p>
<p>The export format can be specified explicitly, to override the default (which is based on the file extension):</p>
<p><b>ssconvert</b> <b>--export-type=</b>Gnumeric_stf:stf_csv <i>foo.xls</i> <i>foo.txt</i></p>
<p>To convert an Excel format file <i>statfuns.xls</i> to a text file, specifying the semicolon as the separator character:</p>
<p><b>ssconvert</b> <b>-O 'separator=; format=raw'</b> <i>samples/excel/statfuns.xls</i> <i>statfuns.txt</i></p>
<p>To export the charts from the input file <i>input.gnumeric</i> to numbered SVG files:</p>
<p><b>ssconvert</b> <b>--export-graphs</b> <i>input.gnumeric</i> <i>'output.%n.svg'</i></p>
<p>To export the charts from the input file <i>input.gnumeric</i> to numbered PNG files:</p>
<p><b>ssconvert</b> <b>--export-type=png</b> <b>--export-graphs</b> <i>input.gnumeric</i> <i>'output.%n.png'</i></p> <h2>LICENSE</h2>
<p><b>ssconvert</b> is licensed under the terms of the General Public License (GPL), version 2 or 3. For information on this license look at the source code that came with the software or see the GNU project page ⟨URL: http://www.gnu.org ⟩.</p>
 <h2>COPYRIGHT</h2>
<p>The copyright on the <b>Gnumeric</b> software and source code is held by the individual authors as is documented in the source code.</p>
 <h2>AUTHOR</h2>
<p><b>ssconvert</b>'s primary author is Jody Goldberg &lt;jody@gnome.org&gt;; <b>ssconvert</b> builds on the <b>Gnumeric</b> codebase.</p>
<p>The initial version of this manpage was written by J.H.M. Dassen (Ray) &lt;jdassen@debian.org&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gnumeric/">gnumeric</a>(1),</b> <b><a href="/docs/linux/man/1-ssdiff/">ssdiff</a>(1),</b> <b><a href="/docs/linux/man/1-ssgrep/">ssgrep</a>(1),</b> <b><a href="/docs/linux/man/1-ssindex/">ssindex</a>(1)</b></p>
<p>The Gnumeric Homepage ⟨URL: http://www.gnome.org/projects/gnumeric/ ⟩.</p>
<p>The GNOME project page ⟨URL: http://www.gnome.org/ ⟩.</p>
