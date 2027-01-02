---
title: "sdf(1)"
name: "sdf"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdf/"
description: "sdf – SDF Conversion Utility"
---

<p>sdf – SDF Conversion Utility</p> <h2>PURPOSE</h2>
<p><i>sdf</i> converts <i>SDF</i> files to other document formats.</p> <h2>USAGE</h2>
<pre> usage  : sdf [+alias] [-h[help]] [-o[out_ext]]
         [-l[log_ext]] [-O[out_dir]] [-2 format]
         [-D variable,..] [-n split_level]
         [-f flag,..] [-I include_path,..]
         [-p[prefilter]] [-a parameters] [-P[plang]]
         [-N[line_numbers]] [-g[get_report]]
         [-r report] [-L locale] [-k look]
         [-s style] [-S page_size] [-c config]
         [-u uses,..] [-H head_level] [-K head_look]
         [-d driver] [-y post_filter]
         [-z post_process,..] [-t target]
         [-v[verbose]] [-T trace_levels,..]
         [-w width] [-Y library_path,..]
         sdf_file ...
purpose: convert an sdf file to another format
version: 2.001    (SDF 2.001)
</pre>
<p>The options are:</p>

<pre> Option       Description
 -h           display help on options
 -o           output file extension
 -l           log file extension
 -O           output to input file's (or explicit) directory
 -2           the output format you want
 -D           define variables
 -n           heading level to autosplit into topics
 -f           define flags (i.e. DOC_* variables)
 -I           search path for include files, templates, etc.
 -p           pre-filter input file from each argument
 -a           parameters for the pre-filter
 -P           pre-filter as a programming language
 -N           number lines in pretty-printed source code
 -g           pre-filter using sdfget with the report specified
 -r           report to run on the SDF to transform it before formatting
 -L           locale
 -k           look library
 -s           style of document
 -S           page size for paper documents
 -c           configuration library
 -u           modules to use
 -H           initial heading level
 -K           heading look (H, A or P)
 -d           format driver - default is expand
 -y           filter to post-filter the output with
 -z           list of post processing actions to do
 -t           logical target format
 -v           verbose mode
 -T           debugging trace levels
 -w           width for text-based outputs
 -Y           search path for libraries
</pre>
<p>The aliases are:</p>

<pre> Alias        Description
 mc           generate a MIMS chapter
 ms           generate a MIMS spec
 mt           generate a MIMS topic
 sdf2doc_fm   generate Frame binary format via FrameMaker
 sdf2dvi_sgml generate DVI format via SGML
 sdf2fvo_fm   generate FrameViewer format via FrameMaker
 sdf2hlp_mif  generate Windows Help input files via MIF
 sdf2html_    generate a HTML document
 sdf2html_dir generate an SDF directory in HTML
 sdf2html_fm  generate a HTML document via FrameMaker
 sdf2html_topicsgenerate HTML topics
 sdf2htx_     generate MIMS HTX format
 sdf2info_sgmlgenerate GNU info format via SGML
 sdf2latex_   generate LaTeX
 sdf2latex_podgenerate LaTeX format via POD
 sdf2latex_sgmlgenerate LaTeX format via SGML
 sdf2lyx_sgml generate a LyX file via SGML
 sdf2man_pod  generate Man page format via POD
 sdf2mf6_     generate MIMS F6 help format
 sdf2mif_     generate Frame MIF format
 sdf2pdf_html generate PDF via HTML
 sdf2pdf_mif  generate PostScript and PDF via FrameMaker
 sdf2pod_     generate POD format
 sdf2ps_fm    generate PostScript via FrameMaker
 sdf2ps_fmbookgenerate PostScript via a FrameMaker book
 sdf2ps_html  generate PostScript via HTML
 sdf2ps_pod   generate PostScript via POD
 sdf2ps_sgml  generate PostScript via SGML
 sdf2rtf_fm   generate RTF format via FrameMaker
 sdf2rtf_mif  generate RTF format via MIF
 sdf2rtf_sgml generate RTF format via SGML format
 sdf2sdf_expandgenerate expanded SDF
 sdf2sdf_raw  generate raw SDF
 sdf2sgml_    generate SGML format
 sdf2txt_     generate plain text format
 sdf2txt_fm   generate plain text format via FrameMaker
 sdf2txt_pod  generate plain text format via POD
</pre> <h2>DESCRIPTION</h2>
<p>The -h option provides help. If it is specified without a parameter, a brief description of each option is displayed. To display the attributes for an option, specify the option letter as a parameter.</p>
<p>By default, generated output goes to standard output. To direct output to a file per input file, use the -o option to specify an extension for output files. If the -o option is specified without a parameter, an extension of <i>out</i> is assumed.</p>
<p>Likewise, error messages go to standard error by default. Use the -l option to create a log file per input file. If the -l option is specified without a parameter, an extension of <i>log</i> is assumed.</p>
<p>By default, generated output and log files are created in the current directory. Use the -O option to specify an explicit output directory. If the -O option is specified without a parameter, the input file's directory is used.</p>
<p>The -2 option is a convenient way of specifying the alias (collection of options) which generates the output you want. e.g.</p>

