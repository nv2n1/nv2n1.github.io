---
title: "doctools(3)"
name: "doctools"
section: "3"
letter: "d"
url: "/docs/linux/man/3-doctools/"
description: "doctools – doctools - Processing documents"
---

<p>doctools – doctools - Processing documents</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require doctools ?1.6.1?</p><p>::doctools::new objectName ?option value...?</p><p>::doctools::help</p><p>::doctools::search path</p><p>objectName method ?arg arg ...?</p><p>objectName configure</p><p>objectName configure option</p><p>objectName configure -option value...</p><p>objectName cget -option</p><p>objectName destroy</p><p>objectName format text</p><p>objectName map symbolic actual</p><p>objectName parameters</p><p>objectName search path</p><p>objectName setparam name value</p><p>objectName warnings</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class for the creation of objects able to process and convert text written in the <i>doctools</i> markup language into any output format X for which a <i>formatting engine</i> is available.</p>
<p>A reader interested in the markup language itself should start with the <i>doctools language introduction</i> and proceed from there to the formal specifications, i.e. the <i>doctools language syntax</i> and the <i>doctools language command reference</i>.</p>
<p>If on the other hand the reader wishes to write her own formatting engine for some format, i.e. is a <i>plugin writer</i> then reading and understanding the <i>doctools plugin API reference</i> is an absolute necessity, as that document specifies the interaction between this package and its plugins, i.e. the formatting engines, in detail.</p> <h2>PUBLIC API</h2> <h3>PACKAGE COMMANDS</h3>
<dl> 
<dt><b>::doctools::new</b> <i>objectName</i> ?<i>option value</i>...?</dt> 
<dd>This command creates a new doctools object with an associated Tcl command whose name is <i>objectName</i>. This <i>object</i> command is explained in full detail in the sections <b>OBJECT COMMAND</b> and <b>OBJECT METHODS</b>. The object command will be created under the current namespace if the <i>objectName</i> is not fully qualified, and in the specified namespace otherwise. <p>The options and their values coming after the name of the object are used to set the initial configuration of the object.</p> </dd> 
<dt><b>::doctools::help</b></dt> 
<dd>This is a convenience command for applications wishing to provide their user with a short description of the available formatting commands and their meanings. It returns a string containing a standard help text.</dd> 
<dt><b>::doctools::search</b> <i>path</i></dt> 
<dd>Whenever an object created by this the package has to map the name of a format to the file containing the code for its formatting engine it will search for the file in a number of directories stored in a list. See section <b>FORMAT MAPPING</b> for more explanations. <p>This list not only contains three default directories which are declared by the package itself, but is also extensible user of the package. This command is the means to do so. When given a <i>path</i> to an existing and readable directory it will prepend that directory to the list of directories to search. This means that the <i>path</i> added last is later searched through first.</p> <p>An error will be thrown if the <i>path</i> either does not exist, is not a directory, or is not readable.</p> </dd>
</dl> <h3>OBJECT COMMAND</h3>
<p>All commands created by <b>::doctools::new</b> have the following general form and may be used to invoke various operations on their doctools converter object.</p>
<dl> 
<dt><b>objectName</b> <b>method</b> ?<i>arg arg ...</i>?</dt> 
<dd>The method <b>method</b> and its <i>arg</i>'uments determine the exact behavior of the command. See section <b>OBJECT METHODS</b> for the detailed specifications.</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt><i>objectName</i> <b>configure</b></dt> 
<dd>The method returns a list of all known options and their current values when called without any arguments.</dd> 
<dt><i>objectName</i> <b>configure</b> <i>option</i></dt> 
<dd>The method behaves like the method <b>cget</b> when called with a single argument and returns the value of the option specified by said argument.</dd> 
<dt><i>objectName</i> <b>configure</b> <b>-option</b> <i>value</i>...</dt> 
<dd>The method reconfigures the specified <b>option</b>s of the object, setting them to the associated <i>value</i>s, when called with an even number of arguments, at least two. <p>The legal options are described in the section <b>OBJECT CONFIGURATION</b>.</p> </dd> 
<dt><i>objectName</i> <b>cget</b> <b>-option</b></dt> 
<dd>This method expects a legal configuration option as argument and will return the current value of that option for the object the method was invoked for. <p>The legal configuration options are described in section <b>OBJECT CONFIGURATION</b>.</p> </dd> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the object it is invoked for.</dd> 
<dt><i>objectName</i> <b>format</b> <i>text</i></dt> 
<dd>This method runs the <i>text</i> through the configured formatting engine and returns the generated string as its result. An error will be thrown if no <b>-format</b> was configured for the object. <p>The method assumes that the <i>text</i> is in <i>doctools</i> format as specified in the companion document <i>doctools_fmt</i>. Errors will be thrown otherwise.</p> </dd> 
<dt><i>objectName</i> <b>map</b> <i>symbolic</i> <i>actual</i></dt> 
<dd>This methods add one entry to the per-object mapping from <i>symbolic</i> filenames to the <i>actual</i> uris. The object just stores this mapping and makes it available to the configured formatting engine through the command <b>dt_fmap</b>. This command is described in more detail in the <i>doctools plugin API reference</i> which specifies the interaction between the objects created by this package and doctools formatting engines.</dd> 
<dt><i>objectName</i> <b>parameters</b></dt> 
<dd>This method returns a list containing the names of all engine parameters provided by the configured formatting engine. It will return an empty list if the object is not yet configured for a specific format.</dd> 
<dt><i>objectName</i> <b>search</b> <i>path</i></dt> 
<dd>This method extends the per-object list of paths searched for doctools formatting engines. See also the command <b>::doctools::search</b> on how to extend the per-package list of paths. Note that the path entered last will be searched first. For more details see section <b>FORMAT MAPPING</b>.</dd> 
<dt><i>objectName</i> <b>setparam</b> <i>name</i> <i>value</i></dt> 
<dd>This method sets the <i>name</i>d engine parameter to the specified <i>value</i>. It will throw an error if the object is either not yet configured for a specific format, or if the formatting engine for the configured format does not provide a parameter with the given <i>name</i>. The list of parameters provided by the configured formatting engine can be retrieved through the method <b>parameters</b>.</dd> 
<dt><i>objectName</i> <b>warnings</b></dt> 
<dd>This method returns a list containing all the warnings which were generated by the configured formatting engine during the last invocation of the method <b>format</b>.</dd>
</dl> <h3>OBJECT CONFIGURATION</h3>
<p>All doctools objects understand the following configuration options:</p>
<dl> 
<dt><b>-file</b> <i>file</i></dt> 
<dd>The argument of this option is stored in the object and made available to the configured formatting engine through the commands <b>dt_file</b> and <b>dt_mainfile</b>. These commands are described in more detail in the companion document <i>doctools_api</i> which specifies the API between the object and formatting engines. <p>The default value of this option is the empty string.</p> <p>The configured formatting engine should interpret the value as the name of the file containing the document which is currently processed.</p> </dd> 
<dt><b>-ibase</b> <i>file</i></dt> 
<dd>The argument of this option is stored in the object and used as the base path for resolution of relative include paths. If this option is not set (empty string) the value of <b>-file</b> is used instead. <p>Note that <b>-file</b> and <b>-ibase</b>, while similar looking, are actually very different. The value of <b>-file</b> is used by some engines for the generation of proper relative references between output documents (HTML). As such this is a <i>destination</i> path. The <b>-ibase</b> on the other hand is used to resolve relative include paths, and as such deals with <i>source</i> paths.</p> <p>The default value of this option is the empty string.</p> </dd> 
<dt><b>-module</b> <i>text</i></dt> 
<dd>The argument of this option is stored in the object and made available to the configured formatting engine through the command <b>dt_module</b>. This command is described in more detail in the companion document <i>doctools_api</i> which specifies the API between the object and formatting engines. <p>The default value of this option is the empty string.</p> <p>The configured formatting engine should interpret the value as the name of the module the file containing the document which is currently processed belongs to.</p> </dd> 
<dt><b>-format</b> <i>text</i></dt> 
<dd>The argument of this option specifies the format to generate and by implication the formatting engine to use when converting text via the method <b>format</b>. Its default value is the empty string. The method <b>format</b> cannot be used if this option is not set to a valid value at least once. <p>The package will immediately try to map the given name to a file containing the code for a formatting engine generating that format. An error will be thrown if this mapping fails. In that case a previously configured format is left untouched.</p> <p>The section <b>FORMAT MAPPING</b> explains in detail how the package and object will look for engine implementations.</p> </dd> 
<dt><b>-deprecated</b> <i>boolean</i></dt> 
<dd>This option is a boolean flag. The object will generate warnings if this flag is set and the text given to method <b>format</b> contains the deprecated markup command <b>strong</b>. Its default value is <b>FALSE</b>. In other words, no warnings will be generated.</dd> 
<dt><b>-copyright</b> <i>text</i></dt> 
<dd>The argument of this option is stored in the object and made available to the configured formatting engine through the command <b>dt_copyright</b>. This command is described in more detail in the companion document <i>doctools_api</i> which specifies the API between the object and formatting engines. <p>The default value of this option is the empty string.</p> <p>The configured formatting engine should interpret the value as a copyright assignment for the document which is currently processed, or the package described by it.</p> <p>This information must be used if and only if the engine is unable to find any copyright assignments within the document itself. Such are specified by the formatting command <b>copyright</b>. This command is described in more detail in the companion document <i>doctools_fmt</i> which specifies the <i>doctools</i> format itself.</p> </dd>
</dl> <h3>FORMAT MAPPING</h3>
<p>The package and object will perform the following algorithm when trying to map a format name <i>foo</i> to a file containing an implementation of a formatting engine for <i>foo</i>:</p>
<dl> 
<dt>[1]</dt> 
<dd>If <i>foo</i> is the name of an existing file then this file is directly taken as the implementation.</dd> 
<dt>[2]</dt> 
<dd>If not, the list of per-object search paths is searched. For each directory in the list the package checks if that directory contains a file &quot;<i>fmt.</i><i>foo</i>&quot;. If yes, then that file is taken as the implementation. <p>Note that this list of paths is initially empty and can be extended through the object method <b>search</b>.</p> </dd> 
<dt>[3]</dt> 
<dd>If not, the list of package paths is searched. For each directory in the list the package checks if that directory contains a file &quot;<i>fmt.</i><i>foo</i>&quot;. If yes, then that file is taken as the implementation. <p>This list of paths can be extended through the command <b>::doctools::search</b>. It contains initially one path, the subdirectory &quot;<i>mpformats</i>&quot; of the directory the package itself is located in. In other words, if the package implementation &quot;<i>doctools.tcl</i>&quot; is installed in the directory &quot;<i>/usr/local/lib/tcllib/doctools</i>&quot; then it will by default search the directory &quot;<i>/usr/local/lib/tcllib/doctools/mpformats</i>&quot; for format implementations.</p> </dd> 
<dt>[4]</dt> 
<dd>The mapping fails.</dd>
</dl> <h2>PREDEFINED ENGINES</h2>
<p>The package provides predefined engines for the following formats. Some of the engines support parameters. These will be explained below as well.</p>
<dl> 
<dt>html</dt> 
<dd>This engine generates HTML markup, for processing by web browsers and the like. This engine supports four parameters:</dd>
</dl> <dl> 
<dt>footer</dt> 
<dd>The value for this parameter has to be valid selfcontained HTML markup for the body section of a HTML document. The default value is the empty string. The value is inserted into the generated output just before the <b>&lt;/body&gt;</b> tag, closing the body of the generated HTML. <p>This can be used to insert boilerplate footer markup into the generated document.</p> </dd> 
<dt>header</dt> 
<dd>The value for this parameter has to be valid selfcontained HTML markup for the body section of a HTML document. The default value is the empty string. The value is inserted into the generated output just after the <b>&lt;body&gt;</b> tag, starting the body of the generated HTML. <p>This can be used to insert boilerplate header markup into the generated document.</p> </dd> 
<dt>meta</dt> 
<dd>The value for this parameter has to be valid selfcontained HTML markup for the header section of a HTML document. The default value is the empty string. The value is inserted into the generated output just after the <b>&lt;head&gt;</b> tag, starting the header section of the generated HTML. <p>This can be used to insert boilerplate meta data markup into the generated document, like references to a stylesheet, standard meta keywords, etc.</p> </dd> 
<dt>xref</dt> 
<dd>The value for this parameter has to be a list of triples specifying cross-reference information. This information is used by the engine to create more hyperlinks. Each triple is a list containing a pattern, symbolic filename and fragment reference, in this order. If a pattern is specified multiple times the last occurrence of the pattern will be used. <p>The engine will consult the xref database when encountering specific commands and will create a link if the relevant text matches one of the patterns. No link will be created if no match was found. The link will go to the uri <b>file#fragment</b> listed in the relevant triple, after conversion of the symbolic file name to the actual uri via <b>dt_fmap</b> (see the <i>doctools plugin API reference</i>). This file-to-uri mapping was build by calls to the method <b>map</b> of the doctools object (See section <b>OBJECT METHODS</b>).</p> <p>The following formatting commands will consult the xref database:</p> </dd>
</dl> <dl> 
<dt><b>cmd</b> <i>word</i></dt> 
<dd>The command will look for the patterns <b>sa,</b><i>word</i>, and <i>word</i>, in this order. If this fails if it will convert <i>word</i> to all lowercase and try again.</dd> 
<dt><b>syscmd</b> <i>word</i></dt> 
<dd>The command will look for the patterns <b>sa,</b><i>word</i>, and <i>word</i>, in this order. If this fails if it will convert <i>word</i> to all lowercase and try again.</dd> 
<dt><b>term</b> <i>word</i></dt> 
<dd>The command will look for the patterns <b>kw,</b><i>word</i>, <b>sa,</b><i>word</i>, and <i>word</i>, in this order. If this fails if it will convert <i>word</i> to all lowercase and try again.</dd> 
<dt><b>package</b> <i>word</i></dt> 
<dd>The command will look for the patterns <b>sa,</b><i>word</i>, <b>kw,</b><i>word</i>, and <i>word</i>, in this order. If this fails if it will convert <i>word</i> to all lowercase and try again.</dd> 
<dt><b>see_also</b> <i>word</i>...</dt> 
<dd>The command will look for the patterns <b>sa,</b><i>word</i>, and <i>word</i>, in this order, for each <i>word</i> given to the command. If this fails if it will convert <i>word</i> to all lowercase and try again.</dd> 
<dt><b>keywords</b> <i>word</i>...</dt> 
<dd>The command will look for the patterns <b>kw,</b><i>word</i>, and <i>word</i>, in this order, for each <i>word</i> given to the command. If this fails if it will convert <i>word</i> to all lowercase and try again.</dd>
</dl> 
<dl> 
<dt>latex</dt> 
<dd>This engine generates output suitable for the <b>latex</b> text processor coming out of the TeX world.</dd> 
<dt>list</dt> 
<dd>This engine retrieves version, section and title of the manpage from the document. As such it can be used to generate a directory listing for a set of manpages.</dd> 
<dt>nroff</dt> 
<dd>This engine generates nroff output, for processing by <b>nroff</b>, or <b>groff</b>. The result will be standard man pages as they are known in the unix world.</dd> 
<dt>markdown</dt> 
<dd>This engine generates <i>Markdown</i> markup. This engine supports two parameters:</dd>
</dl> <dl> 
<dt>header</dt> 
<dd>The value for this parameter has to be valid selfcontained markdown markup for the body section of a markdown document. The default value is the empty string. The value is inserted into the generated output just before the table of contents. <p>This can be used to insert boilerplate header markup into the generated document.</p> </dd> 
<dt>xref</dt> 
<dd>The value for this parameter has to be a list of triples specifying cross-reference information. <p>The full details of expected syntax and engine-internal use are explained above for the <i>html</i> engine.</p> </dd>
</dl> 
<dl> 
<dt>null</dt> 
<dd>This engine generates no outout at all. This can be used if one just wants to validate some input.</dd> 
<dt>tmml</dt> 
<dd>This engine generates TMML markup as specified by Joe English. The Tcl Manpage Markup Language is a derivate of XML.</dd> 
<dt>wiki</dt> 
<dd>This engine generates Wiki markup as understood by Jean Claude Wippler's <b>wikit</b> application.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>doctools_intro, doctools_lang_cmdref, doctools_lang_intro, doctools_lang_syntax, doctools_plugin_apiref</p> <h2>KEYWORDS</h2>
<p>HTML, TMML, conversion, documentation, manpage, markdown, markup, nroff</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2003-2024 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
