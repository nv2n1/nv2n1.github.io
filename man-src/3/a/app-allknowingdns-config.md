---
title: "App::AllKnowingDNS::Config(3)"
name: "app-allknowingdns-config"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-allknowingdns-config/"
description: "App::AllKnowingDNS::Config – configuration object"
---

<p>App::AllKnowingDNS::Config – configuration object</p> <h2>DESCRIPTION</h2>
<p>Note: User documentation is in all-knowing-dns(1).</p>
<p>This module defines an object which holds the parsed version of the AllKnowingDNS configuration file.</p> <h2>FUNCTIONS</h2> <h3>zone_for_ptr($zone)</h3>
<p>Returns the appropriate zone for the given PTR query or undef if there is no appropriate zone.</p>
<p>Example:</p>

<pre>    my $query = '7.c.e.2.3.4.e.f.f.f.b.d.9.1.2.0.' .
                '0.c.c.c.e.0.0.1.8.8.d.4.1.0.0.2.ip6.arpa';
    my $zone = $config-&gt;zone_for_ptr($query);
    return 'NXDOMAIN' unless defined($zone);
    ...
</pre> <h3>zone_for_aaaa($zone)</h3>
<p>Returns the appropriate zone for the given AAAA query or undef if there is no appropriate zone.</p>
<p>Example:</p>

<pre>    my $query = 'ipv6-foo.nutzer.raumzeitlabor.de';
    my $zone = $config-&gt;zone_for_aaaa($query);
    return 'NXDOMAIN' unless defined($zone);
    ...
</pre> <h2>VERSION</h2>
<p>Version 1.7</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg, &quot;&lt;michael at stapelberg.de&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Michael Stapelberg.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the BSD license.</p>