<pre>     sdf -2html abc
</pre>
<p>is equivalent to:</p>

<pre>     sdf +sdf2html abc
</pre>
<p>The -D option is used to define variables. These are typically used for controlling conditional text and substituting text which changes. The format used is:</p>

<pre> -Dvariable1=value1,variable2=value2
</pre>
<p>A flag is a shorthand way of specifying variables in the DOC family. i.e. -ftoc=3 is equivalent to -DDOC_TOC=3. The format of the -f option is:</p>

<pre> -fflag1=value1,flag2=value2
</pre>
<p>If a variable or flag is specified without a value, 1 is assumed.</p>
<p>To generate <i>HTML</i> topics, the command is:</p>

<pre>     sdf -2topics abc
</pre>
<p>By default, this will create sub-topics for each heading already in a separate file. It will also <i>autosplit</i> level 1 headings into sub-topics. The -n option can be used to control which level headings are split at:</p>
<ul> <li>1 autosplits on level 1 headings (the default)</li> <li>2 autosplits on level 2 headings</li> <li>3 autosplits on level 3 headings</li> <li>0 disables autosplitting.</li>
</ul>
<p>Include files are searched for in the current directory, then in the directories given by the -I option, then in the default library directory.</p>
<p>By default, <i>sdf</i> is configured to <i>prefilter</i> files with certain extensions. For example:</p>

<pre> sdf mytable.tbl
</pre>
<p>is equivalent to executing <i>sdf</i> on a file which only contains:</p>

<pre> !include &quot;mytable.pl&quot;; table
</pre>
<p>The -p option can be used to explicitly prefilter files or to override the default prefilter used. If a parameter is not provided, the prefilter is assumed to be <i>table</i>.</p>
<p>The -a option can be used to specify parameters for the prefilter. For example:</p>

<pre> sdf -aformat='15,75,10' mytable.tbl
</pre>
<p>The -P option prefilters the input files as programming languages. The parameter is the language to use. If none is provided, the extension is assumed to be the language name. For example:</p>

<pre> sdf -P myapp.c
</pre>
<p>is equivalent to executing <i>sdf</i> on a file which only contains:</p>

<pre> !include &quot;myapp.c&quot;; example; wide; lang='c'
</pre>
<p>The -N option adds line numbers at the frequency given. The default frequency is 1. i.e. every line.</p>
<p>The -g option prefilters the input files by executing <i>sdfget</i> using the default report (default.sdg). To change the report used, specify the report name as the parameter. If the report name doesn't include an extension, sdg is assumed.</p>
<p><b>Note: </b><i>sdfget</i> searches for reports in the current directory, then in the <i>stdlib</i> directory within SDF's library directory.</p>
<p>The -r option runs the nominated SDR report on each input before formatting. In other words, SDR reports provide a mechanism for:</p>
<ul> <li>analysing the SDF just before it would be formatted, and</li> <li>replacing that SDF with the output of the report (also SDF) so that the final output is a nicely formatted report.</li>
</ul>
<p>For example, the <i>sdf_dir</i> report generates a directory (tree) of the components (files) included in an SDF document. Reports are stored in <i>sdr</i> files and are searched for using the usual rules.</p>
<p>The -L option can be used to specify a <i>locale</i>. The default locale name is specified in <i>sdf.ini</i>. Locale naming follows POSIX conventions (i.e. language_country), so the locale name for American english is <i>en_us</i>. The information for each locale is stored in the <i>locale</i> directory, so you'll need to have to look in there to see what locales are available. (As the default locale can be set in <i>sdf.ini</i>, this isn't as ugly as it first sounds.)</p>
<p><b>Note: </b>At the moment, a locale file simply contains a list of language specific strings. Ultimately, it should be extended to support localisation of date and time formats.</p>
<p>The -k option is used to specify a <i>look</i>. The default look library is specified in <i>sdf.ini</i>.</p>
<p>The -s option can be used to specify a document <i>style</i>. Typical values are:</p>
<ul> <li><i>document</i> - a technical document</li> <li><i>memo</i> - a memo</li> <li><i>fax</i> - a facsimile</li> <li><i>minutes</i> - minutes of a meeting.</li>
</ul>
<p>The -S option is used to specify the page size. Values supported include:</p>

<pre> Name             Width            Height            Comment
 global           21.0cm           11.0in            will fit on either A4 or letter
 A3               29.7cm           42.0cm            
 A4               21.0cm           29.7cm            
 A5               14.8cm           21.0cm            
 B4               25.7cm           36.4cm            
 B5               17.6cm           25.0cm            
 letter           8.5in            11.0in            
 legal            8.5in            14.0in            
 tabloid          11.0in           17.0in
