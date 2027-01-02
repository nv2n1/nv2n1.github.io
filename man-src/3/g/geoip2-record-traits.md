---
title: "GeoIP2::Record::Traits(3)"
name: "geoip2-record-traits"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geoip2-record-traits/"
description: "GeoIP2::Record::Traits – Contains data for the traits record associated with an IP address"
---

<p>GeoIP2::Record::Traits – Contains data for the traits record associated with an IP address</p> <h2>VERSION</h2>
<p>version 2.006002</p> <h2>SYNOPSIS</h2>
<pre><code>  use 5.008;
  use GeoIP2::WebService::Client;
  my $client = GeoIP2::WebService::Client-&gt;new(
      account_id  =&gt; 42,
      license_key =&gt; 'abcdef123456',
  );
  my $insights = $client-&gt;insights( ip =&gt; '24.24.24.24' );
  my $traits_rec = $insights-&gt;country();
  print $traits_rec-&gt;name(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class contains the traits data associated with an IP address.</p>
<p>This record is returned by all the end points.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>$traits_rec-&gt;<b>autonomous_system_number()</b></h3>
<p>This returns the autonomous system number (&lt;http://en.wikipedia.org/wiki/Autonomous_system_(Internet)&gt;) associated with the IP address.</p>
<p>This attribute is only available from the City and Insights web service endpoints and the GeoIP2 Enterprise database.</p> <h3>$traits_rec-&gt;<b>autonomous_system_organization()</b></h3>
<p>This returns the organization associated with the registered autonomous system number (&lt;http://en.wikipedia.org/wiki/Autonomous_system_(Internet)&gt;) for the IP address.</p>
<p>This attribute is only available from the City and Insights web service endpoints and the GeoIP2 Enterprise database.</p> <h3>$traits_rec-&gt;<b>connection_type()</b></h3>
<p>This returns the connection type associated with the IP address. It may take the following values: &quot;Dialup&quot;, &quot;Cable/DSL&quot;, &quot;Corporate&quot;, or &quot;Cellular&quot;. Additional values may be added in the future.</p>
<p>This attribute is only available in the GeoIP2 Enterprise database.</p> <h3>$traits_rec-&gt;<b>domain()</b></h3>
<p>This returns the second level domain associated with the IP address. This will be something like &quot;example.com&quot; or &quot;example.co.uk&quot;, not &quot;foo.example.com&quot;.</p>
<p>This attribute is only available from the City and Insights web service endpoints and the GeoIP2 Enterprise database.</p> <h3>$traits_rec-&gt;<b>ip_address()</b></h3>
<p>This returns the IP address that the data in the model is for. If you performed a &quot;me&quot; lookup against the web service, this will be the externally routable IP address for the system the code is running on. If the system is behind a NAT, this may differ from the IP address locally assigned to it.</p>
<p>This attribute is returned by all end points.</p> <h3>$traits_rec-&gt;<b>is_anonymous()</b></h3>
<p>This returns a true value if the IP address belongs to any sort of anonymous network and a false value otherwise.</p>
<p>This attribute is only available from the Insights web service.</p> <h3>$traits_rec-&gt;<b>is_anonymous_proxy()</b></h3>
<p><i>Deprecated.</i> Please see our GeoIP2 Anonymous IP database &lt;https://www.maxmind.com/en/geoip2-anonymous-ip-database&gt; or our GeoIP2 Precision Insights service &lt;https://www.maxmind.com/en/geoip2-precision-insights&gt; to determine whether the IP address is used by an anonymizing service.</p>
<p>This attribute is returned by all end points.</p> <h3>$traits_rec-&gt;<b>is_anonymous_vpn()</b></h3>
<p>This returns a true value if the IP address is registered to an anonymous VPN provider and a false value otherwise.</p>
<p>If a VPN provider does not register subnets under names associated with them, we will likely only flag their IP ranges using the &quot;is_hosting_provider&quot; attribute.</p>
<p>This attribute is only available from the Insights web service.</p> <h3>$traits_rec-&gt;<b>is_hosting_provider()</b></h3>
<p>This returns a true value if the IP address belongs to a hosting or VPN provider and a false value otherwise (see description of &quot;is_anonymous_vpn&quot; attribute).</p>
<p>This attribute is only available from the Insights web service.</p> <h3>$traits_rec-&gt;<b>is_legitimate_proxy()</b></h3>
<p>This attribute returns true if MaxMind believes this IP address to be a legitimate proxy, such as an internal VPN used by a corporation</p>
<p>This attribute is only available in the GeoIP2 Enterprise database.</p> <h3>$traits_rec-&gt;<b>is_public_proxy()</b></h3>
<p>This returns a true value if the IP address belongs to a public proxy and a false value otherwise.</p>
<p>This attribute is only available from the Insights web service.</p> <h3>$traits_rec-&gt;<b>is_satellite_provider()</b></h3>
<p><i>Deprecated.</i> Due to the increased coverage by mobile carriers, very few satellite providers now serve multiple countries. As a result, the output does not provide sufficiently relevant data for us to maintain it.</p>
<p>This attribute is returned by all end points.</p> <h3>$traits_rec-&gt;<b>is_tor_exit_node()</b></h3>
<p>This returns a true value if the IP address is a Tor exit node and a false value otherwise.</p>
<p>This attribute is only available from the Insights web service.</p> <h3>$traits_rec-&gt;<b>isp()</b></h3>
<p>This returns the name of the ISP associated with the IP address.</p>
<p>This attribute is only available from the City and Insights web service endpoints and the GeoIP2 Enterprise database.</p> <h3>$traits_rec-&gt;<b>organization()</b></h3>
<p>This returns the name of the organization associated with the IP address.</p>
<p>This attribute is only available from the City and Insights web service endpoints and the GeoIP2 Enterprise database.</p> <h3>$traits_rec-&gt;<b>user_type()</b></h3>
<p>This returns the user type associated with the IP address. This can be one of the following values:</p>
<ul> <li>business</li> <li>cafe</li> <li>cellular</li> <li>college</li> <li>content_delivery_network</li> <li>dialup</li> <li>government</li> <li>hosting</li> <li>library</li> <li>military</li> <li>residential</li> <li>router</li> <li>school</li> <li>search_engine_spider</li> <li>traveler</li>
</ul>
<p>This attribute is only available from the Insights end point and the GeoIP2 Enterprise database.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2019 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
