---
title: "multiplexer(3)"
name: "multiplexer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-multiplexer/"
description: "multiplexer – One-to-many communication with sockets."
---

<p>multiplexer – One-to-many communication with sockets.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require logger</p><p>package require multiplexer ?0.3?</p><p>::multiplexer::create</p><p>${multiplexer_instance}::Init port</p><p>${multiplexer_instance}::Config key value</p><p>${multiplexer_instance}::AddFilter cmdprefix</p><p>cmdprefix data chan clientaddress clientport</p><p>${multiplexer_instance}::AddAccessFilter cmdprefix</p><p>cmdprefix chan clientaddress clientport</p><p>${multiplexer_instance}::AddExitFilter cmdprefix</p><p>cmdprefix chan clientaddress clientport</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>multiplexer</b> package provides a generic system for one-to-many communication utilizing sockets. For example, think of a chat system where one user sends a message which is then broadcast to all the other connected users.</p>
<p>It is possible to have different multiplexers running concurrently.</p>
<dl> 
<dt><b>::multiplexer::create</b></dt> 
<dd>The <b>create</b> command creates a new multiplexer 'instance'. For example:</dd>
</dl> <pre>set mp [::multiplexer::create]</pre> <dl> 
 
<dd>This instance can then be manipulated like so:</dd>
</dl> <pre>${mp}::Init 35100</pre> <dl> 
<dt><b>${multiplexer_instance}::Init</b> <i>port</i></dt> 
<dd>This starts the multiplexer listening on the specified port.</dd> 
<dt><b>${multiplexer_instance}::Config</b> <i>key</i> <i>value</i></dt> 
<dd>Use <b>Config</b> to configure the multiplexer instance. Configuration options currently include:</dd>
</dl> <dl> 
<dt><b>sendtoorigin</b></dt> 
<dd>A boolean flag. If <b>true</b>, the sender will receive a copy of the sent message. Defaults to <b>false</b>.</dd> 
<dt><b>debuglevel</b></dt> 
<dd>Sets the debug level to use for the multiplexer instance, according to those specified by the <b>logger</b> package (debug, info, notice, warn, error, critical).</dd>
</dl> <dl> 
<dt><b>${multiplexer_instance}::AddFilter</b> <i>cmdprefix</i></dt> 
<dd>Command to add a filter for data that passes through the multiplexer instance. The registered <i>cmdprefix</i> is called when data arrives at a multiplexer instance. If there is more than one filter command registered at the instance they will be called in the order of registristation, and each filter will get the result of the preceding filter as its argument. The first filter gets the incoming data as its argument. The result returned by the last filter is the data which will be broadcast to all clients of the multiplexer instance. The command prefix is called as</dd>
</dl> <dl> 
<dt><b>cmdprefix</b> <i>data</i> <i>chan</i> <i>clientaddress</i> <i>clientport</i></dt> 
<dd>Takes the incoming <i>data</i>, modifies it, and returns that as its result. The last three arguments contain information about the client which sent the data to filter: The channel connecting us to the client, its ip-address, and its ip-port.</dd>
</dl> <dl> 
<dt><b>${multiplexer_instance}::AddAccessFilter</b> <i>cmdprefix</i></dt> 
<dd>Command to add an access filter. The registered <i>cmdprefix</i> is called when a new client socket tries to connect to the multixer instance. If there is more than one access filter command registered at the instance they will be called in the order of registristation. If any of the called commands returns <b>-1</b> the access to the multiplexer instance is denied and the client channel is closed immediately. Any other result grants the client access to the multiplexer instance. The command prefix is called as</dd>
</dl> <dl> 
<dt><b>cmdprefix</b> <i>chan</i> <i>clientaddress</i> <i>clientport</i></dt> 
<dd>The arguments contain information about the client which tries to connected to the instance: The channel connecting us to the client, its ip-address, and its ip-port.</dd>
</dl> <dl> 
<dt><b>${multiplexer_instance}::AddExitFilter</b> <i>cmdprefix</i></dt> 
<dd>Adds filter to be run when client socket generates an EOF condition. The registered <i>cmdprefix</i> is called when a client socket of the multixer signals EOF. If there is more than one exit filter command registered at the instance they will be called in the order of registristation. Errors thrown by an exit filter are ignored, but logged. Any result returned by an exit filter is ignored. The command prefix is called as</dd>
</dl> <dl> 
<dt><b>cmdprefix</b> <i>chan</i> <i>clientaddress</i> <i>clientport</i></dt> 
<dd>The arguments contain information about the client which signaled the EOF: The channel connecting us to the client, its ip-address, and its ip-port.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>multiplexer</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>chat, multiplexer</p> <h2>CATEGORY</h2>
<p>Programming tools</p>
