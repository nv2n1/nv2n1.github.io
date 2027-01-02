---
title: "linuxdoc(1)"
name: "linuxdoc"
section: "1"
letter: "l"
url: "/docs/linux/man/1-linuxdoc/"
description: "linuxdoc – LinuxDoc DTD SGML converter to other output format"
---

<p>linuxdoc – LinuxDoc DTD SGML converter to other output format</p> <h2>SYNOPSIS</h2>
<pre><code>linuxdoc --backend=format
[--papersize=size] [--language=lang] [--charset=char] [--style=file] [--debug] [--define attribute=value] [--include entity] [backend-options...] file(.sgml)
or (Old, obsoleted usage)
sgmlxxxx [generic-options...] [backend-options...] file(.sgml)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>linuxdoc</b> suite is a collection of text formatters which understands a LinuxDoc DTD SGML source file. Each formatter (or &quot;back-end&quot;) renders the source file into a variety of output formats, including HTML, TeX, DVI, PostScript, plain text, and <b><a href="/docs/linux/man/1-groff/">groff</a></b>(1) source in manual-page format. The linuxdoc suite is provided for backward compatibility, because there are still many useful documents written in LinuxDoc DTD sgml source.</p>
<p>The markup language(s) accepted by these formatters is described in the <i>Linuxdoc-Tools</i> User's <i>Guide</i>. They are variants of an SGML document type definition originally designed by Matt Welsh for Linux documentation.</p> <h2>GENERIC-OPTIONS</h2>
<p>Most command-line options are accepted by all back-ends. Some back-ends have additional specific options to control rendering to their particular output format. Here are the common options:</p>
<dl> 
<dt>--backend=<i>format</i>, -B</dt> 
<dd>Set the backend for specified format. Default is none of the actual format, but just output the usage of this suites. Available formats are: html, info, latex, lyx, rtf, txt, check.</dd> 
<dt>--papersize=<i>size</i>, -p</dt> 
<dd>Set the paper size. Default is ``a4'' (European 297x210mm paper). You may also specify ``letter'' size.</dd> 
<dt>--language=<i>lang</i>, -l</dt> 
<dd>Specify the language of the document (this may change which style files are used for formatting by a back end). The default language is English. Run an LinuxDoc-tools command without arguments to see the list of valid language codes.</dd> 
<dt>--charset=<i>chars</i>, -c</dt> 
<dd>Specify the output character encoding. Defaults to ``ascii'' selecting the ASCII set; you may specify &quot;latin&quot; to specify the ISO 8859-1 (Latin-1) character set. Also, ``nippon'' and ``euc-kr'' is required to handle the euc-jp and euc-kr encoded sgml file. ``utf-8'' is also accepted, although it is only partially supported.</dd> 
<dt>--style=<i>file</i>, -S</dt> 
<dd>Include an auxiliary DTD (Document Type Definition) from /usr/share/linuxdoc-tools/dtd.</dd> 
<dt>--tabsize=<i>n</i>, -t</dt> 
<dd>Set the tab spacing assumed for generating the output document. The default tab spacing is 8.</dd> 
<dt>--debug, -d</dt> 
<dd>Don't delete intermediate files (such as .TeX files generated on the way to a .dvi, or .man files deleted on the way to plain text).</dd> 
<dt>--define, -D</dt> 
<dd>Pass attribute/value pairs to be matched against &quot;if&quot; and &quot;unless&quot; conditionals. See the User's Guide for extended discussion of this feature. This conditionalization are handled by sgmlpre command. See sgmlpre(1) as well as the User's Guide.</dd> 
<dt>--include, -i</dt> 
<dd>Pass a -i option to <b><a href="/docs/linux/man/1-nsgmls/">nsgmls</a></b>(1). This may be used for conditional inclusion. See the <b><a href="/docs/linux/man/1-nsgmls/">nsgmls</a></b>(1) manual page for details.</dd> 
<dt>--pass, -P</dt> 
<dd>Pass an option string to the back end. The exact semantics of this option are dependent on the back end and should be explained in the individual manual pages for each.</dd> 
<dt>file</dt> 
<dd>The SGML source file with <i>.sgml</i> extension, named either <i>file</i> or <i>file.sgml</i>. It must use the linuxdoc DTD. Other DTDs are not supported.</dd>
</dl>
<p>Running a back-end with no arguments will cause it to list all its options (Error message about &quot;no filenames given&quot; can be ignored safely in this case). The available back ends include (names in brackets are old &amp; obsoleted form):</p>
<dl> 
<dt>linuxdoc -B html (sgml2html)</dt> 
<dd>translate to HTML</dd> 
<dt>linuxdoc -B info (sgml2info)</dt> 
<dd>translate to GNU info</dd> 
<dt>linuxdoc -B lyx (sgml2lyx)</dt> 
<dd>translate to Lyx macros</dd> 
<dt>linuxdoc -B latex (sgml2latex)</dt> 
<dd>translate to LaTeX 2e</dd> 
<dt>linuxdoc -B rtf (sgml2rtf)</dt> 
<dd>translate to Microsoft Rich Text Format</dd> 
<dt>linuxdoc -B txt (sgml2txt)</dt> 
<dd>translate to plain text or Unix manual-page markup</dd>
</dl>
<p>There is also a tool <b>linuxdoc</b>-B<b>check</b> <br/> (sgmlcheck) available for checking the Linuxdoc DTD SGML syntax of document sources without actually generating a translated version.</p> <h2>BACKEND-DRIVERS</h2>
<p>Here are the description for each backend drivers:</p>
<p> <br/> ****************************************************</p>
<p><b>linuxdoc -B html <i> (sgml2html)</i></b> <i>converts a LinuxDoc DTD SGML source file to HTML output.</i> <i>Output will appear in the top level file</i> <i>file.html</i> and <i>file-n.html</i> for each section (default action, but can be changed by option), where <i>file</i> is the name of the SGML source file and <i>n</i> is the section name.</p>
<p>The attribute/value pair &quot;output=html&quot; is set for conditionals.</p>
<p><b>linuxdoc -B html</b> accepts the following options: <b>[--split</b> <i>0|1|2</i> <b>] [--dosnames] [--imagebuttons]</b> <b>[--toc</b> <i>0|1|2</i> <b>]</b></p>
<p>The meanings of them are:</p>
<dl> 
<dt>--split, -s</dt> 
<dd>What level to split source documents. 0 = don't split, 1 = split by major sections, 2 = split by subsections.</dd> 
<dt>--toc, -T</dt> 
<dd>What level to generate toc. <br/> 0 = don't generate toc at all, <br/> 1 = includes major sections(/chapters/parts), <br/> 2 = includes subsections.</dd> 
<dt>--dosnames, -h</dt> 
<dd>Use &quot;.htm&quot; rather than &quot;.html&quot; as the extension of html files.</dd> 
<dt>--imagebuttons, -I</dt> 
<dd>Use the &quot;next&quot;, &quot;previous&quot;, and &quot;contents&quot; arrow image icons included in /usr/share/linuxdoc-tools as navigation buttons.</dd> 
<dt>--footer, -F</dt> 
<dd>Use the specified file as the footer in each resulted html file. Default footer is just plain  <pre> &lt;/BODY&gt;\n &lt;/HTML&gt;\n</pre> </dd> 
<dt>--header, -H</dt> 
<dd>Use the specified file as the top part of the header in each resulted html file. Note that this is not the full part of the header, i.e., the title and the links (next,previous,contents) in the default header are retained. Default is  <pre> &lt;!DOCTYPE HTML PUBLIC &quot;-//W3C//DTD HTML 3.2 Final//EN&quot;&gt;\n
 &lt;HTML&gt;\n &lt;HEAD&gt;\n</pre> </dd> 
