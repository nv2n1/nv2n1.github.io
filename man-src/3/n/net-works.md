---
title: "Net::Works(3)"
name: "net-works"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-works/"
description: "Net::Works – Sane APIs for IP addresses and networks"
---

<p>Net::Works – Sane APIs for IP addresses and networks</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>DESCRIPTION</h2>
<p>The NetAddr::IP module is very complete, correct, and useful. However, its API design is a bit crufty. This distro provides an alternative API that aims to address the biggest problems with that module's API, as well as adding some additional features.</p>
<p>This distro contains two modules, Net::Works::Address and Net::Works::Network.</p>
<p><b>NOTE: This distro's APIs are still in flux. Use at your own risk.</b></p> <h2>Net::Works VERSUS NetAddr::IP</h2>
<p>Here are some of the key differences between the two distributions:</p>
<ul> <li>Separation of address from network <p>&quot;Net::Works&quot; provides two classes, one for single IP addresses and one for networks (and subnets). With NetAddr::IP a single address is represented as a /32 or /128 subnet. This is technically correct but can make the API harder to use. Whenever you want a single IP you're always stuck checking that the object you're working with is the size of a single address subnet.</p> </li> <li>Multiple constructors <p>Net::Works allows you to construct an IP address from a string (&quot;192.0.2.1&quot;) or an integer (3221225985) using separate constructors.</p> </li> <li>Next &amp; previous IP <p>You can get the next and previous address from Net::Works::Address object, regardless of whether or not that address is in the same subnet.</p> </li> <li>Constructors throw exceptions <p>If you pass bad data to a constructor you'll get an exception.</p> </li> <li>Sane iterator and first/last <p>The iterator provided by Net::Works::Network has no confusing special cases. It always returns all the addresses in a network, including the network and broadcast addresses. Similarly, the &quot;$network-&gt;first()&quot; and &quot;$network-&gt;last()&quot; do not return different results for different sized networks.</p> </li> <li>Split a range into subnets <p>The Net::Works::Network class provides a &quot;Net::Works::Network-&gt;range_as_subnets&quot; method that takes a start and end IP address and splits this into a set of subnets that include all addresses in the range.</p> </li> <li>Does less <p>This distro does not support every method provided by NetAddr::IP. Patches to add more features are welcome, however.</p> </li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-net-works@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Greg Oschwald &lt;oschwald@cpan.org&gt;</li> <li>Olaf Alders &lt;oalders@wundercounter.com&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Alexander Hartmaier &lt;abraxxa@cpan.org&gt;</li> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>TJ Mather &lt;tjmather@maxmind.com&gt;</li> <li>William Stevenson &lt;wstevenson@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
