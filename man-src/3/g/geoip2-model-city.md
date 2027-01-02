---
title: "GeoIP2::Model::City(3)"
name: "geoip2-model-city"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geoip2-model-city/"
description: "GeoIP2::Model::City – Model class for GeoIP2 Precision: City and GeoIP2 City"
---

<p>GeoIP2::Model::City – Model class for GeoIP2 Precision: City and GeoIP2 City</p> <h2>VERSION</h2>
<p>version 2.006002</p> <h2>SYNOPSIS</h2>
<pre><code>  use 5.008;
  use GeoIP2::WebService::Client;
  my $client = GeoIP2::WebService::Client-&gt;new(
      account_id  =&gt; 42,
      license_key =&gt; 'abcdef123456',
  );
  my $city = $client-&gt;city( ip =&gt; '24.24.24.24' );
  my $city_rec = $city-&gt;city();
  print $city_rec-&gt;name(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a model for the data returned by the GeoIP2 Precision: City web service and the GeoIP2 City database.</p>
<p>The only difference between the City and Insights model classes is which fields in each record may be populated. See &lt;http://dev.maxmind.com/geoip/geoip2/web-services&gt; for more details.</p> <h2>METHODS</h2>
<p>This class provides the following methods, each of which returns a record object.</p> <h3>$city-&gt;<b>city()</b></h3>
<p>Returns a GeoIP2::Record::City object representing city data for the requested IP address.</p> <h3>$city-&gt;<b>continent()</b></h3>
<p>Returns a GeoIP2::Record::Continent object representing continent data for the requested IP address.</p> <h3>$city-&gt;<b>country()</b></h3>
<p>Returns a GeoIP2::Record::Country object representing country data for the requested IP address. This record represents the country where MaxMind believes the IP is located.</p> <h3>$city-&gt;<b>location()</b></h3>
<p>Returns a GeoIP2::Record::Location object representing country data for the requested IP address.</p> <h3>$city-&gt;<b>maxmind()</b></h3>
<p>Returns a GeoIP2::Record::MaxMind object representing data about your MaxMind account.</p> <h3>$city-&gt;<b>postal()</b></h3>
<p>Returns a GeoIP2::Record::Postal object representing postal code data for the requested IP address.</p> <h3>$city-&gt;<b>registered_country()</b></h3>
<p>Returns a GeoIP2::Record::Country object representing the registered country data for the requested IP address. This record represents the country where the ISP has registered a given IP block and may differ from the user's country.</p> <h3>$city-&gt;<b>represented_country()</b></h3>
<p>Returns a GeoIP2::Record::RepresentedCountry object for the country represented by the requested IP address. The represented country may differ from the &quot;country&quot; for things like military bases.</p> <h3>$city-&gt;<b>subdivisions()</b></h3>
<p>Returns an array of GeoIP2::Record::Subdivision objects representing the country subdivisions for the requested IP address. The number and type of subdivisions varies by country, but a subdivision is typically a state, province, county, etc.</p>
<p>Some countries have multiple levels of subdivisions. For instance, the subdivisions array for Oxford in the United Kingdom would have England as the first element and Oxfordshire as the second element. The subdivisions array for Minneapolis in the United States would have a single object for Minnesota.</p>
<p>If the response did not contain any subdivisions, this method returns an empty list.</p> <h3>$city-&gt;<b>most_specific_subdivision()</b></h3>
<p>Returns a single GeoIP2::Record::Subdivision object representing the most specific subdivision returned.</p>
<p>If the response did not contain any subdivisions, this method returns a GeoIP2::Record::Subdivision object with no values.</p> <h3>$city-&gt;<b>traits()</b></h3>
<p>Returns a GeoIP2::Record::Traits object representing the traits for the requested IP address.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2019 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
