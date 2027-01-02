---
title: "Net::IP::Minimal(3)"
name: "net-ip-minimal"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ip-minimal/"
description: "Net::IP::Minimal – Minimal functions from Net::IP"
---

<p>Net::IP::Minimal – Minimal functions from Net::IP</p> <h2>VERSION</h2>
<p>version 0.06</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::IP::Minimal qw[:PROC];
  my $ip = '172.16.0.216';
  ip_is_ipv4( $ip ) and print "$ip is IPv4";
  $ip = 'dead:beef:89ab:cdef:0123:4567:89ab:cdef';
  ip_is_ipv6( $ip ) and print "$ip is IPv6";
  print ip_get_version( $ip );</code></pre><h2>DESCRIPTION</h2>
<p>Net::IP is very feature complete, but I found I was only using three of its functions and it uses quite a bit of memory &lt;https://rt.cpan.org/Public/Bug/Display.html?id=24525&gt;.</p>
<p>This module only provides the minimal number of functions that I use in my modules.</p> <h2>FUNCTIONS</h2>
<p>The same as Net::IP these functions are not exported by default. You may import them explicitly or use &quot;:PROC&quot; to import them all.</p>
<dl> 
<dt>&quot;ip_get_version&quot;</dt> 
<dd>Try to guess the IP version of an IP address.  <pre>    Params  : IP address
    Returns : 4, 6, undef(unable to determine)
    </pre> <p>&quot;$version = ip_get_version ($ip)&quot;</p> </dd> 
<dt>&quot;ip_is_ipv4&quot;</dt> 
<dd>Check if an IP address is of type 4.  <pre>    Params  : IP address
    Returns : 1 (yes) or 0 (no)
    </pre> <p>&quot;ip_is_ipv4($ip) and print &quot;$ip is IPv4&quot;;&quot;</p> </dd> 
<dt>&quot;ip_is_ipv6&quot;</dt> 
<dd>Check if an IP address is of type 6.  <pre>    Params            : IP address
    Returns           : 1 (yes) or 0 (no)
    </pre> <p>&quot;ip_is_ipv6($ip) and print &quot;$ip is IPv6&quot;;&quot;</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::IP</p> <h2>AUTHOR</h2>
<p>Chris Williams &lt;chris@bingosnet.co.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Chris Williams and RIPE-NCC.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
