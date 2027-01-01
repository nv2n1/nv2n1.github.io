---
title: "page(1)"
name: "page"
section: "1"
letter: "p"
url: "/docs/linux/man/1-page/"
description: "page – Parser Generator"
---

<p>page – Parser Generator</p> <h2>SYNOPSIS</h2>
<p>page ?options...? ?input ?output??</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The application described by this document, <b>page</b>, is actually not just a parser generator, as the name implies, but a generic tool for the execution of arbitrary transformations on texts.</p>
<p>Its genericity comes through the use of <i>plugins</i> for reading, transforming, and writing data, and the predefined set of plugins provided by Tcllib is for the generation of memoizing recursive descent parsers (aka <i>packrat parsers</i>) from grammar specifications (<i>Parsing Expression Grammars</i>).</p>
<p><b>page</b> is written on top of the package <b>page::pluginmgr</b>, wrapping its functionality into a command line based application. All the other <b>page::*</b> packages are plugin and/or supporting packages for the generation of parsers. The parsers themselves are based on the packages <b>grammar::peg</b>, <b>grammar::peg::interp</b>, and <b>grammar::mengine</b>.</p> <h3>COMMAND LINE</h3>
<dl> 
<dt><b>page</b> ?<i>options</i>...? ?<i>input</i> ?<i>output</i>??</dt> 
<dd>This is general form for calling <b>page</b>. The application will read the contents of the file <i>input</i>, process them under the control of the specified <i>options</i>, and then write the result to the file <i>output</i>. <p>If <i>input</i> is the string <b>-</b> the data to process will be read from <b>stdin</b> instead of a file. Analogously the result will be written to <b>stdout</b> instead of a file if <i>output</i> is the string <b>-</b>. A missing output or input specification causes the application to assume <b>-</b>.</p> <p>The detailed specifications of the recognized <i>options</i> are provided in section <b>OPTIONS</b>.</p> </dd>
</dl> <dl> 
<dt>path <i>input</i> (in)</dt> 
<dd>This argument specifies the path to the file to be processed by the application, or <b>-</b>. The last value causes the application to read the text from <b>stdin</b>. Otherwise it has to exist, and be readable. If the argument is missing <b>-</b> is assumed.</dd> 
<dt>path <i>output</i> (in)</dt> 
<dd>This argument specifies where to write the generated text. It can be the path to a file, or <b>-</b>. The last value causes the application to write the generated documented to <b>stdout</b>. <p>If the file <i>output</i> does not exist then [file dirname $output] has to exist and must be a writable directory, as the application will create the fileto write to.</p> <p>If the argument is missing <b>-</b> is assumed.</p> </dd>
</dl> <h3>OPERATION</h3>
<p>... reading ... transforming ... writing - plugins - pipeline ...</p> <h3>OPTIONS</h3>
<p>This section describes all the options available to the user of the application. Options are always processed in order. I.e. of both <b>--help</b> and <b>--version</b> are specified the option encountered first has precedence.</p>
<p>Unknown options specified before any of the options <b>-rd</b>, <b>-wr</b>, or <b>-tr</b> will cause processing to abort with an error. Unknown options coming in between these options, or after the last of them are assumed to always take a single argument and are associated with the last plugin option coming before them. They will be checked after all the relevant plugins, and thus the options they understand, are known. I.e. such unknown options cause error if and only if the plugin option they are associated with does not understand them, and was not superceded by a plugin option coming after.</p>
<p>Default options are used if and only if the command line did not contain any options at all. They will set the application up as a PEG-based parser generator. The exact list of options is</p>
 <pre>-c peg</pre> <p>And now the recognized options and their arguments, if they have any:</p>
<dl> 
<dt><b>--help</b></dt> 
 
<dt><b>-h</b></dt> 
 
<dt><b>-?</b></dt> 
<dd>When one of these options is found on the command line all arguments coming before or after are ignored. The application will print a short description of the recognized options and exit.</dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-V</b></dt> 
<dd>When one of these options is found on the command line all arguments coming before or after are ignored. The application will print its own revision and exit.</dd> 
<dt><b>-P</b></dt> 
<dd>This option signals the application to activate visual feedback while reading the input.</dd> 
<dt><b>-T</b></dt> 
<dd>This option signals the application to collect statistics while reading the input and to print them after reading has completed, before processing started.</dd> 
<dt><b>-D</b></dt> 
<dd>This option signals the application to activate logging in the Safe base, for the debugging of problems with plugins.</dd> 
<dt><b>-r</b> parser</dt> 
 
<dt><b>-rd</b> parser</dt> 
 
<dt><b>--reader</b> parser</dt> 
<dd>These options specify the plugin the application has to use for reading the <i>input</i>. If the options are used multiple times the last one will be used.</dd> 
<dt><b>-w</b> generator</dt> 
 
<dt><b>-wr</b> generator</dt> 
 
<dt><b>--writer</b> generator</dt> 
<dd>These options specify the plugin the application has to use for generating and writing the final <i>output</i>. If the options are used multiple times the last one will be used.</dd> 
<dt><b>-t</b> process</dt> 
 
