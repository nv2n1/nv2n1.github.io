---
title: "Paranoid::Network::IPv6(3)"
name: "paranoid-network-ipv6"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-network-ipv6/"
description: "Paranoid::Network::IPv6 – IPv6-related functions"
---

<p>Paranoid::Network::IPv6 – IPv6-related functions</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Network/IPv6.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>    use Paranoid::Network::IPv6;
    @net = ipv6NetConvert($netAddr);
    $rv = ipv6NetIntersect($net1, $net2);</code></pre><p>or</p><pre><code>    use Paranoid::Network::IPv6 qw(:all);
    print "Valid IP address\n" if $netAddr =~ /^@{[ IPV6REGEX ]}$/;
    @net = ipv6NetConvert($netAddr);
    $broadcast = $net[IPV6BRDCST];
    use Paranoid::Network::IPv6 qw(:ipv6Sort);
    @nets = sort ipv6StrSort    @nets;
    @nets = sort ipv6PackedSort @nets;
    @nets = sort ipv6NumSort    @nets;</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a few convenience functions for working with IPv6 addresses.</p> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    ipv6NetConvert ipv6NetPacked ipv6NetIntersect
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    base        @defaults
    constants   MAXIPV6CIDR IPV6REGEX IPV6CIDRRGX IPV6BASE 
                IPV6BRDCST IPV6MASK
    ipv6Sort    ipv6StrSort ipv6PackedSort ipv6NumSort
    all         @base @constants @ipv6Sort
</pre> <h2>SUBROUTINES/METHODS</h2> <h3>ipv6NetConvert</h3>
<pre>    @net = ipv6NetConvert($netAddr);
</pre>
<p>This function takes an IPv4 network address in string format and converts it into and array of arrays. The arrays will contain the base network address, the broadcast address, and the netmask, each split into native 32bit integer format chunks. Each sub array is essentially what you would get from:</p>

<pre>    @chunks = unpack 'NNNN', inet_pton(AF_INET6, '::1');
</pre>
<p>using '::1' as the sample IPv6 address.</p>
<p>The network address must have the netmask in CIDR format. In the case of a single IP address, the array with only have one subarray, that of the IP itself, split into 32bit integers.</p>
<p>Passing any argument to this function that is not a string representation of an IP address (including undef values) will cause this function to return an empty array.</p> <h3>ipv6NetPacked</h3>
<pre>    @net = ipv6NetPacked('fe80::/64');
</pre>
<p>This function is a wrapper for <b>ipv6NetConvert</b>, but instead of subarrays each element is the packed (opaque) string as returned by <b>inet_pton</b>.</p> <h3>ipv6NetIntersect</h3>
<pre>    $rv = ipv6NetIntersect($net1, $net2);
</pre>
<p>This function tests whether an IP or subnet intersects with another IP or subnet. The return value is essentially boolean, but the true value can vary to indicate which is a subset of the other:</p>

<pre>    -1: destination range encompasses target range
     0: both ranges do not intersect at all
     1: target range encompasses destination range
</pre>
<p>The function handles the same string formats as <b>ipv6NetConvert</b>, but will allow you to test single IPs in integer format as well.</p> <h3>ipv6StrSort</h3>
<pre>    @sorted = sort ipv6StrSort @nets;
</pre>
<p>This function allows IPv6 addresses and networks to be passed in string format. Networks can be in CIDR format. Sorts in ascending order. :w</p> <h3>ipv6PackedSort</h3>
<pre>    @sorted = sort ipv6PackedSort @nets;
</pre>
<p>This function sorts addresses that are in packed format, such as returned by inet_pton. Sorts in ascending order.</p> <h3>ipv6NumSort</h3>
<pre>    @sorted = sort ipv6NumSort @nets;
</pre>
<p>This function sorts addresses that are in unpacked, native integer format, such as one gets from:</p>

<pre>    @ip = unpack 'NNNN', inet_pton(AF_INET6, $ipAddr);
</pre>
<p>Sorts in ascending order. List of addresses should be a list of lists.</p> <h2>CONSTANTS</h2>
<p>These are only imported if explicitly requested or with the <b>:all</b> tag.</p> <h3>MAXIPV6CIDR</h3>
<p>Simply put: 128. This is the largest CIDR notation supported in IPv6.</p> <h3>IPV6REGEX</h3>
<p>Regular expression.</p>
<p>You can use this for validating IP addresses as such:</p>

<pre>    $ip =~ m#^@{[ IPV6REGEX ]}$#;
</pre>
<p>or to extract potential IPs from extraneous text:</p>

<pre>    @ips = ( $string =~ m#(@{[ IPV6REGEX ]})#g);
</pre> <h3>IPV6CIDRRGX</h3>
<p>Regular expression.</p>
<p>By default this will extract CIDR notation network addresses:</p>

<pre>    @networks = ( $string =~ m#(@{[ IPV6CIDRRGX ]})#si );
</pre> <h3>IPV6BASE</h3>
<p>This is the ordinal index of the base network address as returned by <b>ipv6NetConvert</b>.</p> <h3>IPV6BRDCST</h3>
<p>This is the ordinal index of the broadcast address as returned by <b>ipv6NetConvert</b>.</p> <h3>IPV6MASK</h3>
<p>This is the ordinal index of the network mask as returned by <b>ipv6NetConvert</b>.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd> 
<dt>o</dt> 
<dd>Paranoid::Network::Socket</dd>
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
