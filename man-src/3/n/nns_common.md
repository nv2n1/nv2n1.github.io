---
title: "nns_common(3)"
name: "nns_common"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nns_common/"
description: "nameserv::common – Name service facility, shared definitions"
---

<p>nameserv::common – Name service facility, shared definitions</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require nameserv::common ?0.2?</p><p>::nameserv::common::port</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Please read <i>Name service facility, introduction</i> first.</p>
<p>This package is internal and of no interest to users. It provides the commands of the name service facility which are shared by the client and server implemented by the packages <b>nameserv::server</b> and <b>nameserv</b> (the client).</p>
<p>This service is built in top of and for the package <b>comm</b>. It has nothing to do with the Internet's Domain Name System. If the reader is looking for a package dealing with that please see Tcllib's packages <b>dns</b> and <b>resolv</b>.</p> <h2>API</h2>
<p>The package exports a single command, as specified below:</p>
<dl> 
<dt><b>::nameserv::common::port</b></dt> 
<dd>The result returned by the command is the id of the default TCP/IP port a nameservice server will listen on, and a name service client will try to connect to.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>nameserv</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>nameserv::client(3tcl), nameserv::server(3tcl)</p> <h2>KEYWORDS</h2>
<p>client, name service, server</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007-2008 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
