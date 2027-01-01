---
title: "page_pluginmgr(3)"
name: "page_pluginmgr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-page_pluginmgr/"
description: "page_pluginmgr – page plugin manager"
---

<p>page_pluginmgr – page plugin manager</p> <h2>SYNOPSIS</h2>
<p>package require page::pluginmgr ?0.3?</p><p>package require fileutil</p><p>::page::pluginmgr::reportvia cmd</p><p>::page::pluginmgr::report level text ?from ?to??</p><p>::page::pluginmgr::log cmd</p><p>::page::pluginmgr::configuration name</p><p>::page::pluginmgr::reader name</p><p>::page::pluginmgr::rconfigure dict</p><p>::page::pluginmgr::rtimeable</p><p>::page::pluginmgr::rtime</p><p>::page::pluginmgr::rgettime</p><p>::page::pluginmgr::rhelp</p><p>::page::pluginmgr::rlabel</p><p>::page::pluginmgr::read read eof ?complete?</p><p>read num</p><p>eof</p><p>done</p><p>::page::pluginmgr::writer name</p><p>::page::pluginmgr::wconfigure dict</p><p>::page::pluginmgr::wtimeable</p><p>::page::pluginmgr::wtime</p><p>::page::pluginmgr::wgettime</p><p>::page::pluginmgr::whelp</p><p>::page::pluginmgr::wlabel</p><p>::page::pluginmgr::write chan data</p><p>::page::pluginmgr::transform name</p><p>::page::pluginmgr::tconfigure id dict</p><p>::page::pluginmgr::ttimeable id</p><p>::page::pluginmgr::ttime id</p><p>::page::pluginmgr::tgettime id</p><p>::page::pluginmgr::thelp id</p><p>::page::pluginmgr::tlabel id</p><p>::page::pluginmgr::transform_do id data</p><p>page_cdefinition</p><p>page_rfeature name</p><p>page_rtime</p><p>page_rgettime</p><p>page_rlabel</p><p>page_rhelp</p><p>page_roptions</p><p>page_rconfigure option value</p><p>page_rrun</p><p>page_read num</p><p>page_read_done</p><p>page_eof</p><p>page_info text ?from ?to??</p><p>page_warning text ?from ?to??</p><p>page_error text ?from ?to??</p><p>page_log_info text</p><p>page_log_warning text</p><p>page_log_error text</p><p>page_wfeature</p><p>page_wtime</p><p>page_wgettime</p><p>page_wlabel</p><p>page_whelp</p><p>page_woptions</p><p>page_wconfigure option value</p><p>page_wrun chan data</p><p>page_info text ?from ?to??</p><p>page_warning text ?from ?to??</p><p>page_error text ?from ?to??</p><p>page_log_info text</p><p>page_log_warning text</p><p>page_log_error text</p><p>page_tfeature</p><p>page_ttime</p><p>page_tgettime</p><p>page_tlabel</p><p>page_thelp</p><p>page_toptions</p><p>page_tconfigure option value</p><p>page_trun chan data</p><p>page_info text ?from ?to??</p><p>page_warning text ?from ?to??</p><p>page_error text ?from ?to??</p><p>page_log_info text</p><p>page_log_warning text</p><p>page_log_error text</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides the plugin manager central to the <b>page</b> application. It manages the various reader, writer, configuration, and transformation plugins which actually process the text (read, transform, and write).</p>
<p>All plugins are loaded into slave interpreters specially prepared for them. While implemented using packages they need this special environment and are not usable in a plain interpreter, like tclsh. Because of that they are only described in general terms in section <b>PREDEFINED PLUGINS</b>, and not documented as regular packages. It is expected that they follow the APIs specified in the sections</p>
<dl> 
<dt>[1]</dt> 
<dd><b>CONFIG PLUGIN API</b></dd> 
<dt>[2]</dt> 
<dd><b>READER PLUGIN API</b></dd> 
<dt>[3]</dt> 
<dd><b>WRITER PLUGIN API</b></dd> 
<dt>[4]</dt> 
<dd><b>TRANSFORM PLUGIN API</b></dd>
</dl>
<p>as per their type.</p> <h2>API</h2>
<dl> 
<dt><b>::page::pluginmgr::reportvia</b> <i>cmd</i></dt> 
<dd>This command defines the callback command used by <b>::page::pluginmgr::report</b> (see below) to report input errors and warnings. The default is to write such reports to the standard error channel.</dd> 
<dt><b>::page::pluginmgr::report</b> <i>level</i> <i>text</i> ?<i>from</i> ?<i>to</i>??</dt> 
<dd>This command is used to report input errors and warnings. By default such reports are written to the standard error. This can be changed by setting a user-specific callback command with <b>::page::pluginmgr::reportvia</b> (see above). <p>The arguments <i>level</i> and <i>text</i> specify both the importance of the message, and the message itself. For the former see the package <b>logger</b> for the allowed values.</p> <p>The optional argument <i>from</i> and <i>to</i> can be used by the caller to indicate the location (or range) in the input where the reported problem occured. Each is a list containing two elements, the line and the column in the input, in this order.</p> </dd> 
<dt><b>::page::pluginmgr::log</b> <i>cmd</i></dt> 
<dd>This command defines a log callback command to be used by loaded plugins for the reporting of internal errors, warnings, and general information. Specifying the empty string as callback disables logging. <p>Note: The <i>cmd</i> has to be created by the <b>logger</b> package, or follow the same API as such.</p> <p>The command returns the empty string as its result.</p> </dd> 
<dt><b>::page::pluginmgr::configuration</b> <i>name</i></dt> 
<dd>This command loads the named configuration plugin, retrieves the options encoded in it, and then immediately unloads it again. <p>If the <i>name</i> is the path to a file, then this files will be tried to be loaded as a plugin first, and, if that fails, opened and its contents read as a list of options and their arguments, separated by spaces, tabs and newlines, possibly quotes with single and double quotes.</p> <p>See section <b>CONFIG PLUGIN API</b> for the API expected of configuration plugins.</p> <p>The result of the command is the list of options retrieved.</p> </dd> 
<dt><b>::page::pluginmgr::reader</b> <i>name</i></dt> 
<dd>This command loads the named reader plugin and initializes it. The result of the command is a list of options the plugin understands. <p>Only a single reader plugin can be loaded. Loading another reader plugin causes the previously loaded reader plugin to be de-initialized and unloaded.</p> <p>See section <b>READER PLUGIN API</b> for the API expected of reader plugins.</p> </dd> 
<dt><b>::page::pluginmgr::rconfigure</b> <i>dict</i></dt> 
<dd>This commands configures the loaded reader plugin. The options and their values are provided as a Tcl dictionary. The result of the command is the empty string.</dd> 
<dt><b>::page::pluginmgr::rtimeable</b></dt> 
<dd>This commands checks if the loaded reader plugin is able to collect timing statistics. The result of the command is a boolean flag. The result is <b>true</b> if the plugin can be timed, and <b>false</b> otherwise.</dd> 
<dt><b>::page::pluginmgr::rtime</b></dt> 
<dd>This command activates the collection of timing statistics in the loaded reader plugin.</dd> 
<dt><b>::page::pluginmgr::rgettime</b></dt> 
<dd>This command retrieves the collected timing statistics of the loaded reader plugin after it was executed.</dd> 
<dt><b>::page::pluginmgr::rhelp</b></dt> 
<dd>This command retrieves the help string of the loaded reader plugin. This is expected to be in <i>doctools</i> format.</dd> 
<dt><b>::page::pluginmgr::rlabel</b></dt> 
<dd>This command retrieves the human-readable name of the loaded reader plugin.</dd> 
<dt><b>::page::pluginmgr::read</b> <i>read</i> <i>eof</i> ?<i>complete</i>?</dt> 
<dd>This command invokes the loaded reader plugin to process the input, and returns the results of the plugin as its own result. The input is accessible through the callback commands <i>read</i>, and <i>eof</i>. The optional <i>done</i> can be used to intrecept when the plugin has completed its processing. All arguments are command prefixes. <p>The plugin will invoke the various callbacks in the following situations:</p> </dd>
</dl> <dl> 
<dt><i>read</i> <i>num</i></dt> 
<dd>is invoked whenever input to process is needed, with the number of characters/bytes it asks for. The result is expected to be the input the plugin is in need of.</dd> 
<dt><i>eof</i></dt> 
<dd>is invoked by the plugin to check if the input has reached the of the stream. The result is expected to be a boolean flag, <b>true</b> when the input has hit EOF, and <b>false</b> otherwise.</dd> 
<dt><i>done</i></dt> 
<dd>is invoked when the plugin has completed the processing of the input.</dd>
</dl> <dl> 
<dt><b>::page::pluginmgr::writer</b> <i>name</i></dt> 
<dd>This command loads the named writer plugin and initializes it. The result of the command is a list of options the plugin understands. <p>Only a single reader plugin can be loaded. Loading another reader plugin causes the previously loaded reader plugin to be de-initialized and unloaded.</p> <p>See section <b>WRITER PLUGIN API</b> for the API expected of writer plugins.</p> </dd> 
<dt><b>::page::pluginmgr::wconfigure</b> <i>dict</i></dt> 
<dd>This commands configures the loaded writer plugin. The options and their values are provided as a Tcl dictionary. The result of the command is the empty string.</dd> 
<dt><b>::page::pluginmgr::wtimeable</b></dt> 
<dd>This commands checks if the loaded writer plugin is able to measure execution times. The result of the command is a boolean flag. The result is <b>true</b> if the plugin can be timed, and <b>false</b> otherwise.</dd> 
<dt><b>::page::pluginmgr::wtime</b></dt> 
<dd>This command activates the collection of timing statistics in the loaded writer plugin.</dd> 
<dt><b>::page::pluginmgr::wgettime</b></dt> 
<dd>This command retrieves the collected timing statistics of the loaded writer plugin after it was executed.</dd> 
<dt><b>::page::pluginmgr::whelp</b></dt> 
<dd>This command retrieves the help string of the loaded writer plugin. This is expected to be in <i>doctools</i> format.</dd> 
<dt><b>::page::pluginmgr::wlabel</b></dt> 
<dd>This command retrieves the human-readable name of the loaded writer plugin.</dd> 
<dt><b>::page::pluginmgr::write</b> <i>chan</i> <i>data</i></dt> 
<dd>The loaded writer plugin is invoked to generate the output. It is given the <i>data</i> to generate the outpout from, and the Tcl handle <i>chan</i> of the channel to write the generated output to. The command returns th empty string as its result.</dd> 
<dt><b>::page::pluginmgr::transform</b> <i>name</i></dt> 
<dd>This command loads the named transformation plugin and initializes it. The result of the command is a 2-element list containing the plugin id and a list of options the plugin understands, in this order. <p>Multiple transformations plugins can be loaded and are identified by handles.</p> <p>See section <b>TRANSFORM PLUGIN API</b> for the API expected of transformation plugins.</p> </dd> 
<dt><b>::page::pluginmgr::tconfigure</b> <i>id</i> <i>dict</i></dt> 
<dd>This commands configures the identified transformation plugin. The options and their values are provided as a Tcl dictionary. The result of the command is the empty string.</dd> 
<dt><b>::page::pluginmgr::ttimeable</b> <i>id</i></dt> 
<dd>This commands checks if the identified transformation plugin is able to collect timing statistics. The result of the command is a boolean flag. The result is <b>true</b> if the plugin can be timed, and <b>false</b> otherwise.</dd> 
<dt><b>::page::pluginmgr::ttime</b> <i>id</i></dt> 
<dd>This command activates the collection of timing statistics in the identified transformation plugin.</dd> 
<dt><b>::page::pluginmgr::tgettime</b> <i>id</i></dt> 
<dd>This command retrieves the collected timing statistics of the identified transformation plugin after it was executed.</dd> 
<dt><b>::page::pluginmgr::thelp</b> <i>id</i></dt> 
<dd>This command retrieves the help string of the identified transformation plugin. This is expected to be in <i>doctools</i> format.</dd> 
<dt><b>::page::pluginmgr::tlabel</b> <i>id</i></dt> 
<dd>This command retrieves the human-readable name of the identified transformation plugin.</dd> 
<dt><b>::page::pluginmgr::transform_do</b> <i>id</i> <i>data</i></dt> 
<dd>The identified transformation plugin is invoked to process the specified <i>data</i>. The result of the plugin is returned as the result of the command.</dd>
</dl> <h2>CONFIG PLUGIN API</h2>
<p>Configuration plugins are expected to provide a single command, described below.</p>
<dl> 
<dt><b>page_cdefinition</b></dt> 
<dd>This command of a configuration plugin is called by the plugin manager to execute it. Its result has to be a list of options and values to process.</dd>
</dl>
<p>Configuration plugins do not expect the environment to provide any special commands.</p>
<p>It is expected that a configuration plugin <b>FOO</b> is implemented by the package <b>page::config::</b><b>FOO</b>.</p>
<p>Configuration plugins are loaded, executed, and unloaded in one step, they are not kept in memory. The command for doing this is <b>::page::pluginmgr::configuration</b>.</p> <h2>READER PLUGIN API</h2>
<p>Reader plugins are expected to provide the following commands, described below.</p>
<dl> 
<dt><b>page_rfeature</b> <i>name</i></dt> 
<dd>This command takes a feature <i>name</i> and returns a boolean flag indicating whether the feature is supported by the plugin, or not. The result has to be <b>true</b> if the feature is supported, and <b>false</b> otherwise. <p>See section <b>FEATURES</b> for the possible features the plugin manager will ask for.</p> </dd> 
<dt><b>page_rtime</b></dt> 
<dd>This command is invoked to activate the collection of timing statistics.</dd> 
<dt><b>page_rgettime</b></dt> 
<dd>This command is invoked to retrieve the collected timing statistics.</dd> 
<dt><b>page_rlabel</b></dt> 
<dd>This command is invoked to retrieve a human-readable label for the plugin.</dd> 
<dt><b>page_rhelp</b></dt> 
<dd>This command is invoked to retrieve a help text for plugin. The text is expected to be in <i>doctools</i> format.</dd> 
<dt><b>page_roptions</b></dt> 
<dd>This command is invoked to retrieve the options understood by the plugin.</dd> 
<dt><b>page_rconfigure</b> <i>option</i> <i>value</i></dt> 
<dd>This command is invoked to reconfigure the plugin, specifically the given <i>option</i> is set to the new <i>value</i>.</dd> 
<dt><b>page_rrun</b></dt> 
<dd>This command is invoked to process the input stream per the current plugin configuration. The result of the command is the result of the processing.</dd>
</dl>
<p>Reader plugins expect the environment to provide the following special commands.</p>
<dl> 
<dt><b>page_read</b> <i>num</i></dt> 
<dd>This command is invoked to read <i>num</i> characters/bytes from the input. Its result has to be read characters/bytes.</dd> 
<dt><b>page_read_done</b></dt> 
<dd>This command is invoked to signal that the plugin has completed the processing of the input.</dd> 
<dt><b>page_eof</b></dt> 
<dd>This command is invoked to check if the input stream has reached its end. Its result has to be a boolean flag, <b>true</b> when the input has reached the end, <b>false</b> otherwise.</dd> 
<dt><b>page_info</b> <i>text</i> ?<i>from</i> ?<i>to</i>??</dt> 
<dd>Invoked to report some information to the user. May indicate a location or range in the input. Each piece of location data, if provided, is a 2-element list containing line and column numbers.</dd> 
<dt><b>page_warning</b> <i>text</i> ?<i>from</i> ?<i>to</i>??</dt> 
<dd>Invoked to report a warning to the user. May indicate a location or range in the input. Each piece of location data, if provided, is a 2-element list containing line and column numbers.</dd> 
<dt><b>page_error</b> <i>text</i> ?<i>from</i> ?<i>to</i>??</dt> 
<dd>Invoked to report an error to the user. May indicate a location or range in the input. Each piece of location data, if provided, is a 2-element list containing line and column numbers.</dd> 
<dt><b>page_log_info</b> <i>text</i></dt> 
<dd>Invoked to report some internal information.</dd> 
<dt><b>page_log_warning</b> <i>text</i></dt> 
<dd>Invoked to report an internal warning.</dd> 
<dt><b>page_log_error</b> <i>text</i></dt> 
<dd>Invoked to report an internal error.</dd>
</dl>
<p>It is expected that a reader plugin <b>FOO</b> is implemented by the package <b>page::reader::</b><b>FOO</b>.</p>
<p>Reader plugins are loaded by the command <b>::page::pluginmgr::reader</b>. At most one reader plugin can be kept in memory.</p> <h2>WRITER PLUGIN API</h2>
<p>Writer plugins are expected to provide the following commands, described below.</p>
<dl> 
<dt><b>page_wfeature</b></dt> 
<dd>This command takes a feature <i>name</i> and returns a boolean flag indicating whether the feature is supported by the plugin, or not. The result has to be <b>true</b> if the feature is supported, and <b>false</b> otherwise. <p>See section <b>FEATURES</b> for the possible features the plugin manager will ask for.</p> </dd> 
<dt><b>page_wtime</b></dt> 
<dd>This command is invoked to activate the collection of timing statistics.</dd> 
<dt><b>page_wgettime</b></dt> 
<dd>This command is invoked to retrieve the collected timing statistics.</dd> 
<dt><b>page_wlabel</b></dt> 
<dd>This command is invoked to retrieve a human-readable label for the plugin.</dd> 
<dt><b>page_whelp</b></dt> 
<dd>This command is invoked to retrieve a help text for plugin. The text is expected to be in <i>doctools</i> format.</dd> 
<dt><b>page_woptions</b></dt> 
<dd>This command is invoked to retrieve the options understood by the plugin.</dd> 
<dt><b>page_wconfigure</b> <i>option</i> <i>value</i></dt> 
<dd>This command is invoked to reconfigure the plugin, specifically the given <i>option</i> is set to the new <i>value</i>.</dd> 
<dt><b>page_wrun</b> <i>chan</i> <i>data</i></dt> 
<dd>This command is invoked to process the specified <i>data</i> and write it to the output stream <i>chan</i>. The latter is a Tcl channel handle opened for writing. The result of the command is the empty string.</dd>
</dl>
<p>Writer plugins expect the environment to provide the following special commands.</p>
<dl> 
<dt><b>page_info</b> <i>text</i> ?<i>from</i> ?<i>to</i>??</dt> 
<dd>Invoked to report some information to the user. May indicate a location or range in the input. Each piece of location data, if provided, is a 2-element list containing line and column numbers.</dd> 
<dt><b>page_warning</b> <i>text</i> ?<i>from</i> ?<i>to</i>??</dt> 
<dd>Invoked to report a warning to the user. May indicate a location or range in the input. Each piece of location data, if provided, is a 2-element list containing line and column numbers.</dd> 
<dt><b>page_error</b> <i>text</i> ?<i>from</i> ?<i>to</i>??</dt> 
<dd>Invoked to report an error to the user. May indicate a location or range in the input. Each piece of location data, if provided, is a 2-element list containing line and column numbers.</dd> 
<dt><b>page_log_info</b> <i>text</i></dt> 
<dd>Invoked to report some internal information.</dd> 
<dt><b>page_log_warning</b> <i>text</i></dt> 
<dd>Invoked to report an internal warning.</dd> 
<dt><b>page_log_error</b> <i>text</i></dt> 
<dd>Invoked to report an internal error.</dd>
</dl>
<p>It is expected that a writer plugin <b>FOO</b> is implemented by the package <b>page::writer::</b><b>FOO</b>.</p>
<p>Writer plugins are loaded by the command <b>::page::pluginmgr::writer</b>. At most one writer plugin can be kept in memory.</p> <h2>TRANSFORM PLUGIN API page::transform::*</h2>
<p>Transformation plugins are expected to provide the following commands, described below.</p>
<dl> 
<dt><b>page_tfeature</b></dt> 
<dd>This command takes a feature <i>name</i> and returns a boolean flag indicating whether the feature is supported by the plugin, or not. The result has to be <b>true</b> if the feature is supported, and <b>false</b> otherwise. <p>See section <b>FEATURES</b> for the possible features the plugin manager will ask for.</p> </dd> 
<dt><b>page_ttime</b></dt> 
<dd>This command is invoked to activate the collection of timing statistics.</dd> 
<dt><b>page_tgettime</b></dt> 
<dd>This command is invoked to retrieve the collected timing statistics.</dd> 
<dt><b>page_tlabel</b></dt> 
<dd>This command is invoked to retrieve a human-readable label for the plugin.</dd> 
<dt><b>page_thelp</b></dt> 
<dd>This command is invoked to retrieve a help text for plugin. The text is expected to be in <i>doctools</i> format.</dd> 
<dt><b>page_toptions</b></dt> 
<dd>This command is invoked to retrieve the options understood by the plugin.</dd> 
<dt><b>page_tconfigure</b> <i>option</i> <i>value</i></dt> 
<dd>This command is invoked to reconfigure the plugin, specifically the given <i>option</i> is set to the new <i>value</i>.</dd> 
<dt><b>page_trun</b> <i>chan</i> <i>data</i></dt> 
<dd>This command is invoked to process the specified <i>data</i> and write it to the output stream <i>chan</i>. The latter is a Tcl channel handle opened for writing. The result of the command is the empty string.</dd>
</dl>
<p>Transformation plugins expect the environment to provide the following special commands.</p>
<dl> 
<dt><b>page_info</b> <i>text</i> ?<i>from</i> ?<i>to</i>??</dt> 
<dd>Invoked to report some information to the user. May indicate a location or range in the input. Each piece of location data, if provided, is a 2-element list containing line and column numbers.</dd> 
<dt><b>page_warning</b> <i>text</i> ?<i>from</i> ?<i>to</i>??</dt> 
<dd>Invoked to report a warning to the user. May indicate a location or range in the input. Each piece of location data, if provided, is a 2-element list containing line and column numbers.</dd> 
<dt><b>page_error</b> <i>text</i> ?<i>from</i> ?<i>to</i>??</dt> 
<dd>Invoked to report an error to the user. May indicate a location or range in the input. Each piece of location data, if provided, is a 2-element list containing line and column numbers.</dd> 
<dt><b>page_log_info</b> <i>text</i></dt> 
<dd>Invoked to report some internal information.</dd> 
<dt><b>page_log_warning</b> <i>text</i></dt> 
<dd>Invoked to report an internal warning.</dd> 
<dt><b>page_log_error</b> <i>text</i></dt> 
<dd>Invoked to report an internal error.</dd>
</dl>
<p>It is expected that a transformation plugin <b>FOO</b> is implemented by the package <b>page::transform::</b><b>FOO</b>.</p>
<p>Transformation plugins are loaded by the command <b>::page::pluginmgr::transform</b>. More than one transformation plugin can be kept in memory.</p> <h2>PREDEFINED PLUGINS</h2>
<p>The following predefined plugins are known, i.e. provided by the page module.</p>
<dl> 
<dt>Configuration</dt> 

