---
title: "GeoIP2::Model::ASN(3)"
name: "geoip2-model-asn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geoip2-model-asn/"
description: "GeoIP2::Model::ASN – Model class for the GeoLite2 ASN database"
---

<p>GeoIP2::Model::ASN – Model class for the GeoLite2 ASN database</p> <h2>VERSION</h2>
<p>version 2.006002</p> <h2>SYNOPSIS</h2>
<pre><code>  use 5.008;
  use GeoIP2::Model::ASN ();
  my $asn = GeoIP2::Model::ASN-&gt;new(
      raw =&gt; {
          autonomous_system_number =&gt; '217',
          autonomous_system_organization =&gt; 'University of Minnesota',
          ip_address =&gt; '128.101.101.101',
      }
  );
  print $asn-&gt;autonomous_system_number(), "\n";
  print $asn-&gt;autonomous_system_organization(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a model for the data returned by the GeoLite2 ASN database.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>$asn-&gt;<b>autonomous_system_number()</b></h3>
<p>This returns the autonomous system number (&lt;http://en.wikipedia.org/wiki/Autonomous_system_(Internet)&gt;) associated with the IP address.</p> <h3>$asn-&gt;<b>autonomous_system_organization()</b></h3>
<p>This returns the organization associated with the registered autonomous system number (&lt;http://en.wikipedia.org/wiki/Autonomous_system_(Internet)&gt;) for the IP address.</p> <h3>$asn-&gt;<b>ip_address()</b></h3>
<p>Returns the IP address used in the lookup.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2019 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
