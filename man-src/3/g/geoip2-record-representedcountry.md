---
title: "GeoIP2::Record::RepresentedCountry(3)"
name: "geoip2-record-representedcountry"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geoip2-record-representedcountry/"
description: "GeoIP2::Record::RepresentedCountry – Contains data for the represented country record associated with an IP address"
---

<p>GeoIP2::Record::RepresentedCountry – Contains data for the represented country record associated with an IP address</p> <h2>VERSION</h2>
<p>version 2.006002</p> <h2>SYNOPSIS</h2>
<pre><code>  use 5.008;
  use GeoIP2::WebService::Client;
  my $client = GeoIP2::WebService::Client-&gt;new(
      account_id  =&gt; 42,
      license_key =&gt; 'abcdef123456',
  );
  my $insights = $client-&gt;insights( ip =&gt; '24.24.24.24' );
  my $country_rec = $insights-&gt;represented_country();
  print $country_rec-&gt;name(), "\n";
  print $country_rec-&gt;type(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class contains the country-level data associated with an IP address for the IP's represented country. The represented country is the country represented by something like a military base.</p>
<p>This record is returned by all the end points.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>$country_rec-&gt;<b>confidence()</b></h3>
<p>This returns a value from 0-100 indicating MaxMind's confidence that the country is correct.</p>
<p>This attribute is only available from the Insights end point and the GeoIP2 Enterprise database.</p> <h3>$country_rec-&gt;<b>geoname_id()</b></h3>
<p>This returns a &quot;geoname_id&quot; for the country.</p>
<p>This attribute is returned by all end points.</p> <h3>$country_rec-&gt;<b>is_in_european_union()</b></h3>
<p>This returns a true value if the country is a member state of the European Union and a false value otherwise.</p>
<p>This attribute is available from all web service end points and the GeoIP2 Country, City, and Enterprise databases.</p> <h3>$country_rec-&gt;<b>iso_code()</b></h3>
<p>This returns the two-character ISO 3166-1 (&lt;http://en.wikipedia.org/wiki/ISO_3166-1&gt;) alpha code for the country.</p>
<p>This attribute is returned by all end points.</p> <h3>$country_rec-&gt;<b>name()</b></h3>
<p>This returns a name for the country. The locale chosen depends on the &quot;locales&quot; argument that was passed to the record's constructor. This will be passed through from the GeoIP2::WebService::Client object you used to fetch the data that populated this record.</p>
<p>If the record does not have a name in any of the locales you asked for, this method returns &quot;undef&quot;.</p>
<p>This attribute is returned by all end points.</p> <h3>$country_rec-&gt;<b>names()</b></h3>
<p>This returns a hash reference where the keys are locale codes and the values are names. See GeoIP2::WebService::Client for a list of the possible locale codes.</p>
<p>This attribute is returned by all end points.</p> <h3>$country_rec-&gt;<b>type()</b></h3>
<p>This returns a string indicating the type of entity that is representing the country. Currently we only return &quot;military&quot; but this could expand to include other types in the future.</p>
<p>This attribute is returned by all end points.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2019 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
