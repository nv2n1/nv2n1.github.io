---
title: "Net::EPP(3)"
name: "net-epp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp/"
description: "Net::EPP – a Perl library for the Extensible Provisioning Protocol (EPP)."
---

<p>Net::EPP – a Perl library for the Extensible Provisioning Protocol (EPP).</p> <h2>DESCRIPTION</h2>
<p>EPP is the Extensible Provisioning Protocol. EPP (defined in STD 69 &lt;https://www.rfc-editor.org/info/std69&gt;) is an application-layer client-server protocol for the provisioning and management of objects stored in a shared central repository. Specified in XML, the protocol defines generic object management operations and an extensible framework that maps protocol operations to objects. As of writing, its only well-developed application is the provisioning of domain names, hosts, and related contact details.</p>
<p>This package offers a number of Perl modules which implement various EPP- related functions:</p>
<ul> <li>a low-level protocol implementation (Net::EPP::Protocol);</li> <li>a low-level client (Net::EPP::Client);</li> <li>a high(er)-level client (Net::EPP::Simple);</li> <li>an EPP frame builder (Net::EPP::Frame);</li> <li>a utility library to export EPP response codes (Net::EPP::ResponseCodes).</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>Net::EPP::Server - an EPP server implementation.</li> <li>App::pepper - a command-line EPP client.</li>
</ul> <h2>AUTHORS</h2>
<p>This module is maintained by Gavin Brown &lt;https://metacpan.org/author/GBROWN&gt;, with the assistance of other contributors around the world, including (but not limited to):</p>
<ul> <li>Rick Jansen</li> <li>Mike Kefeder</li> <li>Sage Weil</li> <li>Eberhard Lisse</li> <li>Yulya Shtyryakova</li> <li>Ilya Chesnokov</li> <li>Simon Cozens</li> <li>Patrick Mevzek</li> <li>Alexander Biehl</li> <li>Christian Maile</li> <li>Tony Finch</li>
</ul> <h2>COPYRIGHT</h2>
<p>This module is (c) 2008 - 2023 CentralNic Ltd and 2024 Gavin Brown. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
