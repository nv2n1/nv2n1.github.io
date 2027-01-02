---
title: "App::AllKnowingDNS::Util(3)"
name: "app-allknowingdns-util"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-allknowingdns-util/"
description: "App::AllKnowingDNS::Util – utility functions"
---

<p>App::AllKnowingDNS::Util – utility functions</p> <h2>DESCRIPTION</h2>
<p>Note: User documentation is in all-knowing-dns(1).</p> <h2>FUNCTIONS</h2> <h3>parse_config($lines)</h3>
<p>Parses a block of text as configfile.</p>
<p>Returns a corresponding App::AllKnowingDNS::Config object.</p> <h3>netmask_to_ptrzone($netmask)</h3>
<p>Converts the given netmask to a PTR zone.</p>
<p>Example:</p>

<pre>    my $ptrzone = netmask_to_ptrzone('2001:4d88:100e:ccc0::/64');
    say $ptrzone; # 0.c.c.c.e.0.0.1.8.8.d.4.1.0.0.2.ip6.arpa
</pre>
