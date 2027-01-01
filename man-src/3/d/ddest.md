---
title: "ddest(3)"
name: "ddest"
section: "3"
letter: "d"
url: "/docs/linux/man/3-ddest/"
description: "transfer::data::destination – Data destination"
---

<p>transfer::data::destination – Data destination</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit ?1.0?</p><p>package require transfer::data::destination ?0.3?</p><p>transfer::data::destination objectName ?options...?</p><p>objectName method ?arg arg ...?</p><p>objectName destroy</p><p>objectName put chunk</p><p>objectName done</p><p>objectName valid msgvar</p><p>objectName receive channel done</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides objects mainly describing the destination of a data transfer. They are also able to initiate the reception of information from a channel into the described destination.</p> <h2>API</h2>
<dl> 
<dt><b>transfer::data::destination</b> <i>objectName</i> ?<i>options</i>...?</dt> 
<dd>This command creates a new data destination object with an associated Tcl command whose name is <i>objectName</i>. This <i>object</i> command is explained in full detail in the sections <b>Object command</b> and <b>Object methods</b>. The set of supported <i>options</i> is explained in section <b>Options</b>. <p>The object command will be created under the current namespace if the <i>objectName</i> is not fully qualified, and in the specified namespace otherwise. The fully qualified name of the object command is returned as the result of the command.</p> </dd>
</dl> <h3>OBJECT COMMAND</h3>
<p>All objects created by the <b>::transfer::data::destination</b> command have the following general form:</p>
<dl> 
<dt><i>objectName</i> <b>method</b> ?<i>arg arg ...</i>?</dt> 
<dd>The method <b>method</b> and its <i>arg</i>'uments determine the exact behavior of the command. See section <b>Object methods</b> for the detailed specifications.</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the object. Doing so while the object is busy with the reception of information from a channel will cause errors later on, when the reception completes and tries to access the now missing data structures of the destroyed object.</dd> 
<dt><i>objectName</i> <b>put</b> <i>chunk</i></dt> 
<dd>The main receptor method. Saves the received <i>chunk</i> of data into the configured destination. It has to be called for each piece of data received.</dd> 
<dt><i>objectName</i> <b>done</b></dt> 
<dd>The secondary receptor method. Finalizes the receiver. It has to be called when the receiving channel signals EOF. Afterward neither itself nor method <b>put</b> can be called anymore.</dd> 
<dt><i>objectName</i> <b>valid</b> <i>msgvar</i></dt> 
<dd>This method checks the configuration of the object for validity. It returns a boolean flag as result, whose value is <b>True</b> if the object is valid, and <b>False</b> otherwise. In the latter case the variable whose name is stored in <i>msgvar</i> is set to an error message describing the problem found with the configuration. Otherwise this variable is not touched.</dd> 
<dt><i>objectName</i> <b>receive</b> <i>channel</i> <i>done</i></dt> 
<dd>This method initiates the reception of data from the specified <i>channel</i>. The received data will be stored into the configured destination, via calls to the methods <b>put</b> and <b>done</b>. When the reception completes the command prefix <i>done</i> is invoked, with the number of received characters appended to it as the sole additional argument.</dd>
</dl> <h3>OPTIONS</h3>
<p>All data destinations support the options listed below. It should be noted that all are semi-exclusive, each specifying a different type of destination and associated information. If these options are specified more than once then the last option specified is used to actually configure the object.</p>
<dl> 
<dt><b>-channel</b> <i>handle</i></dt> 
<dd>This option specifies that the destination of the data is a channel, and its associated argument is the handle of the channel to write the received data to.</dd> 
<dt><b>-file</b> <i>path</i></dt> 
<dd>This option specifies that the destination of the data is a file, and its associated argument is the path of the file to write the received data to.</dd> 
<dt><b>-variable</b> <i>varname</i></dt> 
<dd>This option specifies that the destination of the data is a variable, and its associated argument contains the name of the variable to write the received data to. The variable is assumed to be global or namespaced, anchored at the global namespace.</dd> 
<dt><b>-progress</b> <i>command</i></dt> 
<dd>This option, if specified, defines a command to be invoked for each chunk of bytes received, allowing the user to monitor the progress of the reception of the data. The callback is always invoked with one additional argument, the number of bytes received so far.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>transfer</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>channel, copy, data destination, transfer</p> <h2>CATEGORY</h2>
<p>Transfer module</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006-2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
