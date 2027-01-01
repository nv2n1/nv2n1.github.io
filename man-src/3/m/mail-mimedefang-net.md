---
title: "Mail::MIMEDefang::Net(3)"
name: "mail-mimedefang-net"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mimedefang-net/"
description: "Mail::MIMEDefang::Net – Network related methods for email filters"
---

<p>Mail::MIMEDefang::Net – Network related methods for email filters</p> <h2>DESCRIPTION</h2>
<p>Mail::MIMEDefang::Net are a set of methods that can be called from <i>mimedefang-filter</i> to call network related services.</p> <h2>METHODS</h2>
<dl> 
<dt>expand_ipv6_address</dt> 
<dd>Method that returns an IPv6 address with all zero fields explicitly expanded, any field shorter than 4 hex digits will be padded with zeros.</dd> 
<dt>reverse_ip_address_for_rbl</dt> 
<dd>Method that returns the ip address in the appropriately-reversed format used for RBL lookups.</dd> 
<dt>relay_is_blacklisted</dt> 
<dd>Method that returns the result of the lookup (eg 127.0.0.2). Parameters are the ip address of the relay host and the domain of the rbl server.</dd> 
<dt>email_is_blacklisted</dt> 
<dd>Method that returns the result of the lookup (eg 127.0.0.2). Parameters are an email address, the domain of the hashbl server, and the type of hashing (MD5 or SHA1).</dd> 
<dt>is_public_ip4_address $ip_addr</dt> 
<dd>Returns true if $ip_addr is a publicly-routable IPv4 address, false otherwise</dd> 
<dt>is_public_ip6_address $ip_addr</dt> 
<dd>Returns true if $ip_addr is a publicly-routable IPv6 address, false otherwise</dd> 
<dt>get_mx_ip_addresses $domain [$resolver_object]</dt> 
<dd>Get IP addresses of all MX hosts for given domain. If there are no MX hosts, then return A records.</dd> 
<dt>md_get_bogus_mx_hosts $domain</dt> 
<dd>Returns a list of &quot;bogus&quot; IP addresses that are in $domain's list of MX records. A &quot;bogus&quot; IP address is loopback/private/multicast/etc.</dd> 
<dt>get_ptr_record $ip_address [$resolver_object]</dt> 
<dd>Get PTR record for given IP address.</dd> 
<dt>relay_is_blacklisted_multi</dt> 
<dd>Method that rerurns a hash table with one entry per original domain. Entries in hash will be: &quot;{ $domain =&lt;gt&quot; $return }&gt;, where $return is one of SERVFAIL, NXDOMAIN or a list of IP addresses as a dotted-quad.</dd> 
<dt>relay_is_blacklisted_multi_count</dt> 
<dd>Method that returns a number indicating how many RBLs the host was blacklisted in.</dd> 
<dt>relay_is_blacklisted_multi_list</dt> 
<dd>Method that returns an array indicating the domains in which the relay is blacklisted.</dd>
</dl>
