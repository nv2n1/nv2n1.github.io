---
title: "tcldocstrip(1)"
name: "tcldocstrip"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcldocstrip/"
description: "tcldocstrip – Tcl-based Docstrip Processor"
---

<p>tcldocstrip – Tcl-based Docstrip Processor</p> <h2>SYNOPSIS</h2>
<p>tcldocstrip output ?options? input ?guards?</p><p>tcldocstrip ?options? output (?options? input guards)...</p><p>tcldocstrip -guards input</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The application described by this document, <b>tcldocstrip</b>, is a relative of <b>docstrip</b>, a simple literate programming tool for LaTeX.</p>
<p><b>tcldocstrip</b> is based upon the package <b>docstrip</b>.</p> <h3>USE CASES</h3>
<p><b>tcldocstrip</b> was written with the following three use cases in mind.</p>
<dl> 
<dt>[1]</dt> 
<dd>Conversion of a single input file according to the listed guards into the stripped output. This handles the most simple case of a set of guards specifying a single document found in a single input file.</dd> 
<dt>[2]</dt> 
<dd>Stitching, or the assembly of an output from several sets of guards, in a specific order, and possibly from different files. This is the second common case. One document spread over several inputs, and/or spread over different guard sets.</dd> 
<dt>[3]</dt> 
<dd>Extraction and listing of all the unique guard expressions and guards used within a document to help a person which did not author the document in question in familiarizing itself with it.</dd>
</dl> <h3>COMMAND LINE</h3>
<dl> 
<dt><b>tcldocstrip</b> <i>output</i> ?options? <i>input</i> ?<i>guards</i>?</dt> 
<dd>This is the form for use case [1]. It converts the <i>input</i> file according to the specified <i>guards</i> and options. The result is written to the named <i>output</i> file. Usage of the string <b>-</b> as the name of the output signals that the result should be written to <b>stdout</b>. The guards are document-specific and have to be known to the caller. The <i>options</i> will be explained later, in section <b>OPTIONS</b>.</dd>
</dl> <dl> 
<dt>path <i>output</i> (in)</dt> 
<dd>This argument specifies where to write the generated document. It can be the path to a file or directory, or <b>-</b>. The last value causes the application to write the generated documented to <b>stdout</b>. <p>If the <i>output</i> does not exist then [file dirname $output] has to exist and must be a writable directory.</p> </dd> 
<dt>path <i>inputfile</i> (in)</dt> 
<dd>This argument specifies the path to the file to process. It has to exist, must be readable, and written in <i>docstrip</i> format.</dd>
</dl> 
<dl> 
<dt><b>tcldocstrip</b> ?options? <i>output</i> (?options? <i>input</i> <i>guards</i>)...</dt> 
<dd>This is the form for use case [2]. It differs from the form for use case [1] by the possibility of having options before the output file, which apply in general, and specifying more than one inputfile, each with its own set of input specific options and guards. <p>It extracts data from the various <i>input</i> files, according to the specified <i>options</i> and <i>guards</i>, and writes the result to the given <i>output</i>, in the order of their specification on the command line. Options specified before the output are global settings, whereas the options specified before each input are valid only just for this input file. Unspecified values are taken from the global settings, or defaults. As for form [1] using the string <b>-</b> as output causes the application to write to stdout. Using the string <b>.</b> for an input file signals that the last input file should be used again. This enables the assembly of the output from one input file using multiple and different sets of guards, without having to specify the full name of the file every time.</p> </dd> 
<dt><b>tcldocstrip</b> <b>-guards</b> <i>input</i></dt> 
<dd>This is the form for use case [3]. It determines the guards, and unique guard expressions used within the provided <i>input</i> document. The found strings are written to stdout, one string per line.</dd>
</dl> <h3>OPTIONS</h3>
<p>This section describes all the options available to the user of the application, with the exception of the option <b>-guards</b>. This option was described already, in section <b>COMMAND LINE</b>.</p>
<dl> 
<dt><b>-metaprefix</b> string</dt> 
<dd>This option is inherited from the command <b>docstrip::extract</b> provided by the package <b>docstrip</b>. <p>It specifies the string by which the '%%' prefix of a metacomment line will be replaced. Defaults to '%%'. For Tcl code this would typically be '#'.</p> </dd> 
<dt><b>-onerror</b> mode</dt> 
<dd>This option is inherited from the command <b>docstrip::extract</b> provided by the package <b>docstrip</b>. <p>It controls what will be done when a format error in the <i>text</i> being processed is detected. The settings are:</p> </dd>
</dl> <dl> 
<dt><b>ignore</b></dt> 
<dd>Just ignore the error; continue as if nothing happened.</dd> 
<dt><b>puts</b></dt> 
<dd>Write an error message to <b>stderr</b>, then continue processing.</dd> 
<dt><b>throw</b></dt> 
<dd>Throw an error. <b>::errorCode</b> is set to a list whose first element is <b>DOCSTRIP</b>, second element is the type of error, and third element is the line number where the error is detected. This is the default.</dd>
</dl> <dl> 
<dt><b>-trimlines</b> bool</dt> 
<dd>This option is inherited from the command <b>docstrip::extract</b> provided by the package <b>docstrip</b>. <p>Controls whether <i>spaces</i> at the end of a line should be trimmed away before the line is processed. Defaults to <b>true</b>.</p> </dd> 
<dt><b>-preamble</b> text</dt> 
 
<dt><b>-postamble</b> text</dt> 
 
<dt><b>-nopreamble</b></dt> 
 
<dt><b>-nopostamble</b></dt> 
<dd>The -no*amble options deactivate file pre- and postambles altogether, whereas the -*amble options specify the <i>user</i> part of the file pre- and postambles. This part can be empty, in that case only the standard parts are shown. This is the default. <p>Preambles, when active, are written before the actual content of a generated file. In the same manner postambles are, when active, written after the actual content of a generated file.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>docstrip</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>docstrip</p> <h2>KEYWORDS</h2>
<p>\.dtx, LaTeX, conversion, docstrip, documentation, literate programming, markup, source</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