</dl> <dl> 
<dt>peg</dt> 
<dd>Returns a set of options to configure the <b>page</b> application for the processing of a PEG grammar and the generation of ME code. See the packages <b>grammar_peg</b>, <b>grammar_me</b> and relations for more details.</dd>
</dl> <dl> 
<dt>Reader</dt> 

</dl> <dl> 
<dt>hb</dt> 
<dd>Expects a so-called <i>half-baked PEG container</i> as input and returns the equivalent abstract syntax tree. See the writer plugin <i>hb</i> for the plugin generating this type of input.</dd> 
<dt>lemon</dt> 
<dd>Expects a grammar specification as understood by Richar Hipp's LEMON parser generator and returns an abstract syntax tree for it.</dd> 
<dt>peg</dt> 
<dd>Expects a grammar specification in the form of a parsing expression grammar (PEG) and returns an abstract syntax tree for it.</dd> 
<dt>ser</dt> 
<dd>Expect the serialized form of a parsing expression grammar as generated by the package <b>grammar::peg</b> as input, converts it into an equivalent abstract syntax tree and returns that.</dd> 
<dt>treeser</dt> 
<dd>Expects the serialized form of a tree as generated by the package <b>struct::tree</b> as input and returns it, after validation.</dd>
</dl> <dl> 
<dt>Writer</dt> 

