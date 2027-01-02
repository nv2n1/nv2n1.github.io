---
title: "Mail::DMARC::Base(3)"
name: "mail-dmarc-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dmarc-base/"
description: "Mail::DMARC::Base – DMARC utility functions"
---

<p>Mail::DMARC::Base – DMARC utility functions</p> <h2>VERSION</h2>
<p>version 1.20260306</p> <h2>METHODS</h2> <h3>is_public_suffix</h3>
<p>Determines if part of a domain is a Top Level Domain (TLD). Examples of TLDs are com, net, org, co.ok, am, and us.</p>
<p>Determination is made by consulting a Public Suffix List. The included PSL is from mozilla.org. See http://publicsuffix.org/list/ for more information, and a link to download the latest PSL.</p> <h3>update_psl_file</h3>
<p>Download a new Public Suffix List file from mozilla and update the installed file with the new copy.</p> <h3>has_dns_rr</h3>
<p>Determine if a DNS Resource Record of the specified type exists at the DNS name provided.</p> <h3>get_resolver</h3>
<p>Returns a (cached) Net::DNS::Resolver object</p> <h3>set_resolver</h3>
<p>Set the Net::DNS::Resolver object to be used for lookups</p> <h3>is_valid_ip</h3>
<p>Determines if the supplied IP address is a valid IPv4 or IPv6 address.</p> <h3>is_valid_domain</h3>
<p>Determine if a string is a legal RFC 1034 or 1101 host name.</p>
<p>Half the reason to test for domain validity is to shave seconds off our processing time by not having to process DNS queries for illegal host names. The other half is to raise exceptions if methods are being called incorrectly.</p> <h2>SEE ALSO</h2>
<p>Mozilla Public Suffix List: http://publicsuffix.org/list/</p> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Matt Simerson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
