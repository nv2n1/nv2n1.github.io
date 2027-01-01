---
title: "udpcluster(3)"
name: "udpcluster"
section: "3"
letter: "u"
url: "/docs/linux/man/3-udpcluster/"
description: "udpcluster – UDP Peer-to-Peer cluster"
---

<p>udpcluster – UDP Peer-to-Peer cluster</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require udpcluster ?0.3.4?</p><p>package require ip</p><p>package require nettool</p><p>package require comm</p><p>package require interp</p><p>package require dicttool</p><p>package require cron</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package is a lightweight alternative to Zeroconf. It utilizes UDP packets to populate a table of services provided by each node on a local network. Each participant broadcasts a key/value list in plain UTF-8 which lists what ports are open, and what protocols are expected on those ports. Developers are free to add any additional key/value pairs beyond those.</p>
<p>Using udpcluster.</p>
<p>For every service you wish to publish invoke:</p>
 <pre>cluster::publish echo@[cluster::macid] {port 10000 protocol echo}
</pre> <p>To query what services are available on the local network:</p> <pre>set results [cluster::search PATTERN]
# And inside that result...
echo@LOCALMACID {
   port 10000
   protocol echo
}
</pre> <p>To unpublish a service:</p> <pre>cluster::unpublish echo@[cluster::macid]
</pre> <p>Results will Historical Notes:</p>
<p>This tool was originally known as nns::cluster, but as development progressed, it was clear that it wasn't interacting with any of the other facilities in NNS.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>nameserv</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>name service, server</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2016-2018 Sean Woods &lt;yoda@etoyoc.com&gt;
</pre>
