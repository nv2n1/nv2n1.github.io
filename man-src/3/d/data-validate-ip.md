---
title: "Data::Validate::IP(3)"
name: "data-validate-ip"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-validate-ip/"
description: "Data::Validate::IP – IPv4 and IPv6 validation methods"
---

<p>Data::Validate::IP – IPv4 and IPv6 validation methods</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Validate::IP qw(is_ipv4 is_ipv6);
  my $suspect = '1.2.3.4';
  if (is_ipv4($suspect)) {
      print "Looks like an IPv4 address";
  }
  else {
      print "Not an IPv4 address\n";
  }
  $suspect = '::1234';
  if (is_ipv6($suspect)) {
      print "Looks like an IPv6 address";
  }
  else {
      print "Not an IPv6 address\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a number IP address validation subs that both validate and untaint their input. This includes both basic validation (&quot;is_ipv4()&quot; and &quot;is_ipv6()&quot;) and special cases like checking whether an address belongs to a specific network or whether an address is public or private (reserved).</p> <h2>USAGE AND SECURITY RECOMMENDATIONS</h2>
<p>It's important to understand that if &quot;is_ipv4($ip)&quot;, &quot;is_ipv6($ip)&quot;, or &quot;is_ip($ip)&quot; return false, then all other validation functions for that IP address family will <i>also</i> return false. So for example, if &quot;is_ipv4($ip)&quot; returns false, then &quot;is_private_ipv4($ip)&quot; <i>and</i> &quot;is_public_ipv4($ip)&quot; will both also return false.</p>
<p>This means that simply calling &quot;is_private_ipv4($ip)&quot; by itself is not sufficient if you are dealing with untrusted input. You should always check &quot;is_ipv4($ip)&quot; as well. This applies as well when using IPv6 functions or generic functions like &quot;is_private_ip($ip)&quot;.</p>
<p>There are security implications to this around certain oddly formed addresses. Notably, an address like &quot;010.0.0.1&quot; is technically valid, but the operating system will treat &quot;010&quot; as an octal number. That means that &quot;010.0.0.1&quot; is equivalent to &quot;8.0.0.1&quot;, <i>not</i> &quot;10.0.0.1&quot;.</p>
<p>However, this module's &quot;is_ipv4($ip)&quot; and &quot;is_ip($ip)&quot; functions will return false for addresses like &quot;010.0.0.1&quot; which have octal components. And of course that means that it also returns false for &quot;is_private_ipv4($ip)&quot; <i>and</i> &quot;is_public_ipv4($ip)&quot;.</p> <h2>FUNCTIONS</h2>
<p>All of the functions below are exported by default.</p>
<p>All functions return an untainted value if the test passes and undef if it fails. In theory, this means that you should always check for a defined status explicitly but in practice there are no valid IP addresses where the string form evaluates to false in Perl.</p>
<p>Note that none of these functions actually attempt to test whether the given IP address is routable from your device; they are purely semantic checks.</p> <h3>is_ipv4($ip), is_ipv6($ip), is_ip($ip)</h3>
<p>These functions simply check whether the address is a valid IPv4 or IPv6 address.</p> <h3>is_innet_ipv4($ip, $network)</h3>
<p>This subroutine checks whether the address belongs to the given IPv4 network. The $network argument can either be a string in CIDR notation like &quot;15.0.15.0/24&quot; or a NetAddr::IP object.</p>
<p>This subroutine used to accept many more forms of network specifications (anything Net::Netmask accepts) but this has been deprecated.</p> <h3>is_unroutable_ipv4($ip)</h3>
<p>This subroutine checks whether the address belongs to any of several special use IPv4 networks - &quot;0.0.0.0/8&quot;, &quot;100.64.0.0/10&quot;, &quot;192.0.0.0/29&quot;, &quot;198.18.0.0/15&quot;, &quot;240.0.0.0/4&quot; - as defined by RFC 5735 &lt;http://tools.ietf.org/html/rfc5735&gt;, RFC 6333 &lt;http://tools.ietf.org/html/rfc6333&gt;, and RFC 6958 &lt;http://tools.ietf.org/html/rfc6598&gt;.</p>
<p>Arguably, these should be broken down further but this subroutine will always exist for backwards compatibility.</p> <h3>is_private_ipv4($ip)</h3>
<p>This subroutine checks whether the address belongs to any of the private IPv4 networks - &quot;10.0.0.0/8&quot;, &quot;172.16.0.0/12&quot;, &quot;192.168.0.0/16&quot; - as defined by RFC 5735 &lt;http://tools.ietf.org/html/rfc5735&gt;.</p> <h3>is_loopback_ipv4($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv4 loopback network - &quot;127.0.0.0/8&quot; - as defined by RFC 5735 &lt;http://tools.ietf.org/html/rfc5735&gt;.</p> <h3>is_linklocal_ipv4($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv4 link local network - &quot;169.254.0.0/16&quot; - as defined by RFC 5735 &lt;http://tools.ietf.org/html/rfc5735&gt;.</p> <h3>is_testnet_ipv4($ip)</h3>
<p>This subroutine checks whether the address belongs to any of the IPv4 TEST-NET networks for use in documentation and example code - &quot;192.0.2.0/24&quot;, &quot;198.51.100.0/24&quot;, and &quot;203.0.113.0/24&quot; - as defined by RFC 5735 &lt;http://tools.ietf.org/html/rfc5735&gt;.</p> <h3>is_anycast_ipv4($ip)</h3>
<p>This subroutine checks whether the address belongs to the 6to4 relay anycast network - &quot;192.88.99.0/24&quot; - as defined by RFC 5735 &lt;http://tools.ietf.org/html/rfc5735&gt;.</p> <h3>is_multicast_ipv4($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv4 multicast network - &quot;224.0.0.0/4&quot; - as defined by RFC 5735 &lt;http://tools.ietf.org/html/rfc5735&gt;.</p> <h3>is_loopback_ipv6($ip)</h3>
<p>This subroutine checks whether the address is the IPv6 loopback address - &quot;::1/128&quot; - as defined by RFC 4291 &lt;http://tools.ietf.org/html/rfc4291&gt;.</p> <h3>is_ipv4_mapped_ipv6($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv6 IPv4-mapped address network - &quot;::ffff:0:0/96&quot; - as defined by RFC 4291 &lt;http://tools.ietf.org/html/rfc4291&gt;.</p> <h3>is_discard_ipv6($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv6 discard prefix network - &quot;100::/64&quot; - as defined by RFC 6666 &lt;http://tools.ietf.org/html/rfc6666&gt;.</p> <h3>is_special_ipv6($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv6 special network - &quot;2001::/23&quot; - as defined by RFC 2928 &lt;http://tools.ietf.org/html/rfc2928&gt;.</p> <h3>is_teredo_ipv6($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv6 TEREDO network - &quot;2001::/32&quot; - as defined by RFC 4380 &lt;http://tools.ietf.org/html/rfc4380&gt;.</p>
<p>Note that this network is a subnet of the larger special network at &quot;2001::/23&quot;.</p> <h3>is_orchid_ipv6($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv6 ORCHID network - &quot;2001::/32&quot; - as defined by RFC 4380 &lt;http://tools.ietf.org/html/rfc4380&gt;.</p>
<p>Note that this network is a subnet of the larger special network at &quot;2001::/23&quot;.</p>
<p>This network is currently scheduled to be returned to the special pool in March of 2014 unless the IETF extends its use. If that happens this subroutine will continue to exist but will always return false.</p> <h3>is_documentation_ipv6($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv6 documentation network - &quot;2001:DB8::/32&quot; - as defined by RFC 3849 &lt;http://tools.ietf.org/html/rfc3849&gt;.</p> <h3>is_unspecified_ipv6($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv6 unspecified network - &quot;::0/128&quot; - as defined by RFC 4291 &lt;http://tools.ietf.org/html/rfc4291&gt;.. Note that the address in this subnet is neither private nor public.</p> <h3>is_private_ipv6($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv6 private network - &quot;FC00::/7&quot; - as defined by RFC 4193 &lt;http://tools.ietf.org/html/rfc4193&gt;.</p> <h3>is_linklocal_ipv6($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv6 link-local unicast network - &quot;FE80::/10&quot; - as defined by RFC 4291 &lt;http://tools.ietf.org/html/rfc4291&gt;.</p> <h3>is_multicast_ipv6($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv6 multicast network - &quot;FF00::/8&quot; - as defined by RFC 4291 &lt;http://tools.ietf.org/html/rfc4291&gt;.</p> <h3>is_public_ipv4($ip), is_public_ipv6($ip), is_public_ip($ip)</h3>
<p>These subroutines check whether the given IP address belongs to any of the special case networks defined previously. Note that this is <b>not</b> simply the opposite of checking &quot;is_private_ipv4()&quot; or &quot;is_private_ipv6()&quot;. The private networks are a subset of all the special case networks.</p> <h3>is_linklocal_ip($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv4 or IPv6 link-local unicast network.</p> <h3>is_loopback_ip($ip)</h3>
<p>This subroutine checks whether the address is the IPv4 or IPv6 loopback address.</p> <h3>is_multicast_ip($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv4 or IPv6 multicast network.</p> <h3>is_private_ip($ip)</h3>
<p>This subroutine checks whether the address belongs to the IPv4 or IPv6 private network.</p> <h2>OBJECT-ORIENTED INTERFACE</h2>
<p>This module can also be used as a class. You can call &quot;Data::Validate::IP-&gt;new()&quot; to get an object and then call any of the validation subroutines as methods on that object. This is somewhat pointless since the object will never contain any state but this interface is kept for backwards compatibility.</p> <h2>SEE ALSO</h2>
<p>IPv4</p>
<p><b>[RFC 5735] [RFC 1918]</b></p>
<p>IPv6</p>
<p><b>[RFC 2460] [RFC 4193] [RFC 4291] [RFC 6434]</b></p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Richard Sonnen &lt;<i>sonnen@richardsonnen.com</i>&gt; for writing the Data::Validate module.</p>
<p>Thanks to Matt Dainty &lt;<i>matt@bodgit-n-scarper.com</i>&gt; for adding the &quot;is_multicast_ipv4()&quot; and &quot;is_linklocal_ipv4()&quot; code.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-data-validate-ip@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Data-Validate-IP/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Data-Validate-IP can be found at &lt;https://github.com/houseabsolute/Data-Validate-IP&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Neil Neely &lt;neil@neely.cx&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>CONTRIBUTOR</h2>
<p>Gregory Oschwald &lt;goschwald@maxmind.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Neil Neely.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
