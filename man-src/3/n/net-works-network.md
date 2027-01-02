---
title: "Net::Works::Network(3)"
name: "net-works-network"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-works-network/"
description: "Net::Works::Network – An object representing a single IP address (4 or 6) subnet"
---

<p>Net::Works::Network – An object representing a single IP address (4 or 6) subnet</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Works::Network;
  my $network = Net::Works::Network-&gt;new_from_string( string =&gt; '192.0.2.0/24' );
  print $network-&gt;as_string();          # 192.0.2.0/24
  print $network-&gt;prefix_length();        # 24
  print $network-&gt;bits();               # 32
  print $network-&gt;version();            # 4
  my $first_address = $network-&gt;first();
  print $first_address-&gt;as_string();    # 192.0.2.0
  my $last_address = $network-&gt;last();
  print $last_address-&gt;as_string();     # 192.0.2.255
  my $iterator = $network-&gt;iterator();
  while ( my $ip = $iterator-&gt;() ) { print $ip . "\n"; }
  my $network_32 = Net::Works::Network-&gt;new_from_string( string =&gt; '192.0.2.4/32' );
  print $network_32-&gt;max_prefix_length(); # 30
  # All methods work with IPv4 and IPv6 subnets
  my $ipv6_network = Net::Works::Network-&gt;new_from_string( string =&gt; '2001:db8::/48' );
  my @subnets = Net::Works::Network-&gt;range_as_subnets( '192.0.2.1', '192.0.2.32' );
  print $_-&gt;as_string, "\n" for @subnets;
  # 192.0.2.1/32
  # 192.0.2.2/31
  # 192.0.2.4/30
  # 192.0.2.8/29
  # 192.0.2.16/28
  # 192.0.2.32/32</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class represent an IP address network. It can handle both IPv4 and IPv6 subnets. It provides various methods for getting information about the subnet.</p>
<p>For IPv6, it uses 128-bit integers (via Math::Int128) to represent the numeric value of an address as needed.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>Net::Works::Network-&gt;new_from_string( ... )</h3>
<p>This method takes a &quot;string&quot; parameter and an optional &quot;version&quot; parameter. The &quot;string&quot; parameter should be a string representation of an IP address subnet, e.g., &quot;192.0.2.0/24&quot;.</p>

<pre>    my $network = Net::Works::Network-&gt;new_from_string(
        string =&gt; '192.0.2.0/24'
    );
    print $network-&gt;as_string; # 192.0.2.0/24
</pre>
<p>The &quot;version&quot; parameter should be either 4 or 6, but you don't really need this unless you're trying to force a dotted quad to be interpreted as an IPv6 network or to a force an IPv6 address colon-separated hex number to be interpreted as an IPv4 network.</p>
<p>If you pass an IPv4 network but specify the version as 6 then we will add 96 to the netmask.</p>

<pre>    my $network = Net::Works::Network-&gt;new_from_string(
        string  =&gt; '192.0.2.0/24',
        version =&gt; 6,
    );
    print $network-&gt;as_string; # ::192.0.2.0/120