</pre>
<p>Additional page sizes can be configured in <i>sdf.ini</i>. To specify a rotated version of a named page size, append an <i>R</i>. For example, A4R implies a width of 29.7cm and a height of 21cm. A custom page size can also be specified using the format:</p>

<pre>     {{width}}x{{height}}
</pre>
<p>where <i>width</i> and <i>height</i> are the respective sizes in points.</p>
<p>The -c option is used to specify a configuration library.</p>
<p>A list of modules to use can be specified via the -u option.</p>
<p>The initial heading level to start on can be specified via the -H option. This is useful if you want to preview how a topic will be displayed without regenerating the complete document. If a topic begins with a level 1 heading (e.g. H1) and you wish to format it as a document (i.e. the level 1 text becomes the DOC_NAME for <i>build_title</i>), use the -H option with a value of 0.</p>
<p>The look of headings can also be adjusted. By default, H-style headings are numbered, A-style headings are lettered and P-style headings are plain. To force a particular style for all headings, the -K option can be used. Sensible parameter values are H, A and P although other values may work depending on what paragraph styles are configured at your site.</p>
<p>The -d option is used to specify the format driver. Values supported include:</p>
<ul> <li><i>expand</i> - format as expanded text (the default)</li> <li><i>mif</i> - Maker Interchange Format</li> <li><i>pod</i> - Plain Old Documentation (as used by <i>Perl</i>).</li>
</ul>
<p>Additional drivers can be configured in <i>sdf.ini</i>.</p>
<p>The -y option can to used to specify a post-filter.</p>
<p>The -z option can be used to specify a list of post-processing actions you want to execute on each output file after it is generated. The actions supported include:</p>
<ul> <li><i>ps</i> - generate PostScript</li> <li><i>doc</i> - generate a Frame (binary) file</li> <li><i>fvo</i> - generate a Frame View-Only file</li> <li><i>txt</i> - generate a text file</li> <li><i>rtf</i> - generate an RTF file</li> <li><i>clean</i> - delete the output file (must be last).</li>
</ul>
<p>Additional actions can be configured in <i>sdf.ini</i>. By convention, the generated files are given the same names as the action keywords.</p>
<p>The -t option is used to specify the logical target format. If none is specified, the default is the first post processing action, if any. Otherwise, the default is the format driver name.</p>
<p>The -v option enables verbose mode. This is useful for debugging problems related to post processing. In particular, post processing actions containing the pattern <i>clean</i> are skipped in verbose mode. You can also switch off the post processing messages by using a verbose value of -1. Values higher than 1 switch on additional trace messages as follows:</p>
<dl> 
<dt>•</dt> 
<dd>2 - show how names of files and libraries are resolved <p>3 - show the directories searched for libraries</p> <p>4 - show the directories searched for modules</p> <p>5 - show the directories searched for normal files.</p> </dd>
</dl>
<p>The -T option can be used to switch on debug tracing. The parameter is a comma-separated list of name-value pairs where each name is a <i>tracing group</i> and each value is the level of tracing for that group. To get the trace output provided by the -v option, one can use the <i>user</i> group like this:</p>

<pre>  sdf -Tuser=2 ...
</pre>
<p>This is slightly different from the -v option in that intermediate files are not implicitly kept. Additional tracing groups will be added over time (probably one per output driver).</p>
<p>The -w option is used to specify the width for text-based outputs.</p>
<p>The -z, -D, -f and -I options are list options. i.e. multiple values can be separated by commas and/or the options can be supplied multiple times.</p> <h2>EXAMPLES</h2>
<p>Convert <i>mydoc.sdf</i> to a technical document in mif format, output is <i>mydoc.mif</i>:</p>

<pre> sdf -2mif mydoc.sdf
</pre>
<p>Convert <i>mydoc.sdf</i> to online documentation in <i>FrameViewer</i> format, output is <i>mydoc.fvo</i>:</p>

<pre> sdf -2fvo mydoc.sdf
</pre>
<p>Convert <i>mydoc.sdf</i> to online documentation in HTML, output is <i>mydoc.html</i>:</p>

<pre> sdf -2html mydoc.sdf
</pre>
<p>The following command will build the reference documentation for a SDF module in HTML:</p>

<pre> sdf -2html abc.sdm
</pre> <h2>LIMITATIONS AND FUTURE DIRECTIONS</h2>
<p>Many of the default post processing (-z) actions only works on <i>Unix</i> as <i>FrameMaker</i> for <i>Windows</i> does not support batch conversion.</p>
<p>Topics mode has several limitations:</p>
<ul> <li>only documents in the current directory can be converted</li> <li>all sub-topics must also be in the current directory.</li>
</ul>
