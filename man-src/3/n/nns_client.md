---
title: "nns_client(3)"
name: "nns_client"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nns_client/"
description: "nameserv – Name service facility, Client"
---

<p>nameserv – Name service facility, Client</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require nameserv ?0.4.3?</p><p>package require comm</p><p>package require logger</p><p>::nameserv::bind name data</p><p>::nameserv::release</p><p>::nameserv::search ?-async|-continuous? ?pattern?</p><p>::nameserv::protocol</p><p>::nameserv::server_protocol</p><p>::nameserv::server_features</p><p>::nameserv::cget -option</p><p>::nameserv::configure</p><p>::nameserv::configure -option</p><p>::nameserv::configure -option value...</p><p>$result destroy</p><p>$result filled</p><p>$result get name</p><p>$result names</p><p>$result size</p><p>$result getall ?pattern?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Please read <i>Name service facility, introduction</i> first.</p>
<p>This package provides a client for the name service facility implemented by the package <b>nameserv::server</b>.</p>
<p>This service is built in top of and for the package <b>comm</b>. It has nothing to do with the Internet's Domain Name System. If the reader is looking for a package dealing with that please see Tcllib's packages <b>dns</b> and <b>resolv</b>.</p> <h2>API</h2>
<p>The package exports eight commands, as specified below:</p>
<dl> 
<dt><b>::nameserv::bind</b> <i>name</i> <i>data</i></dt> 
<dd>The caller of this command registers the given <i>name</i> as its name in the configured name service, and additionally associates a piece of <i>data</i> with it. The service does nothing with this information beyond storing it and delivering it as part of search results. The meaning is entirely up to the applications using the name service. <p>A generally useful choice would for example be an identifier for a communication endpoint managed by the package <b>comm</b>. Anybody retrieving the name becomes immediately able to talk to this endpoint, i.e. the registering application.</p> <p>Of further importance is that a caller can register itself under more than one name, and each name can have its own piece of <i>data</i>.</p> <p>Note that the name service, and thwerefore this command, will throw an error if the chosen name is already registered.</p> </dd> 
<dt><b>::nameserv::release</b></dt> 
<dd>Invoking this command releases all names (and their data) registered by all previous calls to <b>::nameserv::bind</b> of this client. Note that the name service will run this command implicitly when it loses the connection to this client.</dd> 
<dt><b>::nameserv::search</b> ?<b>-async</b>|<b>-continuous</b>? ?<i>pattern</i>?</dt> 
<dd>This command searches the name service for all registered names matching the specified glob-<i>pattern</i>. If not specified the pattern defaults to <b>*</b>, matching everything. The result of the command is a dictionary mapping the matching names to the data associated with them at <i>bind</i>-time. <p>If either option <b>-async</b> or <b>-continuous</b> were specified the result of this command changes and becomes the Tcl command of an object holding the actual result. These two options are supported if and only if the service the client is connected to supports the protocol feature <i>Search/Continuous</i>.</p> <p>For <b>-async</b> the result object is asynchronously filled with the entries matching the pattern at the time of the search and then not modified any more. The option <b>-continuous</b> extends this behaviour by additionally continuously monitoring the service for the addition and removal of entries which match the pattern, and updating the object's contents appropriately.</p> <p><i>Note</i> that the caller is responsible for configuring the object with a callback for proper notification when the current result (or further changes) arrive.</p> <p>For more information about this object see section <b>ASYNCHRONOUS AND CONTINUOUS SEARCHES</b>.</p> </dd> 
<dt><b>::nameserv::protocol</b></dt> 
<dd>This command returns the highest version of the name service protocol supported by the package.</dd> 
<dt><b>::nameserv::server_protocol</b></dt> 
<dd>This command returns the highest version of the name service protocol supported by the name service the client is currently connected to.</dd> 
<dt><b>::nameserv::server_features</b></dt> 
<dd>This command returns a list containing the names of the features of the name service protocol which are supported by the name service the client is currently connected to.</dd> 
<dt><b>::nameserv::cget</b> <b>-option</b></dt> 
<dd>This command returns the currently configured value for the specified <b>-option</b>. The list of supported options and their meaning can be found in section <b>OPTIONS</b>.</dd> 
<dt><b>::nameserv::configure</b></dt> 
<dd>In this form the command returns a dictionary of all supported options, and their current values. The list of supported options and their meaning can be found in section <b>OPTIONS</b>.</dd> 
<dt><b>::nameserv::configure</b> <b>-option</b></dt> 
<dd>In this form the command is an alias for &quot;<b>::nameserv::cget</b> <b>-option</b>&quot;. The list of supported options and their meaning can be found in section <b>OPTIONS</b>.</dd> 
<dt><b>::nameserv::configure</b> <b>-option</b> <i>value</i>...</dt> 
<dd>In this form the command is used to configure one or more of the supported options. At least one option has to be specified, and each option is followed by its new value. The list of supported options and their meaning can be found in section <b>OPTIONS</b>. <p>This form can be used only as long as the client has not contacted the name service yet. After contact has been made reconfiguration is not possible anymore. This means that this form of the command is for the initalization of the client before it use. The command forcing a contact with the name service are</p> </dd>
</dl> <dl> 
<dt><b>bind</b></dt> 
 
