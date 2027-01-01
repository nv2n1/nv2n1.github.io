---
title: "nnslog(1)"
name: "nnslog"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nnslog/"
description: "nnslog – Name service facility, Commandline Logging Client Application"
---

<p>nnslog – Name service facility, Commandline Logging Client Application</p> <h2>SYNOPSIS</h2>
<p>nnslog ?-host host? ?-port port?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Please read <i>Name service facility, introduction</i> first.</p>
<p>The application described by this document, <b>nnslog</b>, is a simple command line client for the nano name service facility provided by the Tcllib packages <b>nameserv</b>, and <b>nameserv::server</b>.</p>
<p>It essentially implements &quot;<b>nns</b> search -continuous *&quot;, but uses a different output formatting. Instead of continuously showing the current contents of the server in the terminal it simply logs all received add/remove events to <b>stdout</b>.</p>
<p>This name service facility has nothing to do with the Internet's <i>Domain Name System</i>, otherwise known as <i>DNS</i>. If the reader is looking for a package dealing with that please see either of the packages <b>dns</b> and <b>resolv</b>, both found in Tcllib too.</p> <h3>USE CASES</h3>
<p><b>nnslog</b> was written with the following main use case in mind.</p>
<dl> 
<dt>[1]</dt> 
<dd>Monitoring the name service for all changes and logging them in a text terminal.</dd>
</dl> <h3>COMMAND LINE</h3>
<dl> 
<dt><b>nnslog</b> ?<b>-host</b> <i>host</i>? ?<b>-port</b> <i>port</i>?</dt> 
<dd>The command connects to the specified name service, sets up a search for all changes and then prints all received events to stdout, with each events on its own line. The command will not exit until it is explicitly terminated by the user. It will especially survive the loss of the connection to the name service and reestablish the search and log when the connection is restored. <p>The options to specify the name service will be explained later, in section <b>OPTIONS</b>.</p> </dd>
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
<pre>Copyright (c) 2008 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
