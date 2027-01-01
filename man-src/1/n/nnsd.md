---
title: "nnsd(1)"
name: "nnsd"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nnsd/"
description: "nnsd – Name service facility, Commandline Server Application"
---

<p>nnsd – Name service facility, Commandline Server Application</p> <h2>SYNOPSIS</h2>
<p>nnsd ?-localonly flag? ?-port port?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Please read <i>Name service facility, introduction</i> first.</p>
<p>The application described by this document, <b>nns</b>, is a simple command line server for the nano name service facility provided by the Tcllib packages <b>nameserv</b>, and <b>nameserv::server</b>. Beyond that the application's sources also serve as an example of how to use the server package <b>nameserv::server</b>.</p>
<p>This name service facility has nothing to do with the Internet's <i>Domain Name System</i>, otherwise known as <i>DNS</i>. If the reader is looking for a package dealing with that please see either of the packages <b>dns</b> and <b>resolv</b>, both found in Tcllib too.</p> <h3>USE CASES</h3>
<p><b>nnsd</b> was written with the following main use case in mind.</p>
<dl> 
<dt>[1]</dt> 
<dd>Run a nano name service on some host.</dd>
</dl> <h3>COMMAND LINE</h3>
<dl> 
<dt><b>nnsd</b> ?<b>-localonly</b> <i>flag</i>? ?<b>-port</b> <i>port</i>?</dt> 
<dd>The command configures a server per the specified options and starts it. The command will not exit on its own, as it keeps the name service database wholly in memory. The user has to kill it explicitly, either by sending a a signal, or through the job-control facilities of the shell in use. <p>The options to configure the name service are explained in section <b>OPTIONS</b>.</p> </dd>
</dl> <h3>OPTIONS</h3>
<p>This section describes all the options available to the user of the application</p>
<dl> 
<dt><b>-localonly</b> bool</dt> 
<dd>If this option is not specified it defaults to <b>true</b>, i.e. acceptance of only local connections. The server will accept remote connections, i.e. connections from other hosts, if and only if this option is configured to <b>false</b>.</dd> 
<dt><b>-port</b> number</dt> 
<dd>If this option is not specified it defaults to <b>38573</b>. It specifies the TCP port the server has to listen on for requests.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>nameserv</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>nameserv::common(3tcl), nameserv::server(3tcl)</p> <h2>KEYWORDS</h2>
<p>application, name service, server</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007-2008 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
