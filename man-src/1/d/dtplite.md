---
title: "dtplite(1)"
name: "dtplite"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtplite/"
description: "dtplite – Lightweight DocTools Markup Processor"
---

<p>dtplite – Lightweight DocTools Markup Processor</p> <h2>SYNOPSIS</h2>
<p>dtplite -o output ?options? format inputfile</p><p>dtplite validate inputfile</p><p>dtplite -o output ?options? format inputdirectory</p><p>dtplite -merge -o output ?options? format inputdirectory</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The application described by this document, <b>dtplite</b>, is the successor to the extremely simple <b>mpexpand</b>. Influenced in its functionality by the <b>dtp</b> doctools processor it is much more powerful than <b>mpexpand</b>, yet still as easy to use; definitely easier than <b>dtp</b> with its myriad of subcommands and options.</p>
<p><b>dtplite</b> is based upon the package <b>doctools</b>, like the other two processors.</p> <h3>USE CASES</h3>
<p><b>dtplite</b> was written with the following three use cases in mind.</p>
<dl> 
<dt>[1]</dt> 
<dd>Validation of a single document, i.e. checking that it was written in valid doctools format. This mode can also be used to get a preliminary version of the formatted output for a single document, for display in a browser, nroff, etc., allowing proofreading of the formatting.</dd> 
<dt>[2]</dt> 
<dd>Generation of the formatted documentation for a single package, i.e. all the manpages, plus a table of contents and an index of keywords.</dd> 
<dt>[3]</dt> 
<dd>An extension of the previous mode of operation, a method for the easy generation of one documentation tree for several packages, and especially of a unified table of contents and keyword index.</dd>
</dl>
<p>Beyond the above we also want to make use of the customization features provided by the HTML formatter. It is not the only format the application should be able to generate, but we anticipiate it to be the most commonly used, and it is one of the few which do provide customization hooks.</p>
<p>We allow the caller to specify a header string, footer string, a stylesheet, and data for a bar of navigation links at the top of the generated document. While all can be set as long as the formatting engine provides an appropriate engine parameter (See section <b>OPTIONS</b>) the last two have internal processing which make them specific to HTML.</p> <h3>COMMAND LINE</h3>
<dl> 
<dt><b>dtplite</b> <b>-o</b> <i>output</i> ?options? <i>format</i> <i>inputfile</i></dt> 
<dd>This is the form for use case [1]. The <i>options</i> will be explained later, in section <b>OPTIONS</b>.</dd>
</dl> <dl> 
<dt>path <i>output</i> (in)</dt> 
<dd>This argument specifies where to write the generated document. It can be the path to a file or directory, or <b>-</b>. The last value causes the application to write the generated documented to <b>stdout</b>. <p>If the <i>output</i> does not exist then [file dirname $output] has to exist and must be a writable directory. The generated document will be written to a file in that directory, and the name of that file will be derived from the <i>inputfile</i>, the <i>format</i>, and the value given to option <b>-ext</b> (if present).</p> </dd> 
<dt>(path|handle) <i>format</i> (in)</dt> 
<dd>This argument specifies the formatting engine to use when processing the input, and thus the format of the generated document. See section <b>FORMATS</b> for the possibilities recognized by the application.</dd> 
<dt>path <i>inputfile</i> (in)</dt> 
<dd>This argument specifies the path to the file to process. It has to exist, must be readable, and written in <i>doctools</i> format.</dd>
</dl> 
<dl> 
<dt><b>dtplite</b> <b>validate</b> <i>inputfile</i></dt> 
<dd>This is a simpler form for use case [1]. The &quot;validate&quot; format generates no output at all, only syntax checks are performed. As such the specification of an output file or other options is not necessary and left out.</dd> 
<dt><b>dtplite</b> <b>-o</b> <i>output</i> ?options? <i>format</i> <i>inputdirectory</i></dt> 
<dd>This is the form for use case [2]. It differs from the form for use case [1] by having the input documents specified through a directory instead of a file. The other arguments are identical, except for <i>output</i>, which now has to be the path to an existing and writable directory. <p>The input documents are all files in <i>inputdirectory</i> or any of its subdirectories which were recognized by <b>fileutil::fileType</b> as containing text in <i>doctools</i> format.</p> </dd> 
<dt><b>dtplite</b> <b>-merge</b> <b>-o</b> <i>output</i> ?options? <i>format</i> <i>inputdirectory</i></dt> 
<dd>This is the form for use case [3]. The only difference to the form for use case [2] is the additional option <b>-merge</b>. <p>Each such call will merge the generated documents coming from processing the input documents under <i>inputdirectory</i> or any of its subdirectories to the files under <i>output</i>. In this manner it is possible to incrementally build the unified documentation for any number of packages. Note that it is necessary to run through all the packages twice to get fully correct cross-references (for formats supporting them).</p> </dd>
</dl> <h3>OPTIONS</h3>
<p>This section describes all the options available to the user of the application, with the exception of the options <b>-o</b> and <b>-merge</b>. These two were described already, in section <b>COMMAND LINE</b>.</p>
<dl> 
<dt><b>-exclude</b> string</dt> 
<dd>This option specifies an exclude (glob) pattern. Any files identified as manpages to process which match the exclude pattern are ignored. The option can be provided multiple times, each usage adding an additional pattern to the list of exclusions.</dd> 
<dt><b>-ext</b> string</dt> 
<dd>If the name of an output file has to be derived from the name of an input file it will use the name of the <i>format</i> as the extension by default. This option here will override this however, forcing it to use <i>string</i> as the file extension. This option is ignored if the name of the output file is fully specified through option <b>-o</b>. <p>When used multiple times only the last definition is relevant.</p> </dd> 
<dt><b>-header</b> file</dt> 
<dd>This option can be used if and only if the selected <i>format</i> provides an engine parameter named &quot;header&quot;. It takes the contents of the specified file and assign them to that parameter, for whatever use by the engine. The HTML engine will insert the text just after the tag <b>&lt;body&gt;</b>. If navigation buttons are present (see option <b>-nav</b> below), then the HTML generated for them is appended to the header data originating here before the final assignment to the parameter. <p>When used multiple times only the last definition is relevant.</p> </dd> 
<dt><b>-footer</b> file</dt> 
<dd>Like <b>-header</b>, except that: Any navigation buttons are ignored, the corresponding required engine parameter is named &quot;footer&quot;, and the data is inserted just before the tag <b>&lt;/body&gt;</b>. <p>When used multiple times only the last definition is relevant.</p> </dd> 
<dt><b>-style</b> file</dt> 
<dd>This option can be used if and only if the selected <i>format</i> provides an engine parameter named &quot;meta&quot;. When specified it will generate a piece of HTML code declaring the <i>file</i> as the stylesheet for the generated document and assign that to the parameter. The HTML engine will insert this inot the document, just after the tag <b>&lt;head&gt;</b>. <p>When processing an input directory the stylesheet file is copied into the output directory and the generated HTML will refer to the copy, to make the result more self-contained. When processing an input file we have no location to copy the stylesheet to and so just reference it as specified.</p> <p>When used multiple times only the last definition is relevant.</p> </dd> 
<dt><b>-toc</b> path</dt> 
<dd>This option specifies a doctoc file to use for the table of contents instead of generating our own. <p>When used multiple times only the last definition is relevant.</p> </dd> 
<dt><b>-pre+toc</b> label path|text</dt> 
 
