---
title: "GeoIP2::Record::Postal(3)"
name: "geoip2-record-postal"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geoip2-record-postal/"
description: "GeoIP2::Record::Postal – Contains data for the postal code record associated with an IP address"
---

<p>GeoIP2::Record::Postal – Contains data for the postal code record associated with an IP address</p> <h2>VERSION</h2>
<p>version 2.006002</p> <h2>SYNOPSIS</h2>
<pre><code>  use 5.008;
  use GeoIP2::WebService::Client;
  my $client = GeoIP2::WebService::Client-&gt;new(
      account_id  =&gt; 42,
      license_key =&gt; 'abcdef123456',
  );
  my $insights = $client-&gt;insights( ip =&gt; '24.24.24.24' );
  my $postal_rec = $insights-&gt;postal();
  print $postal_rec-&gt;code(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class contains the postal code data associated with an IP address.</p>
<p>This record is returned by all the end points except the Country end point.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>$postal_rec-&gt;<b>code()</b></h3>
<p>This returns the postal code associated with the IP address. Postal codes are not available for all countries. In some countries, this will only contain part of the postal code.</p>
<p>This attribute is returned by all end points except the Country end point.</p> <h3>$postal_rec-&gt;<b>confidence()</b></h3>
<p>This returns a value from 0-100 indicating MaxMind's confidence that the postal code is correct.</p>
<p>This attribute is only available from the Insights end point and the GeoIP2 Enterprise database.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2019 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