<dt><b>-tr</b> process</dt> 
 
<dt><b>--transform</b> process</dt> 
<dd>These options specify a plugin to run on the input. In contrast to readers and writers each use will <i>not</i> supersede previous uses, but add each chosen plugin to a list of transformations, either at the front, or the end, per the last seen use of either option <b>-p</b> or <b>-a</b>. The initial default is to append the new transformations.</dd> 
<dt><b>-a</b></dt> 
 
<dt><b>--append</b></dt> 
<dd>These options signal the application that all following transformations should be added at the end of the list of transformations.</dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--prepend</b></dt> 
<dd>These options signal the application that all following transformations should be added at the beginning of the list of transformations.</dd> 
<dt><b>--reset</b></dt> 
<dd>This option signals the application to clear the list of transformations. This is necessary to wipe out the default transformations used.</dd> 
<dt><b>-c</b> file</dt> 
 
<dt><b>--configuration</b> file</dt> 
<dd>This option causes the application to load a configuration file and/or plugin. This is a plugin which in essence provides a pre-defined set of commandline options. They are processed exactly as if they have been specified in place of the option and its arguments. This means that unknown options found at the beginning of the configuration file are associated with the last plugin, even if that plugin was specified before the configuration file itself. Conversely, unknown options coming after the configuration file can be associated with a plugin specified in the file. <p>If the argument is a file which cannot be loaded as a plugin the application will assume that its contents are a list of options and their arguments, separated by space, tabs, and newlines. Options and argumentes containing spaces can be quoted via double-quotes (&quot;) and quotes ('). The quote character can be specified within in a quoted string by doubling it. Newlines in a quoted string are accepted as is.</p> </dd>
</dl> <h3>PLUGINS</h3>
<p><b>page</b> makes use of four different types of plugins, namely: readers, writers, transformations, and configurations. Here we provide only a basic introduction on how to use them from <b>page</b>. The exact APIs provided to and expected from the plugins can be found in the documentation for <b>page::pluginmgr</b>, for those who wish to write their own plugins.</p>
<p>Plugins are specified as arguments to the options <b>-r</b>, <b>-w</b>, <b>-t</b>, <b>-c</b>, and their equivalent longer forms. See the section <b>OPTIONS</b> for reference.</p>
<p>Each such argument will be first treated as the name of a file and this file is loaded as the plugin. If however there is no file with that name, then it will be translated into the name of a package, and this package is then loaded. For each type of plugins the package management searches not only the regular paths, but a set application- and type-specific paths as well. Please see the section <b>PLUGIN LOCATIONS</b> for a listing of all paths and their sources.</p>
<dl> 
<dt><b>-c</b> <i>name</i></dt> 
<dd>Configurations. The name of the package for the plugin <i>name</i> is &quot;page::config::<i>name</i>&quot;. <p>We have one predefined plugin:</p> </dd>
</dl> <dl> 
<dt><i>peg</i></dt> 
<dd>It sets the application up as a parser generator accepting parsing expression grammars and writing a packrat parser in Tcl. The actual arguments it specifies are:  </dd>
</dl> <pre>	--reset
	--append
	--reader    peg
	--transform reach
	--transform use
	--writer    me
</pre>  <dl> 
<dt><b>-r</b> <i>name</i></dt> 
<dd>Readers. The name of the package for the plugin <i>name</i> is &quot;page::reader::<i>name</i>&quot;. <p>We have five predefined plugins:</p> </dd>
</dl> <dl> 
<dt><i>peg</i></dt> 
<dd>Interprets the input as a parsing expression grammar (<i>PEG</i>) and generates a tree representation for it. Both the syntax of PEGs and the structure of the tree representation are explained in their own manpages.</dd> 
<dt><i>hb</i></dt> 
<dd>Interprets the input as Tcl code as generated by the writer plugin <i>hb</i> and generates its tree representation.</dd> 
<dt><i>ser</i></dt> 
<dd>Interprets the input as the serialization of a PEG, as generated by the writer plugin <i>ser</i>, using the package <b>grammar::peg</b>.</dd> 
<dt><i>lemon</i></dt> 
<dd>Interprets the input as a grammar specification as understood by Richard Hipp's <i>LEMON</i> parser generator and generates a tree representation for it. Both the input syntax and the structure of the tree representation are explained in their own manpages.</dd> 
<dt><i>treeser</i></dt> 
<dd>Interprets the input as the serialization of a <b>struct::tree</b>. It is validated as such, but nothing else. It is <i>not</i> assumed to be the tree representation of a grammar.</dd>
</dl> <dl> 
<dt><b>-w</b> <i>name</i></dt> 
<dd>Writers. The name of the package for the plugin <i>name</i> is &quot;page::writer::<i>name</i>&quot;. <p>We have eight predefined plugins:</p> </dd>
</dl> <dl> 
<dt><i>identity</i></dt> 
<dd>Simply writes the incoming data as it is, without making any changes. This is good for inspecting the raw result of a reader or transformation.</dd> 
<dt><i>null</i></dt> 
<dd>Generates nothing, and ignores the incoming data structure.</dd> 
<dt><i>tree</i></dt> 
<dd>Assumes that the incoming data structure is a <b>struct::tree</b> and generates an indented textual representation of all nodes, their parental relationships, and their attribute information.</dd> 
<dt><i>peg</i></dt> 
<dd>Assumes that the incoming data structure is a tree representation of a <i>PEG</i> or other other grammar and writes it out as a PEG. The result is nicely formatted and partially simplified (strings as sequences of characters). A pretty printer in essence, but can also be used to obtain a canonical representation of the input grammar.</dd> 
<dt><i>tpc</i></dt> 
<dd>Assumes that the incoming data structure is a tree representation of a <i>PEG</i> or other other grammar and writes out Tcl code defining a package which defines a <b>grammar::peg</b> object containing the grammar when it is loaded into an interpreter.</dd> 
<dt><i>hb</i></dt> 
<dd>This is like the writer plugin <i>tpc</i>, but it writes only the statements which define stat expression and grammar rules. The code making the result a package is left out.</dd> 
<dt><i>ser</i></dt> 
<dd>Assumes that the incoming data structure is a tree representation of a <i>PEG</i> or other other grammar, transforms it internally into a <b>grammar::peg</b> object and writes out its serialization.</dd> 
<dt><i>me</i></dt> 
<dd>Assumes that the incoming data structure is a tree representation of a <i>PEG</i> or other other grammar and writes out Tcl code defining a package which implements a memoizing recursive descent parser based on the match engine (ME) provided by the package <b>grammar::mengine</b>.</dd>
</dl> <dl> 
<dt><b>-t</b> <i>name</i></dt> 
<dd>Transformers. The name of the package for the plugin <i>name</i> is &quot;page::transform::<i>name</i>&quot;. <p>We have two predefined plugins:</p> </dd>
</dl> <dl> 
<dt><i>reach</i></dt> 
<dd>Assumes that the incoming data structure is a tree representation of a <i>PEG</i> or other other grammar. It determines which nonterminal symbols and rules are reachable from start-symbol/expression. All nonterminal symbols which were not reached are removed.</dd> 
<dt><i>use</i></dt> 
<dd>Assumes that the incoming data structure is a tree representation of a <i>PEG</i> or other other grammar. It determines which nonterminal symbols and rules are able to generate a <i>finite</i> sequences of terminal symbols (in the sense for a Context Free Grammar). All nonterminal symbols which were not deemed useful in this sense are removed.</dd>
</dl> <h3>PLUGIN LOCATIONS</h3>
<p>The application-specific paths searched by <b>page</b> either are, or come from:</p>
<dl> 
<dt>[1]</dt> 
<dd>The directory &quot;<i>~/.page/plugin</i>&quot;</dd> 
<dt>[2]</dt> 
<dd>The environment variable <i>PAGE_PLUGINS</i></dd> 
<dt>[3]</dt> 
<dd>The registry entry <i>HKEY_LOCAL_MACHINE\SOFTWARE\PAGE\PLUGINS</i></dd> 
<dt>[4]</dt> 
<dd>The registry entry <i>HKEY_CURRENT_USER\SOFTWARE\PAGE\PLUGINS</i></dd>
</dl>
<p>The type-specific paths searched by <b>page</b> either are, or come from:</p>
<dl> 
<dt>[1]</dt> 
<dd>The directory &quot;<i>~/.page/plugin/&lt;TYPE&gt;</i>&quot;</dd> 
<dt>[2]</dt> 
<dd>The environment variable <i>PAGE_&lt;TYPE&gt;_PLUGINS</i></dd> 
<dt>[3]</dt> 
<dd>The registry entry <i>HKEY_LOCAL_MACHINE\SOFTWARE\PAGE\&lt;TYPE&gt;\PLUGINS</i></dd> 
<dt>[4]</dt> 
<dd>The registry entry <i>HKEY_CURRENT_USER\SOFTWARE\PAGE\&lt;TYPE&gt;\PLUGINS</i></dd>
</dl>
<p>Where the placeholder <i>&lt;TYPE&gt;</i> is always one of the values below, properly capitalized.</p>
<dl> 
<dt>[1]</dt> 
<dd>reader</dd> 
<dt>[2]</dt> 
<dd>writer</dd> 
<dt>[3]</dt> 
<dd>transform</dd> 
<dt>[4]</dt> 
<dd>config</dd>
</dl>
<p>The registry entries are specific to the Windows(tm) platform, all other platforms will ignore them.</p>
<p>The contents of both environment variables and registry entries are interpreted as a list of paths, with the elements separated by either colon (Unix), or semicolon (Windows).</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>page</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>page::pluginmgr</p> <h2>KEYWORDS</h2>
<p>parser generator, text processing</p> <h2>CATEGORY</h2>
<p>Page Parser Generator</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