<dt><b>release</b></dt> 
 
<dt><b>search</b></dt> 
 
<dt><b>server_protocol</b></dt> 
 
<dt><b>server_features</b></dt> 

</dl> <h2>CONNECTION HANDLING</h2>
<p>The client automatically connects to the service when one of the commands below is run for the first time, or whenever one of the commands is run after the connection was lost, when it was lost.</p>
<dl> 
<dt><b>bind</b></dt> 
 
<dt><b>release</b></dt> 
 
<dt><b>search</b></dt> 
 
<dt><b>server_protocol</b></dt> 
 
<dt><b>server_features</b></dt> 

</dl>
<p>Since version 0.2 of the client it will generate an event when the connection is lost, allowing higher layers to perform additional actions. This is done via the support package <b>uevent</b>. This and all other name service related packages hereby reserve the uevent-tag <i>nameserv</i>. All their events will be posted to that tag.</p> <h2>EVENTS</h2>
<p>This package generates only one event, <i>lost-connection</i>. The detail information provided to that event is a Tcl dictionary. The only key contained in the dictionnary is <b>reason</b>, and its value will be a string describing why the connection was lost. This string is supplied by the underlying communication package, i.e. <b>comm</b>.</p> <h2>OPTIONS</h2>
<p>The options supported by the client are for the specification of which name service to contact, i.e. of the location of the name service. They are:</p>
<dl> 
<dt><b>-host</b> <i>name</i>|<i>ipaddress</i></dt> 
<dd>This option specifies the host name service to contact is running on, either by <i>name</i>, or by <i>ipaddress</i>. The initial default is <b>localhost</b>, i.e. it is expected to contact a name service running on the same host as the application using this package.</dd> 
<dt><b>-port</b> <i>number</i></dt> 
<dd>This option specifies the port the name service to contact is listening on. It has to be a positive integer number (&gt; 0) not greater than 65536 (unsigned short). The initial default is the number returned by the command <b>::nameserv::common::port</b>, as provided by the package <b>::nameserv::common</b>.</dd>
</dl> <h2>ASYNCHRONOUS AND CONTINUOUS SEARCHES</h2>
<p>Asynchronous and continuous searches are invoked by using either option <b>-async</b> or <b>-continuous</b> as argument to the command <b>::nameserv::search</b>.</p>
<p><i>Note</i> that these two options are supported if and only if the service the client is connected to supports the protocol feature <i>Search/Continuous</i>. The service provided by the package <b>::nameserv::server</b> does this since version 0.3.</p>
<p>For such searches the result of the search command is the Tcl command of an object holding the actual result. The API provided by these objects is:</p>
<dl> 
<dt>Options:</dt> 

</dl> <dl> 
<dt><b>-command</b> <i>command_prefix</i></dt> 
<dd>This option has to be set if a user of the result object wishes to get asynchronous notifications when the search result or changes to it arrive. <p><i>Note</i> that while it is possible to poll for the arrival of the initial search result via the method <b>filled</b>, and for subsequent changes by comparing the output of method <b>getall</b> against a saved copy, this is not the recommended behaviour. Setting the <b>-command</b> callback and processing the notifications as they arrive is much more efficient.</p> <p>The <i>command_prefix</i> is called with two arguments, the type of change, and the data of the change. The type is either <b>add</b> or <b>remove</b>, indicating new data, or deleted data, respectively. The data of the change is always a dictionary listing the added/removed names and their associated data.</p> <p>The first change reported for a search is always the set of matching entries at the time of the search.</p> </dd>
</dl> <dl> 
<dt>Methods:</dt> 

</dl> <dl> 
<dt><b>$result</b> <b>destroy</b></dt> 
<dd>Destroys the object and cancels any continuous monitoring of the service the object may have had active.</dd> 
<dt><b>$result</b> <b>filled</b></dt> 
<dd>The result is a boolean value indicating whether the search result has already arrived (<b>True</b>), or not (<b>False</b>).</dd> 
<dt><b>$result</b> <b>get</b> <i>name</i></dt> 
<dd>Returns the data associated with the given <i>name</i> at <i>bind</i>-time.</dd> 
<dt><b>$result</b> <b>names</b></dt> 
<dd>Returns a list containing all names known to the object at the time of the invokation.</dd> 
<dt><b>$result</b> <b>size</b></dt> 
<dd>Returns an integer value specifying the size of the result at the time of the invokation.</dd> 
<dt><b>$result</b> <b>getall</b> ?<i>pattern</i>?</dt> 
<dd>Returns a dictionary containing the search result at the time of the invokation, mapping the matching names to the data associated with them at <i>bind</i>-time.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt>0.3.1</dt> 
<dd>Fixed SF Bug 1954771.</dd> 
<dt>0.3</dt> 
<dd>Extended the client with the ability to perform asynchronous and continuous searches.</dd> 
<dt>0.2</dt> 
<dd>Extended the client with the ability to generate events when it loses its connection to the name service. Based on package <b>uevent</b>.</dd> 
<dt>0.1</dt> 
<dd>Initial implementation of the client.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>nameserv</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>nameserv::common(3tcl), nameserv::server(3tcl)</p> <h2>KEYWORDS</h2>
<p>client, name service</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007-2008 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
