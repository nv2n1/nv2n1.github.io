---
title: "Net::Abuse::Utils(3)"
name: "net-abuse-utils"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-abuse-utils/"
description: "Net::Abuse::Utils – Routines useful for processing network abuse"
---

<p>Net::Abuse::Utils – Routines useful for processing network abuse</p> <h2>VERSION</h2>
<p>version 0.27</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Abuse::Utils qw( :all );
    print "IP Whois Contacts: ", join( ' ', get_ipwi_contacts($ip) ), "\n";
    print "Abuse.net Contacts: ", get_abusenet_contact($domain), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>Net::Abuse::Utils provides several functions useful for determining information about an IP address including contact/reporting addresses, ASN/network info, reverse dns, and DNSBL listing status. Functions which take an IP accept either IPv6 or IPv4 IPs unless indicated otherwise.</p> <h2>CONFIGURATION</h2>
<p>There is a @RESOLVERS package variable you can use to specify name servers different than the systems nameservers for queries from this module. If you intend to use Google's nameservers here, please see This issue on GitHub for a note of caution &lt;https://github.com/mikegrb/Net-Abuse-Utils/issues/9#issuecomment-24387435&gt;.</p> <h2>FUNCTIONS</h2>
<p>The following functions are exportable from this module. You may import all of them into your namespace with the &quot;:all&quot; tag.</p> <h3>get_asn_info ( IP )</h3>
<p>Returns a list containing (ASN, Network/Mask, CC code, RIR, modified date) for the network announcing &quot;IP&quot;.</p> <h3>get_all_asn_info ( IP )</h3>
<p>Returns a reference to a list of listrefs containing ASN(s), Network,Mask, CC code, RIR, and modified date fall all networks announcing &quot;IP&quot;.</p> <h3>get_peer_info ( IP )</h3>
<p>IPv4 Only. Returns an array of hash references containing (ASN, Network/Mask, CC code, RIR, modified date) for the peers of the network announcing &quot;IP&quot;.</p> <h3>get_as_description ( ASN )</h3>
<p>Returns the AS description for &quot;ASN&quot;.</p> <h3>get_as_company ( ASN )</h3>
<p>Similar to &quot;get_as_description&quot; but attempts to clean it up some before returning it.</p> <h3>get_soa_contact( IP )</h3>
<p>Returns the SOA contact email address for the reverse DNS /24 zone containing &quot;IP&quot;.</p> <h3>get_ipwi_contacts( IP )</h3>
<p>Returns a list of all email addresses found in whois information for &quot;IP&quot; with duplicates removed.</p> <h3>get_rdns( IP )</h3>
<p>Returns the reverse PTR for &quot;IP&quot;.</p> <h3>get_dnsbl_listing( IP, DNSBL zone )</h3>
<p>IPv4 Only. Returns the listing text for &quot;IP&quot; for the designated DNSBL. &quot;DNSBL zone&quot; should be the zone used for looking up addresses in the blocking list.</p> <h3>get_ip_country( IP )</h3>
<p>Returns the 2 letter country code for &quot;IP&quot;.</p> <h3>get_asn_country( ASN )</h3>
<p>Returns the 2 letter country code for &quot;ASN&quot;.</p> <h3>get_abusenet_contact ( domain )</h3>
<p>Returns the abuse.net listed contact email addresses for &quot;domain&quot;.</p> <h3>is_ip ( IP )</h3>
<p>Returns true if &quot;IP&quot; looks like an IP, false otherwise.</p> <h3>get_domain ( IP )</h3>
<p>Takes a hostname and attempts to return the domain name.</p> <h3>get_malware ( md5 )</h3>
<p>Takes a malware md5 hash and tests it against http://www.team-cymru.org/Services/MHR. Returns a HASHREF of last_seen and detection_rate.</p> <h2>DIAGNOSTICS</h2>
<p>Each subroutine will return undef if unsuccessful. In the future, debugging output will be available.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>There are two commented out lines that can be uncommented to enable Memoize support. I haven't yet decided whether to include this option by default. It may be made available in the future via an import flag to use.</p> <h2>DEPENDENCIES</h2>
<p>This module makes use of the following modules:</p>
<p>Net::IP, Net::DNS, Net::Whois::IP, and Email::Address::XS</p> <h2>BUGS AND LIMITATIONS</h2>
<p>There are no known bugs in this module. Please report problems to Michael Greb (mgreb@linode.com)</p>
<p>Patches are welcome.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was inspired by Karsten M. Self's SpamTools shell scripts, available at http://linuxmafia.com/~karsten/.</p>
<p>Thanks as well to my employer, Linode.com, for allowing me the time to work on this module.</p>
<p>Rik Rose, Jon Honeycutt, Brandon Hale, TJ Fontaine, A. Pagaltzis, and Heidi Greb all provided invaluable input during the development of this module.</p> <h2>SEE ALSO</h2>
<p>For a detailed usage example, please see examples/ip-info.pl included in this module's distribution.</p> <h2>AUTHORS</h2>
<ul> <li>mikegrb &lt;michael@thegrebs.com&gt;</li> <li>Wes Young &lt;github@barely3am.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Mike Greb.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>AUTHORS</h2>
<ul> <li>mikegrb &lt;michael@thegrebs.com&gt;</li> <li>Wes Young &lt;github@barely3am.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013-2018 by Michael Greb</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>AUTHORS</h2>
<ul> <li>mikegrb &lt;michael@thegrebs.com&gt;</li> <li>Wes Young &lt;github@barely3am.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by =over 4.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
