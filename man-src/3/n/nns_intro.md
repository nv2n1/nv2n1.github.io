---
title: "nns_intro(3)"
name: "nns_intro"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nns_intro/"
description: "nns_intro – Name service facility, introduction"
---

<p>nns_intro – Name service facility, introduction</p> <h2>DESCRIPTION</h2>
<p><i>nns</i> (short for <i>nano nameservice</i>) is a facility built for the package <b>comm</b>, adding a simple name service to it. It is also built on top of <b>comm</b>, using it for the exchange of messages between the client and server parts.</p>
<p>This name service facility has nothing to do with the Internet's <i>Domain Name System</i>, otherwise known as <i>DNS</i>. If the reader is looking for a package dealing with that please see either of the packages <b>dns</b> and <b>resolv</b>, both found in Tcllib too.</p>
<p>Tcllib provides 2 applications and 4 packages which are working together and provide access to the facility at different levels.</p> <h2>APPLICATIONS</h2>
<p>The application <b>nnsd</b> provides a simple name server which can be run by anybody anywhere on their system, as they see fit. It is also an example on the use of the server-side package <b>nameserv::server</b>.</p>
<p>Complementing this server is the <b>nns</b> client application. A possible, but no very sensible use would be to enter name/port bindings into a server from a shell script. Not sensible, as shell scripts normally do not provide a <b>comm</b>-based service.</p>
<p>The only case for this to make some sense would be in a shell script wrapped around a Tcl script FOO which is using comm, to register the listening port used by FOO. However even there it would much more sensible to extend FOO to use the nameservice directly. And in regard on how to that <b>nns</b> can be used as both example and template. Beyond that it may also be useful to perform nameservice queries from shell scripts.</p>
<p>The third application, <b>nnslog</b> is a stripped down form of the <b>nns</b> client application. It is reduced to perform a continuous search for all changes and logs all received events to stdout.</p>
<p>Both clients use the <b>nameserv::auto</b> package to automatically hande the loss and restoration of the connection to the server.</p> <h2>PACKAGES</h2>
<p>The two main packages implementing the service are <b>nameserv</b> and <b>nameserv::server</b>, i.e. client and server. The latter has not much of an API, just enough to start, stop, and configure it. See the application <b>nnsd</b> on how to use it.</p>
<p>The basic client, in package <b>nameserv</b>, provides the main API to manipulate and query the service. An example of its use is the application <b>nns</b>.</p>
<p>The second client package, <b>nameserv::auto</b> is API compatible to the basic client, but provides the additional functionality that it will automatically restore data like bound names when the connection to the name service was lost and then reestablished. I.e. it automatically detects the loss of the server and re-enters the data when the server comes back.</p>
<p>The package <b>nameserv::common</b> is of no interest to users. It is an internal package containing code and definitions common to the packages <b>nameserv</b> and <b>nameserv::server</b>.</p>
<p>All packages use the <b>uevent</b> package for the reporting of special circumstances via events, and reserve the uevent-tag <i>nameserv</i> for their exclusive use. All their events will be posted to that tag.</p> <h2>INTERNALS</h2>
<p>The document <i>Name service facility, client/server protocol</i> specifies the protocol used by the packages <b>nameserv</b> and <b>nameserv::server</b> to talk to each other. It is of no interest to users of either the packages or applications.</p>
<p>Developers wishing to modify and/or extend or to just understand the internals of the nameservice facility however are strongly advised to read it.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>nameserv</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>nameserv(3tcl), nameserv::auto(3tcl), nameserv::common(3tcl), nameserv::protocol(3tcl), nameserv::server(3tcl), nnsd(3tcl), nss(3tcl)</p> <h2>KEYWORDS</h2>
<p>client, name service, server</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2008 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
