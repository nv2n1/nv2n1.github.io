---
title: "doctoc(3)"
name: "doctoc"
section: "3"
letter: "d"
url: "/docs/linux/man/3-doctoc/"
description: "doctools::toc – doctoc – Processing tables of contents"
---

<p>doctools::toc – doctoc - Processing tables of contents</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require doctools::toc ?1.3.1?</p><p>::doctools::toc::new objectName ?-option value ...?</p><p>::doctools::toc::help</p><p>::doctools::toc::search path</p><p>objectName method ?arg arg ...?</p><p>objectName configure</p><p>objectName configure option</p><p>objectName configure -option value...</p><p>objectName cget -option</p><p>objectName destroy</p><p>objectName format text</p><p>objectName map symbolic actual</p><p>objectName parameters</p><p>objectName search path</p><p>objectName setparam name value</p><p>objectName warnings</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class for the creation of objects able to process and convert text written in the <i>doctoc</i> markup language into any output format X for which a <i>formatting engine</i> is available.</p>
<p>A reader interested in the markup language itself should start with the <i>doctoc language introduction</i> and proceed from there to the formal specifications, i.e. the <i>doctoc language syntax</i> and the <i>doctoc language command reference</i>.</p>
<p>If on the other hand the reader wishes to write her own formatting engine for some format, i.e. is a <i>plugin writer</i> then reading and understanding the <i>doctoc plugin API reference</i> is an absolute necessity, as that document specifies the interaction between this package and its plugins, i.e. the formatting engines, in detail.</p> <h2>PUBLIC API</h2> <h3>PACKAGE COMMANDS</h3>
<dl> 
<dt><b>::doctools::toc::new</b> <i>objectName</i> ?<b>-option</b> <i>value</i> ...?</dt> 
<dd>This command creates a new doctoc object with an associated Tcl command whose name is <i>objectName</i>. This <i>object</i> command is explained in full detail in the sections <b>OBJECT COMMAND</b> and <b>OBJECT METHODS</b>. The object command will be created under the current namespace if the <i>objectName</i> is not fully qualified, and in the specified namespace otherwise. <p>The options and their values coming after the name of the object are used to set the initial configuration of the object.</p> </dd> 
<dt><b>::doctools::toc::help</b></dt> 
<dd>This is a convenience command for applications wishing to provide their user with a short description of the available formatting commands and their meanings. It returns a string containing a standard help text.</dd> 
<dt><b>::doctools::toc::search</b> <i>path</i></dt> 
<dd>Whenever an object created by this the package has to map the name of a format to the file containing the code for its formatting engine it will search for the file in a number of directories stored in a list. See section <b>FORMAT MAPPING</b> for more explanations. <p>This list not only contains three default directories which are declared by the package itself, but is also extensible user of the package. This command is the means to do so. When given a <i>path</i> to an existing and readable directory it will prepend that directory to the list of directories to search. This means that the <i>path</i> added last is later searched through first.</p> <p>An error will be thrown if the <i>path</i> either does not exist, is not a directory, or is not readable.</p> </dd>
</dl> <h3>OBJECT COMMAND</h3>
<p>All commands created by <b>::doctools::toc::new</b> have the following general form and may be used to invoke various operations on their doctoc converter object.</p>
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
<dd>This method runs the <i>text</i> through the configured formatting engine and returns the generated string as its result. An error will be thrown if no <b>-format</b> was configured for the object. <p>The method assumes that the <i>text</i> is in <i>doctoc</i> format as specified in the companion document <i>doctoc_fmt</i>. Errors will be thrown otherwise.</p> </dd> 
<dt><i>objectName</i> <b>map</b> <i>symbolic</i> <i>actual</i></dt> 
<dd>This methods add one entry to the per-object mapping from <i>symbolic</i> filenames to the <i>actual</i> uris. The object just stores this mapping and makes it available to the configured formatting engine through the command <b>dt_fmap</b>. This command is described in more detail in the <i>doctoc plugin API reference</i> which specifies the interaction between the objects created by this package and toc formatting engines.</dd> 
<dt><i>objectName</i> <b>parameters</b></dt> 
<dd>This method returns a list containing the names of all engine parameters provided by the configured formatting engine. It will return an empty list if the object is not yet configured for a specific format.</dd> 
<dt><i>objectName</i> <b>search</b> <i>path</i></dt> 
<dd>This method extends the per-object list of paths searched for toc formatting engines. See also the command <b>::doctools::toc::search</b> on how to extend the per-package list of paths. Note that the path entered last will be searched first. For more details see section <b>FORMAT MAPPING</b>.</dd> 
<dt><i>objectName</i> <b>setparam</b> <i>name</i> <i>value</i></dt> 
<dd>This method sets the <i>name</i>d engine parameter to the specified <i>value</i>. It will throw an error if the object is either not yet configured for a specific format, or if the formatting engine for the configured format does not provide a parameter with the given <i>name</i>. The list of parameters provided by the configured formatting engine can be retrieved through the method <b>parameters</b>.</dd> 
<dt><i>objectName</i> <b>warnings</b></dt> 
<dd>This method returns a list containing all the warnings which were generated by the configured formatting engine during the last invocation of the method <b>format</b>.</dd>
</dl> <h3>OBJECT CONFIGURATION</h3>
<p>All doctoc objects understand the following configuration options:</p>
<dl> 
<dt><b>-file</b> <i>file</i></dt> 
<dd>The argument of this option is stored in the object and made available to the configured formatting engine through the command <b>dt_file</b>. This command is described in more detail in the companion document <i>doctoc_api</i> which specifies the API between the object and formatting engines. <p>The default value of this option is the empty string.</p> <p>The configured formatting engine should interpret the value as the name of the file containing the document which is currently processed.</p> </dd> 
<dt><b>-format</b> <i>text</i></dt> 
<dd>The argument of this option specifies the format to generate and by implication the formatting engine to use when converting text via the method <b>format</b>. Its default value is the empty string. The method <b>format</b> cannot be used if this option is not set to a valid value at least once. <p>The package will immediately try to map the given name to a file containing the code for a formatting engine generating that format. An error will be thrown if this mapping fails. In that case a previously configured format is left untouched.</p> <p>The section <b>FORMAT MAPPING</b> explains in detail how the package and object will look for engine implementations.</p> </dd>
</dl> <h3>FORMAT MAPPING</h3>
<p>The package and object will perform the following algorithm when trying to map a format name <i>foo</i> to a file containing an implementation of a formatting engine for <i>foo</i>:</p>
<dl> 
<dt>[1]</dt> 
<dd>If <i>foo</i> is the name of an existing file then this file is directly taken as the implementation.</dd> 
<dt>[2]</dt> 
<dd>If not, the list of per-object search paths is searched. For each directory in the list the package checks if that directory contains a file &quot;<i>toc.</i><i>foo</i>&quot;. If yes, then that file is taken as the implementation. <p>Note that this list of paths is initially empty and can be extended through the object method <b>search</b>.</p> </dd> 
<dt>[3]</dt> 
<dd>If not, the list of package paths is searched. For each directory in the list the package checks if that directory contains a file &quot;<i>toc.</i><i>foo</i>&quot;. If yes, then that file is taken as the implementation. <p>This list of paths can be extended through the command <b>::doctools::toc::search</b>. It contains initially one path, the subdirectory &quot;<i>mpformats</i>&quot; of the directory the package itself is located in. In other words, if the package implementation &quot;<i>doctoc.tcl</i>&quot; is installed in the directory &quot;<i>/usr/local/lib/tcllib/doctools</i>&quot; then it will by default search the directory &quot;<i>/usr/local/lib/tcllib/doctools/mpformats</i>&quot; for format implementations.</p> </dd> 
<dt>[4]</dt> 
<dd>The mapping fails.</dd>
</dl> <h2>PREDEFINED ENGINES</h2>
<p>The package provides predefined formatting engines for the following formats. Some of the formatting engines support engine parameters. These will be explicitly highlighted.</p>
<dl> 
<dt>html</dt> 
<dd>This engine generates HTML markup, for processing by web browsers and the like. This engine supports three parameters:</dd>
</dl> <dl> 
<dt>footer</dt> 
<dd>The value for this parameter has to be valid selfcontained HTML markup for the body section of a HTML document. The default value is the empty string. The value is inserted into the generated output just before the <b>&lt;/body&gt;</b> tag, closing the body of the generated HTML. <p>This can be used to insert boilerplate footer markup into the generated document.</p> </dd> 
<dt>header</dt> 
<dd>The value for this parameter has to be valid selfcontained HTML markup for the body section of a HTML document. The default value is the empty string. The value is inserted into the generated output just after the <b>&lt;body&gt;</b> tag, starting the body of the generated HTML. <p>This can be used to insert boilerplate header markup into the generated document.</p> </dd> 
<dt>meta</dt> 
<dd>The value for this parameter has to be valid selfcontained HTML markup for the header section of a HTML document. The default value is the empty string. The value is inserted into the generated output just after the <b>&lt;head&gt;</b> tag, starting the header section of the generated HTML. <p>This can be used to insert boilerplate meta data markup into the generated document, like references to a stylesheet, standard meta keywords, etc.</p> </dd>
</dl> 
<dl> 
<dt>latex</dt> 
<dd>This engine generates output suitable for the <b>latex</b> text processor coming out of the TeX world.</dd> 
<dt>list</dt> 
<dd>This engine retrieves version, section and title of the manpage from the document. As such it can be used to generate a directory listing for a set of manpages.</dd> 
<dt>markdown</dt> 
<dd>This engine generates <i>Markdown</i> markup.</dd> 
<dt>nroff</dt> 
<dd>This engine generates nroff output, for processing by <b>nroff</b>, or <b>groff</b>. The result will be standard man pages as they are known in the unix world.</dd> 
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
<p>doctoc_intro, doctoc_lang_cmdref, doctoc_lang_intro, doctoc_lang_syntax, doctoc_plugin_apiref</p> <h2>KEYWORDS</h2>
<p>HTML, TMML, conversion, doctoc, documentation, latex, manpage, markdown, markup, nroff, table of contents, toc, wiki</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2003-2019 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