<dt><b>-post+toc</b> label path|text</dt> 
<dd>This option specifies additional doctoc files (or texts) to use in the navigation bar. <p>Positioning and handling of multiple uses is like for options <b>-prenav</b> and <b>-postnav</b>, see below.</p> </dd> 
<dt><b>-nav</b> label url</dt> 
 
<dt><b>-prenav</b> label url</dt> 
<dd>Use this option to specify a navigation button with <i>label</i> to display and the <i>url</i> to link to. This option can be used if and only if the selected <i>format</i> provides an engine parameter named &quot;header&quot;. The HTML generated for this is appended to whatever data we got from option <b>-header</b> before it is inserted into the generated documents. <p>When used multiple times all definitions are collected and a navigation bar is created, with the first definition shown at the left edge and the last definition to the right.</p> <p>The url can be relative. In that case it is assumed to be relative to the main files (TOC and Keyword index), and will be transformed for all others to still link properly.</p> </dd> 
<dt><b>-postnav</b> label url</dt> 
<dd>Use this option to specify a navigation button with <i>label</i> to display and the <i>url</i> to link to. This option can be used if and only if the selected <i>format</i> provides an engine parameter named &quot;header&quot;. The HTML generated for this is appended to whatever data we got from option <b>-header</b> before it is inserted into the generated documents. <p>When used multiple times all definitions are collected and a navigation bar is created, with the last definition shown at the right edge and the first definition to the left.</p> <p>The url can be relative. In that case it is assumed to be relative to the main files (TOC and Keyword index), and will be transformed for all others to still link properly.</p> </dd>
</dl> <h3>FORMATS</h3>
<p>At first the <i>format</i> argument will be treated as a path to a tcl file containing the code for the requested formatting engine. The argument will be treated as the name of one of the predefined formats listed below if and only if the path does not exist.</p>
<p><i>Note a limitation</i>: If treating the format as path to the tcl script implementing the engine was sucessful, then this script has to implement not only the engine API for doctools, i.e. <i>doctools_api</i>, but for <i>doctoc_api</i> and <i>docidx_api</i> as well. Otherwise the generation of a table of contents and of a keyword index will fail.</p>
<p>List of predefined formats, i.e. as provided by the package <b>doctools</b>:</p>
<dl> 
<dt><b>nroff</b></dt> 
<dd>The processor generates *roff output, the standard format for unix manpages.</dd> 
<dt><b>html</b></dt> 
<dd>The processor generates HTML output, for usage in and display by web browsers. This engine is currently the only one providing the various engine parameters required for the additional customaization of the output.</dd> 
<dt><b>tmml</b></dt> 
<dd>The processor generates TMML output, the Tcl Manpage Markup Language, a derivative of XML.</dd> 
<dt><b>latex</b></dt> 
<dd>The processor generates LaTeX output.</dd> 
<dt><b>wiki</b></dt> 
<dd>The processor generates Wiki markup as understood by <b>wikit</b>.</dd> 
<dt><b>list</b></dt> 
<dd>The processor extracts the information provided by <b>manpage_begin</b>. This format is used internally to extract the meta data from which both table of contents and keyword index are derived from.</dd> 
<dt><b>null</b></dt> 
<dd>The processor does not generate any output. This is equivalent to <b>validate</b>.</dd>
</dl> <h3>DIRECTORY STRUCTURES</h3>
<p>In this section we describe the directory structures generated by the application under <i>output</i> when processing all documents in an <i>inputdirectory</i>. In other words, this is only relevant to the use cases [2] and [3].</p>
<dl> 
<dt>[2]</dt> 
<dd>The following directory structure is created when processing a single set of input documents. The file extension used is for output in HTML, but that is not relevant to the structure and was just used to have proper file names.</dd>
</dl> <pre>    output/
        toc.html
        index.html
        files/
            path/to/FOO.html
