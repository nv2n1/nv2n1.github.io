---
title: "transmitter(3)"
name: "transmitter"
section: "3"
letter: "t"
url: "/docs/linux/man/3-transmitter/"
description: "transfer::transmitter – Data source"
---

<p>transfer::transmitter – Data source</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit ?1.0?</p><p>package require transfer::copy ?0.3?</p><p>package require transfer::data::source ?0.3?</p><p>package require transfer::connect ?0.3?</p><p>package require transfer::transmitter ?0.3?</p><p>transfer::transmitter objectName ?options...?</p><p>transfer::transmitter stream channel chan host port ?arg...?</p><p>transfer::transmitter stream file path host port ?arg...?</p><p>objectName method ?arg arg ...?</p><p>objectName destroy</p><p>objectName start</p><p>objectName busy</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package pulls data sources and connection setup together into a combined object for the transmission of information over a socket. These objects understand all the options from objects created by the packages <b>transfer::data::source</b> and <b>transfer::connect</b>.</p> <h2>API</h2> <h3>PACKAGE COMMANDS</h3>
<dl> 
<dt><b>transfer::transmitter</b> <i>objectName</i> ?<i>options</i>...?</dt> 
<dd>This command creates a new transmitter object with an associated Tcl command whose name is <i>objectName</i>. This <i>object</i> command is explained in full detail in the sections <b>Object command</b> and <b>Object methods</b>. The set of supported <i>options</i> is explained in section <b>Options</b>. <p>The object command will be created under the current namespace if the <i>objectName</i> is not fully qualified, and in the specified namespace otherwise. The fully qualified name of the object command is returned as the result of the command.</p> </dd> 
<dt><b>transfer::transmitter</b> <b>stream channel</b> <i>chan</i> <i>host</i> <i>port</i> ?<i>arg</i>...?</dt> 
<dd>This method creates a fire-and-forget transfer for the data contained in the channel <i>chan</i>, starting at the current seek location. The channel is configured to use binary translation and encoding for the transfer. The channel is automatically closed when the transfer has completed. <p>If both <i>host</i> and <i>port</i> are provided an <b>active</b> connection to the destination is made. If only a <i>port</i> is specified (with <i>host</i> the empty string) then a <b>passive</b> connection is made instead.</p> <p>Any arguments after the port are treated as options and are used to configure the internal transmitter object. See the section <b>Options</b> for a list of the supported options and their meaning. <i>Note</i> however that the signature of the command prefix specified for the <b>-command</b> callback differs from the signature for the same option of the transmitter object. This callback is only given the number of bytes and transfered, and possibly an error message. No reference to the internally used transmitter object is made.</p> <p>The result returned by the command is the empty string if it was set to make an <i>active</i> connection, and the port the internal transmitter object is listening on otherwise, i.e when it is configured to connect <i>passive</i>ly. See also the package <b>transfer::connect</b> and the description of the method <b>connect</b> for where this behaviour comes from.</p> </dd> 
<dt><b>transfer::transmitter</b> <b>stream file</b> <i>path</i> <i>host</i> <i>port</i> ?<i>arg</i>...?</dt> 
<dd>This method is like <b>stream channel</b>, except that the data contained in the file <i>path</i> is transfered.</dd>
</dl> <h3>OBJECT COMMAND</h3>
<p>All objects created by the <b>::transfer::transmitter</b> command have the following general form:</p>
<dl> 
<dt><i>objectName</i> <b>method</b> ?<i>arg arg ...</i>?</dt> 
<dd>The method <b>method</b> and its <i>arg</i>'uments determine the exact behavior of the command. See section <b>Object methods</b> for the detailed specifications.</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the object. Doing so while a transmission is in progress will cause errors later on, when the transmission completes and tries to access the now missing data structures of the destroyed object.</dd> 
<dt><i>objectName</i> <b>start</b></dt> 
<dd>This method initiates the data transmission, setting up the connection first and then copying the information. The method will throw an error if a transmission is already/still in progress. I.e. it is not possible to run two transmissions in parallel on a single object, only in sequence. Multiple transmitter objects are needed to manage parallel transfers, one per transmission. Errors will also be thrown if the configuration of the data source is invalid, or if no completion callback was specified. <p>The result returned by the method is the empty string for an object configured to make an <i>active</i> connection, and the port the object is listening on otherwise, i.e when it is configured to connect <i>passive</i>ly. See also the package <b>transfer::connect</b> and the description of the method <b>connect</b> for where this behaviour comes from.</p> </dd> 
<dt><i>objectName</i> <b>busy</b></dt> 
<dd>This method returns a boolean value telling us whether a transmission is in progress (<b>True</b>), or not (<b>False</b>).</dd>
</dl> <h3>OPTIONS</h3>
<p>All transmitter objects support the union of the options supported by their connect and data source components, plus two of their own. See also the documentation for the packages <b>transfer::data::source</b> and <b>transfer::connect</b>.</p>
<dl> 
<dt><b>-blocksize</b> <i>int</i></dt> 
<dd>This option specifies the size of the chunks to be transmitted in one block. Usage is optional, its default value is <b>1024</b>.</dd> 
<dt><b>-command</b> <i>cmdprefix</i></dt> 
<dd>This option specifies the command to invoke when the transmission of the information has been completed. The arguments given to this command are the same as given to the completion callback of the command <b>transfer::copy::do</b> provided by the package <b>transfer::copy</b>.</dd> 
<dt><b>-mode</b> <i>mode</i></dt> 
<dd>This option specifies the mode the object is in. It is optional and defaults to <b>active</b> mode. The two possible modes are:</dd>
</dl> <dl> 
<dt><b>active</b></dt> 
<dd>In this mode the two options <b>-host</b> and <b>-port</b> are relevant and specify the host and TCP port the object has to connect to. The host is given by either name or IP address.</dd> 
<dt><b>passive</b></dt> 
<dd>In this mode the option <b>-host</b> has no relevance and is ignored should it be configured. The only option the object needs is <b>-port</b>, and it specifies the TCP port on which the listening socket is opened to await the connection from the partner.</dd>
</dl> <dl> 
<dt><b>-host</b> <i>hostname-or-ipaddr</i></dt> 
<dd>This option specifies the host to connect to in <i>active</i> mode, either by name or ip-address. An object configured for <i>passive</i> mode ignores this option.</dd> 
<dt><b>-port</b> <i>int</i></dt> 
<dd>For <i>active</i> mode this option specifies the port the object is expected to connect to. For <i>passive</i> mode however it is the port where the object creates the listening socket waiting for a connection. It defaults to <b>0</b>, which allows the OS to choose the actual port to listen on.</dd> 
<dt><b>-socketcmd</b> <i>command</i></dt> 
<dd>This option allows the user to specify which command to use to open a socket. The default is to use the builtin <b>::socket</b>. Any compatible with that command is allowed. <p>The envisioned main use is the specfication of <b>tls::socket</b>. I.e. this option allows the creation of secure transfer channels, without making this package explicitly dependent on the <b>tls</b> package.</p> <p>See also section <b>Secure connections</b>.</p> </dd> 
<dt><b>-encoding</b> encodingname</dt> 
 
