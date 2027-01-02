---
title: "GeoIP2::Model::Country(3)"
name: "geoip2-model-country"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geoip2-model-country/"
description: "GeoIP2::Model::Country – Model class for the GeoIP2 Precision: Country and GeoIP2 Country"
---

<p>GeoIP2::Model::Country – Model class for the GeoIP2 Precision: Country and GeoIP2 Country</p> <h2>VERSION</h2>
<p>version 2.006002</p> <h2>SYNOPSIS</h2>
<pre><code>  use 5.008;
  use GeoIP2::WebService::Client;
  my $client = GeoIP2::WebService::Client-&gt;new(
      account_id  =&gt; 42,
      license_key =&gt; 'abcdef123456',
  );
  my $country = $client-&gt;country( ip =&gt; '24.24.24.24' );
  my $country_rec = $country-&gt;country();
  print $country_rec-&gt;iso_code(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a model for the data returned by the GeoIP2 Precision: Country web service and the GeoIP2 Country database.</p> <h2>METHODS</h2>
<p>This class provides the following methods, each of which returns a record object.</p> <h3>$country-&gt;<b>continent()</b></h3>
<p>Returns a GeoIP2::Record::Continent object representing continent data for the requested IP address.</p> <h3>$country-&gt;<b>country()</b></h3>
<p>Returns a GeoIP2::Record::Country object representing country data for the requested IP address. This record represents the country where MaxMind believes the IP is located.</p> <h3>$country-&gt;<b>maxmind()</b></h3>
<p>Returns a GeoIP2::Record::MaxMind object representing data about your MaxMind account.</p> <h3>$country-&gt;<b>registered_country()</b></h3>
<p>Returns a GeoIP2::Record::Country object representing the registered country data for the requested IP address. This record represents the country where the ISP has registered a given IP block and may differ from the user's country.</p> <h3>$country-&gt;<b>represented_country()</b></h3>
<p>Returns a GeoIP2::Record::RepresentedCountry object for the country represented by the requested IP address. The represented country may differ from the &quot;country&quot; for things like military bases.</p> <h3>$country-&gt;<b>traits()</b></h3>
<p>Returns a GeoIP2::Record::Traits object representing the traits for the requested IP address.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2019 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
