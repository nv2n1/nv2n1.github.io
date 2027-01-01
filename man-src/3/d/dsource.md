---
title: "dsource(3)"
name: "dsource"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dsource/"
description: "transfer::data::source – Data source"
---

<p>transfer::data::source – Data source</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit ?1.0?</p><p>package require transfer::copy ?0.3?</p><p>package require transfer::data::source ?0.3?</p><p>transfer::data::source objectName ?options...?</p><p>objectName method ?arg arg ...?</p><p>objectName destroy</p><p>objectName type</p><p>objectName data</p><p>objectName size</p><p>objectName valid msgvar</p><p>objectName transmit channel blocksize done</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides objects mainly describing the origin of some data to transfer. They are also able to initiate transfers of the described information to a channel using the foundation package <b>transfer::copy</b>.</p> <h2>API</h2> <h3>PACKAGE COMMANDS</h3>
<dl> 
<dt><b>transfer::data::source</b> <i>objectName</i> ?<i>options</i>...?</dt> 
<dd>This command creates a new data source object with an associated Tcl command whose name is <i>objectName</i>. This <i>object</i> command is explained in full detail in the sections <b>Object command</b> and <b>Object methods</b>. The set of supported <i>options</i> is explained in section <b>Options</b>. <p>The object command will be created under the current namespace if the <i>objectName</i> is not fully qualified, and in the specified namespace otherwise. The fully qualified name of the object command is returned as the result of the command.</p> </dd>
</dl> <h3>OBJECT COMMAND</h3>
<p>All objects created by the <b>::transfer::data::source</b> command have the following general form:</p>
<dl> 
<dt><i>objectName</i> <b>method</b> ?<i>arg arg ...</i>?</dt> 
<dd>The method <b>method</b> and its <i>arg</i>'uments determine the exact behavior of the command. See section <b>Object methods</b> for the detailed specifications.</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the object. Doing so while a transfer initiated by the object is active is safe as all data required for the transfer itself was copied, and the completion of the transfer will not try to access the initiating object anymore. i.e. the transfer is completely separate from the source object itself.</dd> 
<dt><i>objectName</i> <b>type</b></dt> 
<dd>This method returns a string describing the type of the data the object is refering to. The possible values and their meanings are:</dd>
</dl> <dl> 
<dt><b>undefined</b></dt> 
<dd>No data was specified at all, or it was specified incompletely. The object does not know the type.</dd> 
<dt><b>string</b></dt> 
<dd>The data to transfer is contained in a string.</dd> 
<dt><b>channel</b></dt> 
<dd>The data to transfer is contained in a channel.</dd>
</dl> <dl> 
<dt><i>objectName</i> <b>data</b></dt> 
<dd>This method returns a value depending on the type of the data the object refers to, through which the data can be accessed. The method throws an error if the type is <b>undefined</b>. For type <b>string</b> the returned result is the data itself, whereas for type <b>channel</b> the returned result is the handle of the channel containing the data.</dd> 
<dt><i>objectName</i> <b>size</b></dt> 
<dd>This method returns a value depending on the type of the data the object refers to, the size of the data. The method throws an error if the type is <b>undefined</b>. Return of a negative value signals that the object is unable to determine an absolute size upfront (like for data in a channel).</dd> 
<dt><i>objectName</i> <b>valid</b> <i>msgvar</i></dt> 
<dd>This method checks the configuration of the object for validity. It returns a boolean flag as result, whose value is <b>True</b> if the object is valid, and <b>False</b> otherwise. In the latter case the variable whose name is stored in <i>msgvar</i> is set to an error message describing the problem found with the configuration. Otherwise this variable is not touched.</dd> 
<dt><i>objectName</i> <b>transmit</b> <i>channel</i> <i>blocksize</i> <i>done</i></dt> 
<dd>This method initiates a transfer of the referenced data to the specified <i>channel</i>. When the transfer completes the command prefix <i>done</i> is invoked, per the rules for the option <b>-command</b> of command <b>transfer::copy::do</b> in the package <b>transfer::copy</b>. The <i>blocksize</i> specifies the size of the chunks to transfer in one go. See the option <b>-blocksize</b> of command <b>transfer::copy::do</b> in the package <b>transfer::copy</b>.</dd>
</dl> <h3>OPTIONS</h3>
<p>All data sources support the options listed below. It should be noted that the first four options are semi-exclusive, each specifying a different type of data source and associated content. If these options are specified more than once then the last option specified is used to actually configure the object.</p>
<dl> 
<dt><b>-string</b> <i>text</i></dt> 
<dd>This option specifies that the source of the data is an immediate string, and its associated argument contains the string in question.</dd> 
<dt><b>-channel</b> <i>handle</i></dt> 
<dd>This option specifies that the source of the data is a channel, and its associated argument is the handle of the channel containing the data.</dd> 
<dt><b>-file</b> <i>path</i></dt> 
<dd>This option specifies that the source of the data is a file, and its associated argument is the path of the file containing the data.</dd> 
<dt><b>-variable</b> <i>varname</i></dt> 
<dd>This option specifies that the source of the data is a string stored in a variable, and its associated argument contains the name of the variable in question. The variable is assumed to be global or namespaced, anchored at the global namespace.</dd> 
<dt><b>-size</b> <i>int</i></dt> 
<dd>This option specifies the size of the data transfer. It is optional and defaults to -1. This value, and any other value less than zero signals to transfer all the data from the source.</dd> 
<dt><b>-progress</b> <i>command</i></dt> 
<dd>This option, if specified, defines a command to be invoked for each chunk of bytes transmitted, allowing the user to monitor the progress of the transmission of the data. The callback is always invoked with one additional argument, the number of bytes transmitted so far.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>transfer</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>channel, copy, data source, transfer</p> <h2>CATEGORY</h2>
<p>Transfer module</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006-2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
