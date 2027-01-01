---
title: "nns(1)"
name: "nns"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nns/"
description: "nns – Name service facility, Commandline Client Application"
---

<p>nns – Name service facility, Commandline Client Application</p> <h2>SYNOPSIS</h2>
<p>nns bind ?-host host? ?-port port? name data</p><p>nns search ?-host host? ?-port port? ?-continuous? ?pattern?</p><p>nns ident ?-host host? ?-port port?</p><p>nns who</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Please read <i>Name service facility, introduction</i> first.</p>
<p>The application described by this document, <b>nns</b>, is a simple command line client for the nano name service facility provided by the Tcllib packages <b>nameserv</b>, and <b>nameserv::server</b>. Beyond that the application's sources also serve as an example of how to use the client package <b>nameserv</b>. All abilities of a client are covered, from configuration to registration of names to searching.</p>
<p>This name service facility has nothing to do with the Internet's <i>Domain Name System</i>, otherwise known as <i>DNS</i>. If the reader is looking for a package dealing with that please see either of the packages <b>dns</b> and <b>resolv</b>, both found in Tcllib too.</p> <h3>USE CASES</h3>
<p><b>nns</b> was written with the following two main use cases in mind.</p>
<dl> 
<dt>[1]</dt> 
<dd>Registration of a name/data pair in the name service.</dd> 
<dt>[2]</dt> 
<dd>Searching the name service for entries matching a glob pattern.</dd>
</dl>
<p>Beyond the above we also want to be able to identify the client, and get information about the name service.</p> <h3>COMMAND LINE</h3>
<dl> 
<dt><b>nns</b> <b>bind</b> ?<b>-host</b> <i>host</i>? ?<b>-port</b> <i>port</i>? <i>name</i> <i>data</i></dt> 
<dd>This form registers the <i>name</i>/<i>data</i> pair in the specified name service. In this form the command will <i>not</i> exit to keep the registration alive. The user has to kill it explicitly, either by sending a signal, or through the job-control facilities of the shell in use. It will especially survive the loss of the connection to the name service and reestablish the <i>name</i>/<i>data</i> pair when the connection is restored. <p>The options to specify the name service will be explained later, in section <b>OPTIONS</b>.</p> </dd> 
<dt><b>nns</b> <b>search</b> ?<b>-host</b> <i>host</i>? ?<b>-port</b> <i>port</i>? ?<b>-continuous</b>? ?<i>pattern</i>?</dt> 
<dd>This form searches the specified name service for entries matching the glob-<i>pattern</i> and prints them to stdout, with each entry on its own line. If no pattern is specified it defaults to <b>*</b>, matching everything. <p>The options to specify the name service will be explained later, in section <b>OPTIONS</b>.</p> <p>If the option <b>-continuous</b> is specified the client will not exit after performing the search, but start to continuously monitor the service for changes to the set of matching entries, appropriately updating the display as changes arrive. In that form it will especially also survive the loss of the connection to the name service and reestablish the search when the connection is restored.</p> </dd> 
<dt><b>nns</b> <b>ident</b> ?<b>-host</b> <i>host</i>? ?<b>-port</b> <i>port</i>?</dt> 
<dd>This form asks the specified name service for the version and features of the name service protocol it supports and prints the results to stdout. <p>The options to specify the name service will be explained later, in section <b>OPTIONS</b>.</p> </dd> 
<dt><b>nns</b> <b>who</b></dt> 
<dd>This form prints name, version, and protocol version of the application to stdout.</dd>
</dl> <h3>OPTIONS</h3>
<p>This section describes all the options available to the user of the application</p>
<dl> 
<dt><b>-host</b> name|ipaddress</dt> 
<dd>If this option is not specified it defaults to <b>localhost</b>. It specifies the name or ip-address of the host the name service to talk to is running on.</dd> 
<dt><b>-port</b> number</dt> 
<dd>If this option is not specified it defaults to <b>38573</b>. It specifies the TCP port the name service to talk to is listening on for requests.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>nameserv</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>nameserv(3tcl), nameserv::common(3tcl)</p> <h2>KEYWORDS</h2>
<p>application, client, name service</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007-2008 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
