---
title: "Geo::IP::Record(3)"
name: "geo-ip-record"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-ip-record/"
description: "Geo::IP::Record represents objects containing location information returned by the GeoIP Legacy City database."
---

<pre>  Geo::IP::Record - Contains city information for GeoIP Legacy City Edition
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::IP;
  my $gi = Geo::IP-&gt;open("/usr/local/share/GeoIP/GeoIPCity.dat", GEOIP_STANDARD);
  my $record = $gi-&gt;record_by_addr('24.24.24.24');
  print $record-&gt;country_code,
    $record-&gt;country_code3,
    $record-&gt;country_name,
    $record-&gt;region,
    $record-&gt;region_name,
    $record-&gt;city,
    $record-&gt;postal_code,
    $record-&gt;latitude,
    $record-&gt;longitude,
    $record-&gt;time_zone,
    $record-&gt;area_code,
    $record-&gt;continent_code,
    $record-&gt;metro_code;</code></pre><h2>DESCRIPTION</h2>
<p>Geo::IP::Record represents objects containing location information returned by the GeoIP Legacy City database. It works with both the commercial GeoIP Legacy City and free GeoLite Legacy City databases.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt>$code = $record-&gt;country_code;</dt> 
<dd>Returns the ISO 3166 country code from the location object.</dd> 
<dt>$code3 = $record-&gt;country_code3;</dt> 
<dd>Returns the ISO 3166 3 letter country code from the location object.</dd> 
<dt>$name = $record-&gt;country_name;</dt> 
<dd>Returns the country name from the location object.</dd> 
<dt>$region = $record-&gt;region;</dt> 
<dd>Returns the region code from the location object.</dd> 
<dt>$region = $record-&gt;region_name;</dt> 
<dd>Returns the region name from the location object.</dd> 
<dt>$city = $record-&gt;city;</dt> 
<dd>Returns the city from the location object.</dd> 
<dt>$postal_code = $record-&gt;postal_code;</dt> 
<dd>Returns the postal code from the location object.</dd> 
<dt>$lat = $record-&gt;latitude;</dt> 
<dd>Returns the approximate latitude of the location associated with the IP address. This value is not precise and should not be used to identify a particular address or household.</dd> 
<dt>$lon = $record-&gt;longitude;</dt> 
<dd>Returns the approximate longitude of the location associated with the IP address. This value is not precise and should not be used to identify a particular address or household.</dd> 
<dt>$time_zone = $record-&gt;time_zone;</dt> 
<dd>Returns the time zone from the location object.</dd> 
<dt>$area_code = $record-&gt;area_code;</dt> 
<dd>Returns the area code from the location object (for city-level US locations only)</dd> 
<dt>$metro_code = $record-&gt;metro_code;</dt> 
<dd>Returns the metro code from the location object (for city-level US locations only)</dd> 
<dt>$continent_code = $record-&gt;continent_code;</dt> 
<dd> <pre> Returns the continent code from the location object.
 Possible continent codes are AF, AS, EU, NA, OC, SA for Africa, Asia, Europe, North America, Oceania  and South America.
    </pre> </dd>
</dl> <h2>VERSION</h2>
<p>1.51</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2016, MaxMind LLC</p>
<p>All rights reserved. This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
