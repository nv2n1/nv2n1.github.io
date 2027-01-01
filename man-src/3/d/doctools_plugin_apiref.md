---
title: "doctools_plugin_apiref(3)"
name: "doctools_plugin_apiref"
section: "3"
letter: "d"
url: "/docs/linux/man/3-doctools_plugin_apiref/"
description: "doctools_plugin_apiref – doctools plugin API reference"
---

<p>doctools_plugin_apiref – doctools plugin API reference</p> <h2>SYNOPSIS</h2>
<p>dt_copyright</p><p>dt_file</p><p>dt_mainfile</p><p>dt_fileid</p><p>dt_fmap symfname</p><p>dt_format</p><p>dt_imgdata key extensions</p><p>dt_imgdst key extensions</p><p>dt_imgsrc key extensions</p><p>dt_lnesting</p><p>dt_module</p><p>dt_read file</p><p>dt_source file</p><p>dt_user</p><p>ex_cappend text</p><p>ex_cget varname</p><p>ex_cis cname</p><p>ex_cname</p><p>ex_cpop cname</p><p>ex_cpush cname</p><p>ex_cset varname value</p><p>ex_lb ?newbracket?</p><p>ex_rb ?newbracket?</p><p>fmt_initialize</p><p>fmt_listvariables</p><p>fmt_numpasses</p><p>fmt_postprocess text</p><p>fmt_setup n</p><p>fmt_shutdown</p><p>fmt_varset varname text</p><p>fmt_plain_text text</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This document is intended for <i>plugin writers</i>, i.e. developers wishing to write a doctools <i>formatting engine</i> for some output format X.</p>
<p>It specifies the interaction between the <b>doctools</b> package and its plugins, i.e. the interface any doctools formatting engine has to comply with.</p>
<p>This document deals with version 1 of the interface.</p>
<p>A reader who is on the other hand more interested in the markup language itself should start with the <i>doctools language introduction</i> and proceed from there to the formal specifications, i.e. the <i>doctools language syntax</i> and the <i>doctools language command reference</i>.</p> <h2>OVERVIEW</h2>
<p>The API for a doctools formatting engine consists of two major sections.</p>
<p>On the one side we have a set of commands through which the plugin is able to query the frontend. These commands are provided by the frontend and linked into the plugin interpreter. Please see section <b>FRONTEND COMMANDS</b> for their detailed specification.</p>
<p>And on the other side the plugin has to provide its own set of commands which will then be called by the frontend in a specific sequence while processing input. They, again, fall into two categories, management and formatting. Please see section <b>PLUGIN COMMANDS</b> and its subsections for their detailed specification.</p> <h2>FRONTEND COMMANDS</h2>
<p>This section specifies the set of commands through which a plugin, also known as a doctools formatting engine, is able to query the frontend. These commands are provided by the frontend and linked into the plugin interpreter.</p>
<p>I.e. a doctools formatting engine can assume that all of the following commands are present when any of its own commands (as specified in section <b>PLUGIN COMMANDS</b>) are executed.</p>
<p>Beyond that it can also assume that it has full access to its own safe interpreter and thus is not able to damage the other parts of the processor, nor can it damage the filesystem. It is however able to either kill or hang the whole process, by exiting, or running an infinite loop.</p>
<p>Coming back to the imported commands, all the commands with prefix <i>dt_</i> provide limited access to specific parts of the frontend, whereas the commands with prefix <i>ex_</i> provide access to the state of the <b>textutil::expander</b> object which does the main parsing of the input within the frontend. These commands should not be except under very special circumstances.</p>
<dl> 
<dt><b>dt_copyright</b></dt> 
<dd>Query command. It returns a string containing the copyright information the doctools processor was configured with. The relevant option is <b>-copyright</b>).</dd> 
<dt><b>dt_file</b></dt> 
<dd>Query command. It returns the full path of the file containing the input currently processed by the engine. This may be an included file.</dd> 
<dt><b>dt_mainfile</b></dt> 
<dd>Query command. It returns the full path of the toplevel file containing the input currently processed by the engine.</dd> 
<dt><b>dt_fileid</b></dt> 
<dd>Query command. It returns the name of the file containing the input currently processed by the engine, without path, nor extension.</dd> 
<dt><b>dt_fmap</b> <i>symfname</i></dt> 
<dd>Query command. It returns the actual pathname to use in the output in place of the symbolic filename <i>symfname</i>. It will return the unchanged input if no mapping was established for <i>symfname</i>. <p>The required mappings are established with the method <b>map</b> of a frontend, as explained in section <b>OBJECT METHODS</b> of the documentation for the package <b>doctools</b>.</p> </dd> 
<dt><b>dt_format</b></dt> 
<dd>Query command. It returns the name of the format associated with the doctools formatting engine.</dd> 
<dt><b>dt_imgdata</b> <i>key</i> <i>extensions</i></dt> 
<dd>Query command. Access to the image map. Looks for an image recorded under the <i>key</i> and having on the specified <i>extension</i>. If a matching image is found its data is returned as the result of the command. Otherwise an empty string is returned.</dd> 
<dt><b>dt_imgdst</b> <i>key</i> <i>extensions</i></dt> 
<dd>Query command. Access to the image map. Looks for an image recorded under the <i>key</i> and having on the specified <i>extension</i>. If a matching image is found its destination path in the output is returned as the result of the command. Otherwise an empty string is returned.</dd> 
<dt><b>dt_imgsrc</b> <i>key</i> <i>extensions</i></dt> 
<dd>Query command. Access to the image map. Looks for an image recorded under the <i>key</i> and having on the specified <i>extension</i>. If a matching image is found its origin path is returned as the result of the command. Otherwise an empty string is returned.</dd> 
<dt><b>dt_lnesting</b></dt> 
<dd>Query command. It returns the number of lists currently open.</dd> 
<dt><b>dt_module</b></dt> 
<dd>Query command. It returns the name of the module the input currently processed belongs to.</dd> 
<dt><b>dt_read</b> <i>file</i></dt> 
<dd>Controlled filesystem access. Returns contents of <i>file</i> for whatever use desired by the plugin. Only files which are either in the same directory as the file containing the engine, or below it, can be loaded. Trying to load a file outside of this directory causes an error.</dd> 
<dt><b>dt_source</b> <i>file</i></dt> 
<dd>Controlled filesystem access. This command allows the doctools formatting engine to load additional Tcl code it may need. Only files which are either in the same directory as the file containing the engine, or below it, can be loaded. Trying to load a file outside of this directory causes an error.</dd> 
<dt><b>dt_user</b></dt> 
<dd>Query command. It returns the name of the current user as known to the tcl interpreter the frontend controlling the formatting engine resides in.</dd> 
<dt><b>ex_cappend</b> <i>text</i></dt> 
<dd>Appends a string to the output in the current context. This command should rarely be used by macros or application code.</dd> 
<dt><b>ex_cget</b> <i>varname</i></dt> 
<dd>Retrieves the value of variable <i>varname</i>, defined in the current context.</dd> 
<dt><b>ex_cis</b> <i>cname</i></dt> 
<dd>Determines whether or not the name of the current context is <i>cname</i>.</dd> 
<dt><b>ex_cname</b></dt> 
<dd>Returns the name of the current context.</dd> 
<dt><b>ex_cpop</b> <i>cname</i></dt> 
<dd>Pops a context from the context stack, returning all accumulated output in that context. The context must be named <i>cname</i>, or an error results.</dd> 
<dt><b>ex_cpush</b> <i>cname</i></dt> 
<dd>Pushes a context named <i>cname</i> onto the context stack. The context must be popped by <b>cpop</b> before expansion ends or an error results.</dd> 
<dt><b>ex_cset</b> <i>varname</i> <i>value</i></dt> 
<dd>Sets variable <i>varname</i> to <i>value</i> in the current context.</dd> 
<dt><b>ex_lb</b> ?<i>newbracket</i>?</dt> 
<dd>Returns the current value of the left macro expansion bracket; this is for use as or within a macro, when the bracket needs to be included in the output text. If <i>newbracket</i> is specified, it becomes the new bracket, and is returned.</dd> 
<dt><b>ex_rb</b> ?<i>newbracket</i>?</dt> 
<dd>Returns the current value of the right macro expansion bracket; this is for use as or within a macro, when the bracket needs to be included in the output text. If <i>newbracket</i> is specified, it becomes the new bracket, and is returned.</dd>
</dl> <h2>PLUGIN COMMANDS</h2>
<p>The plugin has to provide its own set of commands which will then be called by the frontend in a specific sequence while processing input. They fall into two categories, management and formatting. Their expected names, signatures, and responsibilities are specified in the following two subsections.</p> <h3>MANAGEMENT COMMANDS</h3>
<p>The management commands a plugin has to provide are used by the frontend to</p>
<dl> 
<dt>[1]</dt> 
<dd>initialize and shutdown the plugin</dd> 
<dt>[2]</dt> 
<dd>determine the number of passes it has to make over the input</dd> 
<dt>[3]</dt> 
<dd>initialize and shutdown each pass</dd> 
<dt>[4]</dt> 
<dd>query and initialize engine parameters</dd>
</dl>
<p>After the plugin has been loaded and the frontend commands are established the commands will be called in the following sequence:</p> <pre>    fmt_numpasses -&gt; n
    fmt_listvariables -&gt; vars
    fmt_varset var1 value1
    fmt_varset var2 value2
    ...
    fmt_varset varK valueK
    fmt_initialize
    fmt_setup 1
    ...
    fmt_setup 2
    ...
    ...
    fmt_setup n
    ...
    fmt_postprocess
    fmt_shutdown
    ...
