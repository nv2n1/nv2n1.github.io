---
title: "nns_auto(3)"
name: "nns_auto"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nns_auto/"
description: "nameserv::auto – Name service facility, Client Extension"
---

<p>nameserv::auto – Name service facility, Client Extension</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require nameserv::auto ?0.4?</p><p>package require nameserv</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Please read the document <i>Name service facility, introduction</i> first.</p>
<p>This package provides the <i>exact</i> same API as is provided by package <b>nameserv</b>, i.e. the regular name service client. It differs from the former by taking measures to ensure that longer-lived data, i.e. bound names, continuous and unfullfilled async searches, survive the loss of the connection to the name server as much as is possible.</p>
<p>This means that the bound names and continuous and unfullfilled async searches are remembered client-side and automatically re-entered into the server when the connection comes back after its loss. For bound names there is one important limitation to such restoration: It is possible that a name of this client was bound by a different client while the connection was gone. Such names are fully lost, and the best the package can and will do is to inform the user of this.</p> <h2>API</h2>
<p>The user-visible API is mainly identical to the API of <b>nameserv</b> and is therefore not described here. Please read the documentation of <b>nameserv</b>.</p>
<p>The differences are explained below, in the sections <b>OPTIONS</b> and <b>EVENTS</b>.</p> <h2>OPTIONS</h2>
<p>This package supports all the options of package <b>nameserv</b>, plus one more. The additional option allows the user to specify the time interval between attempts to restore a lost connection.</p>
<dl> 
<dt><b>-delay</b> <i>milliseconds</i></dt> 
<dd>The value of this option is an integer value &gt; 0 which specifies the interval to wait between attempts to restore a lost connection, in milliseconds. The default value is <b>1000</b>, i.e. one second.</dd>
</dl> <h2>EVENTS</h2>
<p>This package generates all of the events of package <b>nameserv</b>, plus two more. Both events are generated for the tag <i>nameserv</i>.</p>
<dl> 
<dt><i>lost-name</i></dt> 
<dd>This event is generated when a bound name is truly lost, i.e. could not be restored after the temporary loss of the connection to the name server. It indicates that a different client took ownership of the name while this client was out of contact. <p>The detail information of the event will be a Tcl dictionary containing two keys, <b>name</b>, and <b>data</b>. Their values hold all the information about the lost name.</p> </dd> 
<dt><i>re-connection</i></dt> 
<dd>This event is generated when the connection to the server is restored. The remembered data has been restored when the event is posted. <p>The event has no detail information.</p> </dd>
</dl> <h2>DESIGN</h2>
<p>The package is implemented on top of the regular nameservice client, i.e. package <b>nameserv</b>. It detects the loss of the connection by listening for <i>lost-connection</i> events, on the tag <i>nameserv</i>.</p>
<p>It reacts to such events by starting a periodic timer and trying to reconnect to the server whenver this timer triggers. On success the timer is canceled, a <i>re-connection</i> event generated, and the package proceeds to re-enter the remembered bound names and continuous searches.</p>
<p>Another loss of the connection, be it during or after re-entering the remembered information simply restarts the timer and subsequent reconnection attempts.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>nameserv</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>nameserv(3tcl)</p> <h2>KEYWORDS</h2>
<p>automatic, client, name service, reconnect, restore</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007-2008 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