</dl> <dl> 
<dt>hb</dt> 
<dd>Expects an abstract syntax tree for a parsing expression grammar as input and writes it out in the form of a so-called <i>half-baked PEG container</i>.</dd> 
<dt>identity</dt> 
<dd>Takes any input and writes it as is.</dd> 
<dt>mecpu</dt> 
<dd>Expects symbolic assembler code for the MatchEngine CPU (See the package <b>grammar::me::cpu</b> and relatives) and writes it out as Tcl code for a parser.</dd> 
<dt>me</dt> 
<dd>Expects an abstract syntax tree for a parsing expression grammar as input and writes it out as Tcl code for the MatchEngine (See the package <b>grammar::me</b> and relatives) which parses input in that grammar.</dd> 
<dt>null</dt> 
<dd>Takes any input and writes nothing. The logical equivalent of /dev/null.</dd> 
<dt>peg</dt> 
<dd>Expects an abstract syntax tree for a parsing expression grammar as input and writes it out in the form of a canonical PEG which can be read by the reader plugin <i>peg</i>.</dd> 
<dt>ser</dt> 
<dd>Expects an abstract syntax tree for a parsing expression grammar as input and writes it out as a serialized PEG container which can be read by the reader plugin <i>ser</i>.</dd> 
<dt>tpc</dt> 
<dd>Expects an abstract syntax tree for a parsing expression grammar as input and writes it out as Tcl code initializing a PEG container as provided by the package <b>grammar::peg</b>.</dd> 
<dt>tree</dt> 
<dd>Takes any serialized tree (per package <b>struct::tree</b>) as input and writes it out in a generic indented format.</dd>
</dl> <dl> 
<dt>Transformation</dt> 

</dl> <dl> 
<dt>mecpu</dt> 
<dd>Takes an abstract syntax tree for a parsing expression grammer as input, generates symbolic assembler code for the MatchEngine CPU, and returns that as its result (See the package <b>grammar::me::cpu</b> and relatives).</dd> 
<dt>reachable</dt> 
<dd>Takes an abstract syntax tree for a parsing expression grammer as input, performs a reachability analysis, and returns the modified and annotated tree.</dd> 
<dt>realizable</dt> 
<dd>Takes an abstract syntax tree for a parsing expression grammer as input, performs an analysis of realizability, and returns the modified and annotated tree.</dd>
</dl> <h2>FEATURES</h2>
<p>The plugin manager currently checks the plugins for only one feature, <b>timeable</b>. A plugin supporting this feature is assumed to be able to collect timing statistics on request.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>page</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>page, parser generator, text processing</p> <h2>CATEGORY</h2>
<p>Page Parser Generator</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