<dt><b>-eofchar</b> eofspec</dt> 
 
<dt><b>-translation</b> transspec</dt> 
<dd>These options are the same as are recognized by the builtin command <b>fconfigure</b>. They provide the configuration to be set for the channel between the two partners after it has been established, but before the callback is invoked (See method <b>connect</b>).</dd> 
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
</dl> <h2>SECURE CONNECTIONS</h2>
<p>One way to secure connections made by objects of this package is to require the package <b>tls</b> and then configure the option <b>-socketcmd</b> to force the use of command <b>tls::socket</b> to open the socket.</p> <pre>    # Load and initialize tls
    package require tls
    tls::init -cafile /path/to/ca/cert -keyfile ...
    # Create a connector with secure socket setup,
    transfer::transmitter T -socketcmd tls::socket ...
    ...
</pre> <h2>TLS SECURITY CONSIDERATIONS</h2>
<p>This package uses the <b>TLS</b> package to handle the security for <b>https</b> urls and other socket connections.</p>
<p>Policy decisions like the set of protocols to support and what ciphers to use are not the responsibility of <b>TLS</b>, nor of this package itself however. Such decisions are the responsibility of whichever application is using the package, and are likely influenced by the set of servers the application will talk to as well.</p>
<p>For example, in light of the recent <i>POODLE attack</i> [http://googleonlinesecurity.blogspot.co.uk/2014/10/this-poodle-bites-exploiting-ssl-30.html] discovered by Google many servers will disable support for the SSLv3 protocol. To handle this change the applications using <b>TLS</b> must be patched, and not this package, nor <b>TLS</b> itself. Such a patch may be as simple as generally activating <b>tls1</b> support, as shown in the example below.</p> <pre>    package require tls
    tls::init -tls1 1 ;# forcibly activate support for the TLS1 protocol
    ... your own application code ...
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>transfer</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>channel, copy, data source, secure, ssl, tls, transfer, transmitter</p> <h2>CATEGORY</h2>
<p>Transfer module</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006-2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