</pre><p>I.e. first the number of passes and the set of available engine parameters is established, followed by calls setting the parameters. That second part is optional.</p><p>After that the plugin is initialized, the specified number of passes executed, the final result run through a global post processing step and at last the plugin is shutdown again. This can be followed by more conversions, restarting the sequence at <b>fmt_varset</b>.</p>
<p>In each of the passes, i.e. after the calls of <b>fmt_setup</b> the frontend will process the input and call the formatting commands as markup is encountered. This means that the sequence of formatting commands is determined by the grammar of the doctools markup language, as specified in the <i>doctools language syntax</i> specification.</p>
<p>A different way of looking at the sequence is:</p>
<ul> <li>First some basic parameters are determined.</li> <li>Then everything starting at the first <b>fmt_varset</b> to <b>fmt_shutdown</b> forms a <i>run</i>, the formatting of a single input. Each run can be followed by more.</li> <li>Embedded within each run we have one or more <i>passes</i>, each starting with <b>fmt_setup</b> and going until either the next <b>fmt_setup</b> or <b>fmt_postprocess</b> is reached. <p>If more than one pass is required to perform the formatting only the output of the last pass is relevant. The output of all the previous, preparatory passes is ignored.</p> </li>
</ul>
<p>The commands, their names, signatures, and responsibilities are, in detail:</p>
<dl> 
<dt><b>fmt_initialize</b></dt> 
<dd><i>Initialization/Shutdown</i>. This command is called at the beginning of every conversion run, as the first command of that run. Note that a run is not a pass, but may consist of multiple passes. It has to initialize the general state of the plugin, beyond the initialization done during the load. No return value is expected, and any returned value is ignored.</dd> 
<dt><b>fmt_listvariables</b></dt> 
<dd><i>Initialization/Shutdown</i> and <i>Engine parameters</i>. Second command is called after the plugin code has been loaded, i.e. immediately after <b>fmt_numpasses</b>. It has to return a list containing the names of the parameters the frontend can set to configure the engine. This list can be empty.</dd> 
<dt><b>fmt_numpasses</b></dt> 
<dd><i>Initialization/Shutdown</i> and <i>Pass management</i>. First command called after the plugin code has been loaded. No other command of the engine will be called before it. It has to return the number of passes this engine requires to fully process the input document. This value has to be an integer number greater or equal to one.</dd> 
<dt><b>fmt_postprocess</b> <i>text</i></dt> 
<dd><i>Initialization/Shutdown</i>. This command is called immediately after the last pass in a run. Its argument is the result of the conversion generated by that pass. It is provided to allow the engine to perform any global modifications of the generated document. If no post-processing is required for a specific format the command has to just return the argument. <p>Expected to return a value, the final result of formatting the input.</p> </dd> 
<dt><b>fmt_setup</b> <i>n</i></dt> 
<dd><i>Initialization/Shutdown</i> and <i>Pass management</i>. This command is called at the beginning of each pass over the input in a run. Its argument is the number of the pass which has begun. Passes are counted from <b>1</b> upward. The command has to set up the internal state of the plugin for this particular pass. No return value is expected, and any returned value is ignored.</dd> 
<dt><b>fmt_shutdown</b></dt> 
<dd><i>Initialization/Shutdown</i>. This command is called at the end of every conversion run. It is the last command called in a run. It has to clean up of all the run-specific state in the plugin. After the call the engine has to be in a state which allows the initiation of another run without fear that information from the last run is leaked into this new run. No return value is expected, and any returned value is ignored.</dd> 
<dt><b>fmt_varset</b> <i>varname</i> <i>text</i></dt> 
<dd><i>Engine parameters</i>. This command is called by the frontend to set an engine parameter to a particular value. The parameter to change is specified by <i>varname</i>, the value to set in <i>text</i>. <p>The command has to throw an error if an unknown <i>varname</i> is used. Only the names returned by <b>fmt_listvariables</b> have to be considered as known.</p> <p>The values of all engine parameters have to persist between passes and runs.</p> </dd>
</dl> <h3>FORMATTING COMMANDS</h3>
<p>The formatting commands have to implement the formatting for the output format, for all the markup commands of the doctools markup language, except <b>lb</b>, <b>rb</b>, <b>vset</b>, <b>include</b>, and <b>comment</b>. These exceptions are processed by the frontend and are never seen by the plugin. In return a command for the formatting of plain text has to be provided, something which has no markup in the input at all.</p>
<p>This means, that each of the 49 markup commands specified in the <i>doctools language command reference</i> and outside of the set of exceptions listed above has an equivalent formatting command which takes the same arguments as the markup command and whose name is the name of markup command with the prefix <i>fmt_</i> added to it.</p>
<p>All commands are expected to format their input in some way per the semantics specified in the command reference and to return whatever part of this that they deem necessary as their result, which will be added to the output.</p>
<p>To avoid essentially duplicating the command reference we do not list any of the command here and simply refer the reader to the <i>doctools language command reference</i> for their signature and description. The sole exception is the plain text formatter, which has no equivalent markup command.</p>
<p>The calling sequence of formatting commands is not as rigid as for the management commands, but determined by the grammar of the doctools markup language, as specified in the <i>doctools language syntax</i> specification.</p>
<dl> 
<dt><b>fmt_plain_text</b> <i>text</i></dt> 
<dd><i>No associated markup command</i>. <p>Called by the frontend for any plain text encountered in the input. It has to perform any and all special processing required for plain text.</p> <p>The formatted text is expected as the result of the command, and added to the output. If no special processing is required it has to simply return its argument without change.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>doctools, doctools_intro, doctools_lang_cmdref, doctools_lang_faq, doctools_lang_intro, doctools_lang_syntax</p> <h2>KEYWORDS</h2>
<p>document, formatter, formatting engine, manpage, markup, semantic markup</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007-2010 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
