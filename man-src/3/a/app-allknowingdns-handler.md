---
title: "App::AllKnowingDNS::Handler(3)"
name: "app-allknowingdns-handler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-allknowingdns-handler/"
description: "App::AllKnowingDNS::Handler – main code of AllKnowingDNS"
---

<p>App::AllKnowingDNS::Handler – main code of AllKnowingDNS</p> <h2>DESCRIPTION</h2>
<p>Note: User documentation is in all-knowing-dns(1).</p>
<p>This module contains the &quot;Net::DNS::Nameserver&quot; handler function.</p> <h2>FUNCTIONS</h2> <h3>reply_handler($config, $qname, $qclass, $qtype, $peerhost)</h3>
<p>Handler to be used for Net::DNS::Nameserver.</p>
<p>Returns DNS RRs for PTR and AAAA queries of zones which are configured in $config.</p> <h2>VERSION</h2>
<p>Version 1.7</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg, &quot;&lt;michael at stapelberg.de&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Michael Stapelberg.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the BSD license.</p>
