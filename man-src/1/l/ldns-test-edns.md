---

title: "ldns-test-edns(1)"
name: "ldns-test-edns"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-test-edns/"
description: "ldns-test-edns – test if dns cache supports EDNS and DNSSEC."
---

<p>ldns-test-edns – test if dns cache supports EDNS and DNSSEC.</p> <h2>SYNOPSIS</h2>
<pre><code>ldns-test-edns [ -i ] { ip }</code></pre><h2>DESCRIPTION</h2>
<p><b>ldns-test-edns</b> tests a DNS cache and checks if it supports EDNS0 and DNSSEC types so that it can be used as a dnssec-enabled DNS cache. It sends two queries to the cache, one for the root key and one for a DS record. These must succeed, the answer must have EDNS, that type and signatures.</p>
<p>If the IP address is good for DNSSEC, it is printed with 'OK'. Otherwise short description is given of the failure. If OK is given, the cache should be good to use as a cache for a local configured DNSSEC validator.</p>
<p>The tool assumes the root is signed and Sweden is signed. Also, the queries are sent with the CD flag, the tool does not check that the results are validated, but that they <b>can</b> be validated.</p> <h2>OPTIONS</h2>
<p><b>-i</b> option enables a mode where the working IP addresses are printed after another, with no other explanations, and if none work or no IP addresses are on the input, 'off' is printed.</p>
<p><b>ldns-test-edns</b> takes one or more IP addresses, it checks them in turn. IPv4 and IPv6 addresses can be given. The exit value is for the last checked IP address: 0 is OK, 1 is failure, 2 is some sort of network failure.</p> <h2>AUTHOR</h2>
<p>Written by the ldns team as an example for ldns usage.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
