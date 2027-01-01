---
title: "nns_server(3)"
name: "nns_server"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nns_server/"
description: "nameserv::server – Name service facility, Server"
---

<p>nameserv::server – Name service facility, Server</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require nameserv::server ?0.3.3?</p><p>package require comm</p><p>package require interp</p><p>package require logger</p><p>::nameserv::server::start</p><p>::nameserv::server::stop</p><p>::nameserv::server::active?</p><p>::nameserv::server::cget -option</p><p>::nameserv::server::configure</p><p>::nameserv::server::configure -option</p><p>::nameserv::server::configure -option value...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Please read <i>Name service facility, introduction</i> first.</p>
<p>This package provides an implementation of the serviver side of the name service facility queried by the client provided by the package <b>nameserv</b>. All information required by the server will be held in memory. There is no persistent state.</p>
<p>This service is built in top of and for the package <b>comm</b>. It has nothing to do with the Internet's Domain Name System. If the reader is looking for a package dealing with that please see Tcllib's packages <b>dns</b> and <b>resolv</b>.</p>
<p>This server supports the <i>Core</i> protocol feature, and since version 0.3 the <i>Search/Continuous</i> feature as well.</p> <h2>API</h2>
<p>The package exports five commands, as specified below:</p>
<dl> 
<dt><b>::nameserv::server::start</b></dt> 
<dd>This command starts the server and causes it to listen on the configured port. From now on clients are able to connect and make requests. The result of the command is the empty string. <p>Note that any incoming requests will only be handled if the application the server is part of does enter an event loop after this command has been run.</p> </dd> 
<dt><b>::nameserv::server::stop</b></dt> 
<dd>Invoking this command stops the server and releases all information it had. Existing connections are shut down, and no new connections will be accepted any longer. The result of the command is the empty string.</dd> 
<dt><b>::nameserv::server::active?</b></dt> 
<dd>This command returns a boolean value indicating the state of the server. The result will be <b>true</b> if the server is active, i.e. has been started, and <b>false</b> otherwise.</dd> 
<dt><b>::nameserv::server::cget</b> <b>-option</b></dt> 
<dd>This command returns the currently configured value for the specified <b>-option</b>. The list of supported options and their meaning can be found in section <b>OPTIONS</b>.</dd> 
<dt><b>::nameserv::server::configure</b></dt> 
<dd>In this form the command returns a dictionary of all supported options, and their current values. The list of supported options and their meaning can be found in section <b>OPTIONS</b>.</dd> 
<dt><b>::nameserv::server::configure</b> <b>-option</b></dt> 
<dd>In this form the command is an alias for &quot;<b>::nameserv::server::cget</b> <b>-option</b>&quot;. The list of supported options and their meaning can be found in section <b>OPTIONS</b>.</dd> 
<dt><b>::nameserv::server::configure</b> <b>-option</b> <i>value</i>...</dt> 
<dd>In this form the command is used to configure one or more of the supported options. At least one option has to be specified, and each option is followed by its new value. The list of supported options and their meaning can be found in section <b>OPTIONS</b>. <p>This form can be used only if the server is not active, i.e. has not been started yet, or has been stopped. While the server is active it cannot be reconfigured.</p> </dd>
</dl> <h2>OPTIONS</h2>
<p>The options supported by the server are for the specification of the TCP port to listen on, and whether to accept non-local connections or not. They are:</p>
<dl> 
<dt><b>-localonly</b> <i>bool</i></dt> 
<dd>This option specifies whether to accept only local connections (-localonly 1) or remote connections as well (-localonly 0). The default is to accept only local connections.</dd> 
<dt><b>-port</b> <i>number</i></dt> 
<dd>This option specifies the port the name service will listen on after it has been started. It has to be a positive integer number (&gt; 0) not greater than 65536 (unsigned short). The initial default is the number returned by the command <b>::nameserv::server::common::port</b>, as provided by the package <b>::nameserv::server::common</b>.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt>0.3</dt> 
<dd>Extended the server with the ability to perform asynchronous and continuous searches.</dd> 
<dt>0.2</dt> 
<dd>Changed name of -local switch to -localonly.</dd> 
<dt>0.1</dt> 
<dd>Initial implementation of the server.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>nameserv</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>nameserv::client(3tcl), nameserv::common(3tcl)</p> <h2>KEYWORDS</h2>
<p>name service, server</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007-2008 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
