---
title: "GeoIP2::Record::Location(3)"
name: "geoip2-record-location"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geoip2-record-location/"
description: "GeoIP2::Record::Location – Contains data for the location record associated with an IP address"
---

<p>GeoIP2::Record::Location – Contains data for the location record associated with an IP address</p> <h2>VERSION</h2>
<p>version 2.006002</p> <h2>SYNOPSIS</h2>
<pre><code>  use 5.008;
  use GeoIP2::WebService::Client;
  my $client = GeoIP2::WebService::Client-&gt;new(
      account_id  =&gt; 42,
      license_key =&gt; 'abcdef123456',
  );
  my $insights = $client-&gt;insights( ip =&gt; '24.24.24.24' );
  my $location_rec = $insights-&gt;location();
  print $location_rec-&gt;name(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class contains the location data associated with an IP address.</p>
<p>This record is returned by all the end points except the Country end point.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>$location_rec-&gt;<b>accuracy_radius()</b></h3>
<p>The approximate accuracy radius in kilometers around the latitude and longitude for the IP address. This is the radius where we have a 67% confidence that the device using the IP address resides within the circle centered at the latitude and longitude with the provided radius.</p>
<p>This attribute is returned by all end points and location databases except Country.</p> <h3>$location_rec-&gt;<b>average_income()</b></h3>
<p>This returns a non-negative integer representing the average income in US dollars associated with the requested IP address.</p>
<p>This attribute is only available from the Insights end point and the GeoIP2 Enterprise database.</p> <h3>$location_rec-&gt;<b>latitude()</b></h3>
<p>The approximate latitude of the location associated with the IP address. This value is not precise and should not be used to identify a particular address or household.</p>
<p>This attribute is returned by all end points and location databases except Country.</p> <h3>$location_rec-&gt;<b>longitude()</b></h3>
<p>The approximate longitude of the location associated with the IP address. This value is not precise and should not be used to identify a particular address or household.</p>
<p>This attribute is returned by all end points and location databases except Country.</p> <h3>$location_rec-&gt;metro-<b>code()</b></h3>
<p>This returns the metro code of the location if the location is in the US. MaxMind returns the same metro codes as the Google AdWords API (&lt;https://developers.google.com/adwords/api/docs/appendix/cities-DMAregions&gt;).</p>
<p>This attribute is returned by all end points except the Country end point.</p> <h3>$location_rec-&gt;<b>population_density()</b></h3>
<p>Returns a non-negative integer representing the estimated population per square kilometer associated with the requested IP address.</p>
<p>This attribute is only available from the Insights end point and the GeoIP2 Enterprise database.</p> <h3>$location_rec-&gt;<b>time_zone()</b></h3>
<p>This returns the time zone associated with a location, as specified by the IANA Time Zone Database (&lt;http://www.iana.org/time-zones&gt;), e.g., &quot;America/New_York&quot;.</p>
<p>This attribute is returned by all end points except the Country end point.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2019 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