<dt>--rtldirection, -r</dt> 
<dd>Set right-to-left direction in html file.</dd>
</dl>
<p> <br/> ****************************************************</p>
<p><b>linuxdoc -B info <i> (sgml2info)</i></b> <i>converts a LinuxDoc DTD SGML source file to GNU info format.</i> <i>Output will appear in</i> <i>file.info</i> where <i>file</i> is the name of the SGML source file.</p>
<p>The attribute/value pair &quot;output=info&quot; is set for conditionals.</p>
<p><b>linuxdoc -B info</b> has not backend specific options.</p>
<p> <br/> ****************************************************</p>
<p><b>linuxdoc -B latex <i> (sgml2latex)</i></b> <i>converts a LinuxDoc DTD SGML source file to LaTeX output, using the</i> <b><a href="/docs/linux/man/1-nsgmls/">nsgmls</a></b>(1) or <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a></b>(1) parser, and the <b>sgmlsasp</b>(1) translator. Using the LaTeX output, and the <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1) text formatter, you can then create DVI output, and PostScript output using the <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1) converter. Output will appear in <i>file.tex</i> for LaTeX output, <i>file.dvi</i> for DVI output, or <i>file.ps</i> for PostScript output, where <i>file</i> is the name of the SGML source file.</p>
<p>Using the LaTeX output, and the <b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1) text formatter, you can then create a nice PDF output, suitable for viewing with PDF viewers as <b><a href="/docs/linux/man/1-xpdf/">xpdf</a></b>(1), <b><a href="/docs/linux/man/1-acroread/">acroread</a></b>(1) or <b>ghostview</b>(1).</p>
<p>The attribute/value pair &quot;output=latex2e&quot; is set for conditionals.</p>
<p><b>linuxdoc -B latex</b> accepts following backend specific options: <b>[--output=</b><i>tex</i><b>|</b><i>dvi</i><b>|</b><i>ps</i><b>|</b><i>pdf]</i> <b>[--bibtex] [--makeindex]</b> <b>[--pagenumber=</b><i>n</i><b>]</b> <b>--quick</b> <b>[--latex=</b><i>latex</i><b>|</b><i>hlatexp</i><b>|</b><i>platex</i><b>|</b><i>jlatex]</i> <b>[--dvips=</b><i>dvips</i><b>|</b><i>dvi2ps]</i> <b>[--verbosity=n]</b></p>
<p>The meanings of them are:</p>
<dl> 
<dt>--output=<i>fmt</i>, -o</dt> 
<dd>Specify the desired output format. The specifier <i>fmt</i> may be ``tex'', ``dvi'', ``ps'', or ``pdf''.</dd>
</dl>
<p>Note: This version does not overwrite/remove the intermediate files: tex file for dvi output, or tex/dvi files for ps output. This is different behavior from the original SGML-Tools 1.0.9, so you are warned here.</p>
<dl> 
<dt>--bibtex, -b</dt> 
<dd>Process the generated TeX with <b><a href="/docs/linux/man/1-bibtex/">bibtex</a></b>(1).</dd> 
<dt>--makeindex, -m</dt> 
<dd>Generate a TeX index file suitable for processing with <b><a href="/docs/linux/man/1-makeindex/">makeindex</a></b>(1) from and &lt;idx&gt; and &lt;cdx&gt; tags present in the SGML source.</dd> 
<dt>--pagenumber, -n</dt> 
<dd>Set the starting page number in the output DVI or PS file.</dd> 
<dt>--quick, -q</dt> 
<dd>Do only one pass of LaTeX formatting. This is often not sufficient to produce final output (because of references, etc.) but is useful for spotting TeX errors and justification problems.</dd> 
<dt>--pass, -P</dt> 
<dd>The argument of the pass option is inserted just after the LaTeX preamble generated by the document-type tag. Specify the desired output format. The specifier <i>fmt</i> may be ``tex'', ``dvi'', ``ps'', or ``pdf''.</dd> 
<dt>--latex=<i>alternate_latex_command</i>, -x</dt> 
<dd>This option is currently for Korean and Japanese. The <i>alternate_latex_command</i> can be ``latex'' (default), ``hlatexp'' (for Korean), ``platex'' or ``jlatex'' (for Japanese). This option can be used to render Korean document using HLaTeXp, or to render Japanese document using pLaTeX/jLaTeX. If not, HLaTeX should be installed to render Korean document. On the other hand, Japanese document can be rendered with jLaTeX <br/> (which is the default when ``-c nippon'' is specified), so if you already have jLaTeX, you may not need to install the pLaTeX.</dd> 
<dt>--dvips=<i>alternate_dvips_command</i>, -s</dt> 
<dd>This option is currently for Japanese. The <i>alternate_dvips_command</i> can be ``dvips'' or ``dvi2ps''. If you don't know this, then you may not need this.</dd> 
<dt>--verbosity, -V</dt> 
<dd>Set verbosity. '0' (default) will show info about LaTeX run only in case of errors. '1' will always show info for last run. '2' will show info for all runs.</dd>
</dl>
<p> <br/> ****************************************************</p>
<p><b>linuxdoc -B lyx <i> (sgml2lyx)</i></b> <i>converts a LinuxDoc DTD SGML source file to LyX output.</i> <i>Output will appear in</i> <i>file.lyx</i> where <i>file</i> is the name of the SGML source file.</p>
<p>The attribute/value pair &quot;output=lyx&quot; is set for conditionals.</p>
<p><b>linuxdoc -B lyx</b> has not backend specific options.</p>
<p> <br/> ****************************************************</p>
<p><b>linuxdoc -B rtf <i> (sgml2rtf)</i></b> <i>converts a LinuxDoc DTD SGML source file to RTF, the Rich Text Tormat</i> <i>used by the Microsoft Windows help system.</i> <i>Output will appear in the top level file</i> <i>file.rtf</i> and <i>file-n.rtf</i> for each section, where <i>file</i> is the name of the SGML source file. The RTF output is tailored for compilation by the Windows Help Compiler (hc31.exe).</p>
<p>The attribute/value pair &quot;output=rtf&quot; is set for conditionals.</p>
<p><b>linuxdoc -B rtf</b> accepts <b>[--twosplit]</b> as a backend specific option. Following is the meaning of this option:</p>
<dl> 
<dt>--twosplit, -2</dt> 
<dd>Splits files both at n. sections and n.m. subsections</dd>
</dl>
<p> <br/> ****************************************************</p>
<p><b>linuxdoc -B txt <i> (sgml2txt)</i></b> <i>converts a LinuxDoc DTD SGML source file to ASCII, ISO-8859-1, or EUC-JP</i> <i>output. Output will appear in</i> <i>file.txt</i> where <i>file</i> is the name of the SGML source file.</p>
<p>The attribute/value pair &quot;output=txt&quot; is set for conditionals.</p>
<p><b>linuxdoc -B txt</b> accepts following backend-options: <b>[--manpage] [--filter] [--blanks=<i>n</i><b>]</b></b></p>
<p>The meaning of these options are:</p>
<dl> 
<dt>--manpage, -m</dt> 
<dd>Outputs a groff source file, suitable for formatting with <b>groff -man</b> for man pages</dd> 
<dt>--filter, -f</dt> 
<dd>Remove backspace-overstrikes from the intermediate form generated by <b><a href="/docs/linux/man/1-groff/">groff</a></b>(1).</dd> 
<dt>--pass, -P</dt> 
<dd>The argument of the pass option is added to the command-line options handed to <b><a href="/docs/linux/man/1-groff/">groff</a></b>(1).</dd> 
<dt>--blanks=<i>n</i>, -b</dt> 
<dd>Set the limit of continuous blank lines for generating the output document. The default limit is 3. If 0 (zero) is specified, the result have many continuous blank lines.</dd>
</dl>
<p> <br/> ****************************************************</p>
<p><b>linuxdoc -B check <i> (sgmlcheck)</i></b> <i>runs an SGML parse on the specified document source.</i> <i>Any errors are reported to standard output.</i> <i>No formatted version of the source is produced.</i></p>
<p>Note that <b>linuxdoc -B check</b> preprocesses the LinuxDoc DTD SGML source, doing the conditionalization described by any &lt;#if&gt;&lt;/#if&gt; and &lt;#unless&gt;&lt;/#unless&gt; tags. Document sources containing these tags will confuse a standalone SGML parser. <b>linuxdoc -B check</b> has no backend-specific options. <br/> ****************************************************</p> <h2>FILES</h2>
<p>Many files and executables in /usr/share/linuxdoc-tools and /usr/bin are used.</p> <h2>BUGS</h2>
<p>Maybe some are left. Feel free to send your report to the current maintainer.</p> <h2>MAINTAINER</h2>
<p>This has been maintained by Cees de Groot &lt;cg@cdegroot.com&gt; in SGML-Tools (v1) and Taketoshi Sano &lt;sano@debian.org&gt; for Linuxdoc-Tools. Currently maintained by Agustin Martin &lt;agustin6martin AT gmail com&gt;.</p>
