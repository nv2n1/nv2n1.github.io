---
title: "GeoIP2::Model::AnonymousIP(3)"
name: "geoip2-model-anonymousip"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geoip2-model-anonymousip/"
description: "GeoIP2::Model::AnonymousIP – Model class for the GeoIP2 Anonymous IP database"
---

<p>GeoIP2::Model::AnonymousIP – Model class for the GeoIP2 Anonymous IP database</p> <h2>VERSION</h2>
<p>version 2.006002</p> <h2>SYNOPSIS</h2>
<pre><code>  use 5.008;
  use GeoIP2::Model::AnonymousIP;
  my $anon = GeoIP2::Model::AnonymousIP-&gt;new(
      raw =&gt; {
          is_anonymous        =&gt; 1,
          is_hosting_provider =&gt; 1,
          ip_address          =&gt; '24.24.24.24'
      }
  );
  print $anon-&gt;is_anonymous(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a model for the data returned by the GeoIP2 Anonymous IP database.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>$anon-&gt;<b>is_anonymous()</b></h3>
<p>Returns true if the IP address belongs to any sort of anonymous network.</p> <h3>$anon-&gt;<b>is_anonymous_vpn()</b></h3>
<p>Returns true if the IP address is registered to an anonymous VPN provider. If a VPN provider does not register subnets under names associated with them, we will likely only flag their IP ranges using the &quot;is_hosting_provider&quot; attribute.</p> <h3>$anon-&gt;<b>is_hosting_provider()</b></h3>
<p>Returns true if the IP address belongs to a hosting or VPN provider (see description of &quot;is_anonymous_vpn&quot; attribute).</p> <h3>$anon-&gt;<b>is_public_proxy()</b></h3>
<p>Returns true if the IP address belongs to a public proxy.</p> <h3>$anon-&gt;<b>is_tor_exit_node()</b></h3>
<p>Returns true if the IP address is a Tor exit node.</p> <h3>$anon-&gt;<b>ip_address()</b></h3>
<p>Returns the IP address used in the lookup.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2019 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
