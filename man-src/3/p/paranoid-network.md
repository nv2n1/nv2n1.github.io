---
title: "Paranoid::Network(3)"
name: "paranoid-network"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-network/"
description: "Paranoid::Network – Network functions for paranoid programs"
---

<p>Paranoid::Network – Network functions for paranoid programs</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Network.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Paranoid::Network;
  $rv  = ipInNetworks($ip, @networks);
  $rv  = hostInDomains($host, @domains);
  $cidr = Paranoid::Network::NETMATCH();
  @ips = extractIPs($string1);
  @ips = extractIPs(@lines);
  $rv  = netIntersect( $cidr1, $cidr2 );</code></pre><h2>DESCRIPTION</h2>
<p>This modules contains functions that may be useful for working with network data. It attempts to be IPv4/IPv6 agnostic, assuming IPv6 support is present. Due to the gradual introduction of IPv6 support into Perl there may be caveats. Please consult Paranoid::Network::Socket for more details.</p>
<p><i>NETMATCH</i> and <i>HOSTNAME_REGEX</i> are not exported by default.</p> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    ipInNetworks hostInDomains extractIPs netIntersect
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    all         @defaults NETMATCH HOSTNAME_REGEX
</pre> <h2>SUBROUTINES/METHODS</h2> <h3>ipInNetworks</h3>
<pre>  $rv = ipInNetworks($ip, @networks);
</pre>
<p>This function checks the passed IP (in string format) against each of the networks or IPs in the list and returns true if there's a match. The list of networks can be either individual IP address or network addresses in CIDR notation or with full netmasks:</p>

<pre>  @networks = qw(127.0.0.1 
                 192.168.0.0/24 
                 172.16.12.0/255.255.240.0);
</pre>
<p>You can safely comingle IPv4 &amp; IPv6 addresses in the list to check against. Addresses not belonging to the same address family as the IP being tested will be ignored.</p>
<p><b>NOTE:</b> IPv4 addresses encoded as IPv6 addresses, e.g.:</p>

<pre>  ::ffff:192.168.0.5
</pre>
<p>are supported, however an IP address submitted in this format as the IP to test for will be converted to a pure IPv4 address and compared only against the IPv4 networks. This is meant as a convenience to the developer supporting dual-stack systems to avoid having to list IPv4 networks in the array twice like so:</p>

<pre>  ::ffff:192.168.0.0/120, 192.168.0.0/24
</pre>
<p>Just list IPv4 as IPv4, IPv6 as IPv6, and this routine will convert IPv6-encoded IPv4 addresses automatically. This would make the following test return a true value:</p>

<pre>  ipInNetworks( '::ffff:192.168.0.5', '192.168.0.0/24' );
</pre>
<p>but</p>

<pre>  ipInNetworks( '::ffff:192.168.0.5', '::ffff:192.168.0.0/120' );
</pre>
<p>return a false value. This may seem counter intuitive, but it simplifies things in (my alternate) reality.</p>
<p>Please note that this automatic conversion only applies to the <b>IP</b> argument, not to any member of the network array.</p> <h3>hostInDomains</h3>
<pre>  $rv = hostInDomains($host, @domains);
</pre>
<p>This function checks the passed hostname (fully qualified) against each of the domains in the list and returns true if there's a match. None of the domains should have the preceding '.' (i.e., 'foo.com' rather than '.foo.com').</p> <h3>NETMATCH</h3>
<pre>  $cidr = Paranoid::Network::NETMATCH();
</pre>
<p>This stores the IP, network address, or domain that matched in <i>ipInNetworks</i> or <i>hostInDomains</i>. This returns <b>undef</b> if any function call fails to make a match.</p> <h3>HOSTNAME_REGEX</h3>
<pre>    $rv = $hostname =~ /^@{[ HOSTNAME_REGEX ]}$/so;
</pre>
<p>This constant is just a regex meant to be a basic sanity check for appropriate hostnames. It is probably overly strict in accordance with outdated RFCs.</p> <h3>extractIPs</h3>
<pre>    @ips = extractIPs($string1);
    @ips = extractIPs(@lines);
</pre>
<p>This function extracts IPv4/IPv6 addresses from arbitrary text. IPv6 support is contingent upon the presence of proper support (please see Paranoid::Network::Socket for more details).</p>
<p>This extracts only IP addresses, not network addresses in CIDR or dotted octet notation. In the case of the latter the netmask will be extracted as an additional address.</p>
<p><b>NOTE:</b> in the interest of performance this function does only rough regex extraction of IP-looking candidates, then runs them through <b>inet_aton</b> (for IPv4) and <b>inet_pton</b> (for IPv6) to see if they successfully convert. Even with the overhead of <b>Paranoid</b> (with debugging and <i>loadModule</i> calls for Socket6 and what-not) it seems that this is an order of a magnitude faster than doing a pure regex extraction &amp; validation of IPv6 addresses.</p>
<p><b>NOTE:</b> Like the <b>ipInNetworks</b> function we filter out IPv4 addresses encoded as IPv6 addresses since that address is already returned as a pure IPv4 address.</p> <h3>netIntersect</h3>
<pre>  $rv = netIntersect( $cidr1, $cidr2 );
</pre>
<p>This function is an IPv4/IPv6 agnostic wrapper for the <b>ipv{4,6}NetIntersect</b> functions provided by Paranoid::Network::IPv{4,6} modules. The return value from which ever function called is passed on directly. Passing this function non-IP or undefined values simply returns a zero.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd> 
<dt>o</dt> 
<dd>Paranoid::Network::Socket</dd> 
<dt>o</dt> 
<dd>Paranoid::Network::IPv4</dd> 
<dt>o</dt> 
<dd>Paranoid::Network::IPv6</dd>
</dl>  <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2020, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2020, Paranoid Inc. (www.paranoid.com)</p>
