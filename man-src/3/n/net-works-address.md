---
title: "Net::Works::Address(3)"
name: "net-works-address"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-works-address/"
description: "Net::Works::Address – An object representing a single IP (4 or 6) address"
---

<p>Net::Works::Address – An object representing a single IP (4 or 6) address</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Works::Address;
  my $ip = Net::Works::Address-&gt;new_from_string( string =&gt; '192.0.2.1' );
  print $ip-&gt;as_string();     # 192.0.2.1
  print $ip-&gt;as_integer();    # 3221225985
  print $ip-&gt;as_binary();     # 4-byte packed form of the address
  print $ip-&gt;as_bit_string(); # 11000000000000000000001000000001
  print $ip-&gt;version();       # 4
  print $ip-&gt;prefix_length();   # 32
  my $next = $ip-&gt;next_ip();     # 192.0.2.2
  my $prev = $ip-&gt;previous_ip(); # 192.0.2.0
  if ( $next &gt; $ip ) { print $ip-&gt;as_string(); }
  my @sorted = sort $next, $prev, $ip;
  my $ipv6 = Net::Works::Address-&gt;new_from_string( string =&gt; '2001:db8::1234' );
  print $ipv6-&gt;as_integer(); # 42540766411282592856903984951653831220
  my $ip_from_int = Net::Works::Address-&gt;new_from_integer(
      integer =&gt; "42540766411282592856903984951653831220"
  );</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class represent a single IP address. It can handle both IPv4 and IPv6 addresses. It provides various methods for getting information about the address, and also overloads the objects so that addresses can be compared as integers.</p>
<p>For IPv6, it uses 128-bit integers (via Math::Int128) to represent the numeric value of an address.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>Net::Works::Address-&gt;new_from_string( ... )</h3>
<p>This method takes a &quot;string&quot; parameter and an optional &quot;version&quot; parameter. The &quot;string&quot; parameter should be a string representation of an IP address.</p>
<p>The &quot;version&quot; parameter should be either 4 or 6, but you don't really need this unless you're trying to force a dotted quad to be interpreted as an IPv6 address or to a force an IPv6 address colon-separated hex number to be interpreted as an IPv4 address.</p> <h3>Net::Works::Address-&gt;new_from_integer( ... )</h3>
<p>This method takes a &quot;integer&quot; parameter and an optional &quot;version&quot; parameter. The &quot;integer&quot; parameter should be an integer representation of an IP address.</p>
<p>The &quot;version&quot; parameter should be either 4 or 6. Unlike with strings, you'll need to set the version explicitly to get an IPv6 address.</p> <h3>$ip-&gt;<b>as_string()</b></h3>
<p>Returns a string representation of the address in the same format as inet_ntop, e.g., &quot;192.0.2.1&quot;, &quot;::192.0.2.1&quot;, or &quot;2001:db8::1234&quot;.</p> <h3>$ip-&gt;<b>as_integer()</b></h3>
<p>Returns the address as an integer. For IPv6 addresses, this is returned as a Math::Int128 object, regardless of the value.</p> <h3>$ip-&gt;<b>as_binary()</b></h3>
<p>Returns the packed binary form of the address (4 or 16 bytes).</p> <h3>$ip-&gt;<b>as_bit_string()</b></h3>
<p>Returns the address as a string of 1's and 0's, like &quot;00000000000000000000000000010000&quot;.</p> <h3>$ip-&gt;<b>as_ipv4_string()</b></h3>
<p>This returns a dotted quad representation of an address, even if it's an IPv6 address. However, this will die if the address is greater than the max value of an IPv4 address (2**32 - 1). It's primarily useful for debugging.</p> <h3>$ip-&gt;<b>version()</b></h3>
<p>Returns a 4 or 6 to indicate whether this is an IPv4 or IPv6 address.</p> <h3>$ip-&gt;<b>prefix_length()</b></h3>
<p>Returns the prefix length for the IP address, which is either 32 (IPv4) or 128 (IPv6).</p> <h3>$ip-&gt;<b>bits()</b></h3>
<p>An alias for &quot;$ip-&gt;prefix_length()&quot;. This helps make addresses &amp; network objects interchangeable in some cases.</p> <h3>$ip-&gt;<b>next_ip()</b></h3>
<p>Returns the numerically next IP, regardless of whether or not it's in the same subnet as the current IP.</p>
<p>This will throw an error if the current IP address it the last address in its IP range.</p> <h3>$ip-&gt;<b>previous_ip()</b></h3>
<p>Returns the numerically previous IP, regardless of whether or not it's in the same subnet as the current IP.</p>
<p>This will throw an error if the current IP address it the first address in its IP range (address 0).</p> <h2>OVERLOADING</h2>
<p>This class overloads comparison, allowing you to compare two objects and to sort them (either as numbers or strings).</p>
<p>It also overloads stringification to call the &quot;$ip-&gt;as_string()&quot; method.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Greg Oschwald &lt;oschwald@cpan.org&gt;</li> <li>Olaf Alders &lt;oalders@wundercounter.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