</pre> <dl> 
 
<dd>The last line in the example shows the document generated for a file FOO located at</dd>
</dl> <pre>    inputdirectory/path/to/FOO
</pre> <dl> 
<dt>[3]</dt> 
<dd>When merging many packages into a unified set of documents the generated directory structure is a bit deeper:</dd>
</dl> <pre>    output
        .toc
        .idx
        .tocdoc
        .idxdoc
        .xrf
        toc.html
        index.html
        FOO1/
            ...
        FOO2/
            toc.html
            files/
                path/to/BAR.html
</pre> <dl> 
 
<dd>Each of the directories FOO1, ... contains the documents generated for the package FOO1, ... and follows the structure shown for use case [2]. The only exception is that there is no per-package index. <p>The files &quot;<i>.toc</i>&quot;, &quot;<i>.idx</i>&quot;, and &quot;<i>.xrf</i>&quot; contain the internal status of the whole output and will be read and updated by the next invokation. Their contents will not be documented. Remove these files when all packages wanted for the output have been processed, i.e. when the output is complete.</p> <p>The files &quot;<i>.tocdoc</i>&quot;, and &quot;<i>.idxdoc</i>&quot;, are intermediate files in doctoc and docidx markup, respectively, containing the main table of contents and keyword index for the set of documents before their conversion to the chosen output format. They are left in place, i.e. not deleted, to serve as demonstrations of doctoc and docidx markup.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>docidx introduction, doctoc introduction, doctools introduction</p> <h2>KEYWORDS</h2>
<p>HTML, TMML, conversion, docidx, doctoc, doctools, manpage, markup, nroff</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004-2013 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