</pre> <h3>Net::Works::Network-&gt;new_from_integer( ... )</h3>
<p>This method takes an &quot;integer&quot; parameter, &quot;prefix_length&quot; parameter, and an optional &quot;version&quot; parameter. The &quot;integer&quot; parameter should be an integer representation of an IP within the subnet. The &quot;prefix_length&quot; parameter should be an integer between 0 and 32 for IPv4 or 0 and 128 for IPv6. The &quot;version&quot; parameter should be either 4 or 6.</p>
<p>Note that if you are passing an IPv4 address that you want treated as an IPv6 address you need to manually add 96 to the &quot;prefix_length&quot; yourself.</p> <h3>$network-&gt;<b>as_string()</b></h3>
<p>Returns a string representation of the network like &quot;192.0.2.0/24&quot; or &quot;2001:db8::/48&quot;. The IP address in the string is the first address within the subnet.</p> <h3>$network-&gt;<b>version()</b></h3>
<p>Returns a 4 or 6 to indicate whether this is an IPv4 or IPv6 network.</p> <h3>$network-&gt;<b>prefix_length()</b></h3>
<p>Returns the length of the netmask as an integer.</p> <h3>$network-&gt;<b>bits()</b></h3>
<p>Returns the number of bit of an address in the network, which is either 32 (IPv4) or 128 (IPv6).</p> <h3>$network-&gt;<b>max_prefix_length()</b></h3>
<p>This returns the maximum possible numeric subnet that this network could fit in. In other words, the 192.0.2.0/28 subnet could be part of the 192.0.2.0/23 subnet, so this returns 23.</p> <h3>$network-&gt;<b>first()</b></h3>
<p>Returns the first IP in the network as an Net::Works::Address object.</p> <h3>$network-&gt;<b>first_as_integer()</b></h3>
<p>Returns the first IP in the network as an integer. This may be a Math::Int128 object.</p> <h3>$network-&gt;<b>last()</b></h3>
<p>Returns the last IP in the network as an Net::Works::Address object.</p> <h3>$network-&gt;<b>last_as_integer()</b></h3>
<p>Returns the last IP in the network as an integer. This may be a Math::Int128 object.</p> <h3>$network-&gt;<b>is_single_address()</b></h3>
<p>Returns true if the network contains just a single address (/32 in IPv4 or /128 in IPv6).</p> <h3>$network-&gt;<b>iterator()</b></h3>
<p>This returns an anonymous sub that returns one IP address in the range each time it's called.</p>
<p>For single address subnets (/32 or /128), this returns a single address.</p>
<p>When it has exhausted all the addresses in the network, it returns &quot;undef&quot;</p> <h3>$network-&gt;contains($address_or_network)</h3>
<p>This method accepts a single Net::Works::Address or Net::Works::Network object. It returns true if the given address or network is contained by the network it is called on. Note that a network always contains itself.</p> <h3>$network-&gt;<b>split()</b></h3>
<p>This returns a list of two new network objects representing the original network split into two halves. For example, splitting &quot;192.0.2.0/24&quot; returns &quot;192.0.2.0/25&quot; and &quot;192.0.2.128/25&quot;.</p>
<p>If the original networks is a single address network (a /32 in IPv4 or /128 in IPv6) then this method returns an empty list.</p> <h3>Net::Works::Network-&gt;range_as_subnets( $first_address, $last_address, $version )</h3>
<p>Given two IP addresses as strings, this method breaks the range up into the largest subnets that include all the IP addresses in the range (including the two passed to this method).</p>
<p>This method also excludes any reserved subnets such as the RFC1918 &lt;http://tools.ietf.org/html/rfc1918&gt; IPv4 private address space, RFC5735 &lt;http://tools.ietf.org/html/rfc5735&gt; IPv4 special-use address space and RFC5156 &lt;http://tools.ietf.org/html/rfc5156&gt; IPv6 special-use address space.</p>
<p>An overview can be found at the IANA IPv4 &lt;http://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml&gt; and IPv6 &lt;http://www.iana.org/assignments/iana-ipv6-special-registry/iana-ipv6-special-registry.xhtml&gt; special-purpose address registries.</p>
<p>The networks currently treated as reserved are:</p>

<pre>    0.0.0.0/8
    10.0.0.0/8
    100.64.0.0/10
    127.0.0.0/8
    169.254.0.0/16
    172.16.0.0/12
    192.0.0.0/29
    192.0.2.0/24
    192.88.99.0/24
    192.168.0.0/16
    198.18.0.0/15
    198.51.100.0/24
    203.0.113.0/24
    224.0.0.0/4
    240.0.0.0/4
    100::/64
    2001::/23
    2001:db8::/32
    fc00::/7
    fe80::/10
    ff00::/8
</pre>
<p>This method works with both IPv4 and IPv6 addresses. You can pass an explicit version as the final argument. If you don't, we check whether either address contains a colon (:). If either of them does, we assume you want IPv6 subnets.</p>
<p>When given an IPv6 range that includes the first 32 bits of addresses (the IPv4 space), both IPv4 <i>and</i> IPv6 reserved networks are removed from the range.</p> <h2>OVERLOADING</h2>
<p>This class overloads comparison, allowing you to compare two objects and to sort them (either as numbers or strings). Objects are compared based on the first IP address in their networks, and then by prefix length if they have the same starting address.</p>
<p>It also overloads stringification to call the &quot;$network-&gt;as_string()&quot; method.</p> <h2>DEPRECATED METHODS AND ATTRIBUTES</h2>
<p>Prior to version 0.17, this package referred to the prefix length as mask length. The &quot;mask_length()&quot; and &quot;max_mask_length()&quot; methods are deprecated, and will probably start warning in a future release. In addition, passing a &quot;mask_length&quot; key to the &quot;new_from_integer()&quot; constructor has been replaced by &quot;prefix_length&quot;. The old key will continue to work for now but may start warning in a future release.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Greg Oschwald &lt;oschwald@cpan.org&gt;</li> <li>Olaf Alders &lt;oalders@wundercounter.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
