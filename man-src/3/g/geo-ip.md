---
title: "Geo::IP(3)"
name: "geo-ip"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-ip/"
description: "Geo::IP – Look up location and network information by IP Address"
---

<p>Geo::IP – Look up location and network information by IP Address</p> <h2>VERSION</h2>
<p>version 1.51</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::IP;
  my $gi = Geo::IP-&gt;new(GEOIP_MEMORY_CACHE);
  # look up IP address '24.24.24.24'
  # returns undef if country is unallocated, or not defined in our database
  my $country = $gi-&gt;country_code_by_addr('24.24.24.24');
  $country = $gi-&gt;country_code_by_name('yahoo.com');
  # $country is equal to "US"
  use Geo::IP;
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
        $record-&gt;metro_code;
  # the IPv6 support is currently only avail if you use the CAPI which is much
  # faster anyway. ie: print Geo::IP-&gt;api equals to 'CAPI'
  use Socket;
  use Socket6;
  use Geo::IP;
  my $g = Geo::IP-&gt;open('/usr/local/share/GeoIP/GeoIPv6.dat') or die;
  print $g-&gt;country_code_by_ipnum_v6(inet_pton AF_INET6, '::24.24.24.24');
  print $g-&gt;country_code_by_addr_v6('2a02:e88::');</code></pre><h2>DESCRIPTION</h2>
<p>This module uses the GeoIP Legacy file based database. This database simply contains IP blocks as keys, and countries as values. This database should be more complete and accurate than reverse DNS lookups.</p>
<p>This module can be used to automatically select the geographically closest mirror, to analyze your web server logs to determine the countries of your visitors, for credit card fraud detection, and for software export controls.</p> <h2>IP GEOLOCATION USAGE</h2>
<p>IP geolocation is inherently imprecise. Locations are often near the center of the population. Any location provided by a GeoIP database or web service should not be used to identify a particular address or household.</p> <h2>IP ADDRESS TO COUNTRY DATABASES</h2>
<p>Free monthly updates to the database are available from</p>

<pre>  http://dev.maxmind.com/geoip/geolite
</pre>
<p>This free database is similar to the database contained in IP::Country, as well as many paid databases. It uses ARIN, RIPE, APNIC, and LACNIC whois to obtain the IP-&gt;Country mappings.</p>
<p>If you require greater accuracy, MaxMind offers a database on a paid subscription basis. Also included with this is a service that updates your database automatically each month, by running a program called geoipupdate included with the C API from a cronjob. For more details on the differences between the free and paid databases, see:</p>
<p>http://www.maxmind.com/en/geolocation_landing</p>
<p>Do not miss the city database, described in Geo::IP::Record</p>
<p>Make sure to use the <i>geolite-mirror-simple.pl</i> script from the example directory to stay current with the databases.</p> <h2>BENCHMARK the lookups are fast. This is my laptop ( examples/benchmark.pl ):</h2>
<pre>  Benchmark: running city_mem, city_std, country_mem, country_std, country_v6_mem, country_v6_std, isp_mem, isp_std for at least 10 CPU seconds...
    city_mem: 10.3121 wallclock secs (10.30 usr +  0.01 sys = 10.31 CPU) @ 387271.48/s (n=3992769)
    city_std: 10.0658 wallclock secs ( 2.86 usr +  7.17 sys = 10.03 CPU) @ 54392.62/s (n=545558)
  country_mem: 10.1772 wallclock secs (10.16 usr +  0.00 sys = 10.16 CPU) @ 1077507.97/s (n=10947481)
  country_std: 10.1432 wallclock secs ( 2.30 usr +  7.85 sys = 10.15 CPU) @ 83629.56/s (n=848840)
  country_v6_mem: 10.2579 wallclock secs (10.25 usr + -0.00 sys = 10.25 CPU) @ 365997.37/s (n=3751473)
  country_v6_std: 10.8541 wallclock secs ( 1.77 usr +  9.07 sys = 10.84 CPU) @ 10110.42/s (n=109597)
     isp_mem: 10.147 wallclock secs (10.13 usr +  0.01 sys = 10.14 CPU) @ 590109.66/s (n=5983712)
     isp_std: 10.0484 wallclock secs ( 2.71 usr +  7.33 sys = 10.04 CPU) @ 73186.35/s (n=734791)
</pre> <h2>CLASS METHODS</h2>
<dl> 
<dt>$gi = Geo::IP-&gt;new( $flags );</dt> 
<dd>Constructs a new Geo::IP object with the default database located inside your system's <i>datadir</i>, typically <i>/usr/local/share/GeoIP/GeoIP.dat</i>. <p>Flags can be set to either GEOIP_STANDARD, or for faster performance (at a cost of using more memory), GEOIP_MEMORY_CACHE. When using memory cache you can force a reload if the file is updated by setting GEOIP_CHECK_CACHE. GEOIP_INDEX_CACHE caches the most frequently accessed index portion of the database, resulting in faster lookups than GEOIP_STANDARD, but less memory usage than GEOIP_MEMORY_CACHE - useful for larger databases such as GeoIP Legacy Organization and GeoIP City. Note, for GeoIP Country, Region and Netspeed databases, GEOIP_INDEX_CACHE is equivalent to GEOIP_MEMORY_CACHE.</p> <p>Prior to geoip-api version 1.6.3, the C API would leak diagnostic messages onto stderr unconditionally. From Geo::IP v1.44 onwards, the flag squelching this behavior (GEOIP_SILENCE) is implicitly added to the flags passed in <b>new()</b>, <b>open()</b>, and <b>open_type()</b>.</p> <p>To combine flags, use the bitwise OR operator, |. For example, to cache the database in memory, but check for an updated GeoIP.dat file, use: Geo::IP-&gt;new( GEOIP_MEMORY_CACHE | GEOIP_CHECK_CACHE );</p> </dd> 
<dt>$gi = Geo::IP-&gt;open( $database_filename, $flags );</dt> 
<dd>Constructs a new Geo::IP object with the database located at $database_filename.</dd> 
<dt>$gi = Geo::IP-&gt;open_type( $database_type, $flags );</dt> 
<dd>Constructs a new Geo::IP object with the $database_type database located in the standard location. For example  <pre>  $gi = Geo::IP-&gt;open_type( GEOIP_CITY_EDITION_REV1 , GEOIP_STANDARD );
    </pre> <p>opens the database file in the standard location for GeoIP Legacy City, typically <i>/usr/local/share/GeoIP/GeoIPCity.dat</i>.</p> </dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt>$code = $gi-&gt;country_code_by_addr( $ipaddr );</dt> 
<dd>Returns the ISO 3166 country code for an IP address.</dd> 
<dt>$code = $gi-&gt;country_code_by_name( $hostname );</dt> 
<dd>Returns the ISO 3166 country code for a hostname.</dd> 
<dt>$code = $gi-&gt;country_code3_by_addr( $ipaddr );</dt> 
<dd>Returns the 3 letter country code for an IP address.</dd> 
<dt>$code = $gi-&gt;country_code3_by_name( $hostname );</dt> 
<dd>Returns the 3 letter country code for a hostname.</dd> 
<dt>$name = $gi-&gt;country_name_by_addr( $ipaddr );</dt> 
<dd>Returns the full country name for an IP address.</dd> 
<dt>$name = $gi-&gt;country_name_by_name( $hostname );</dt> 
<dd>Returns the full country name for a hostname.</dd> 
<dt>$r = $gi-&gt;record_by_addr( $ipaddr );</dt> 
<dd>Returns a Geo::IP::Record object containing city location for an IP address.</dd> 
<dt>$r = $gi-&gt;record_by_name( $hostname );</dt> 
<dd>Returns a Geo::IP::Record object containing city location for a hostname.</dd> 
<dt>$org = $gi-&gt;org_by_addr( $ipaddr ); <b>deprecated</b> use &quot;name_by_addr&quot; instead.</dt> 
<dd>Returns the Organization, ISP name or Domain Name for an IP address.</dd> 
<dt>$org = $gi-&gt;org_by_name( $hostname ); <b>deprecated</b> use &quot;name_by_name&quot; instead.</dt> 
<dd>Returns the Organization, ISP name or Domain Name for a hostname.</dd> 
<dt>$info = $gi-&gt;database_info;</dt> 
<dd>Returns database string, includes version, date, build number and copyright notice.</dd> 
<dt>$old_charset = $gi-&gt;set_charset( $charset );</dt> 
<dd>Set the charset for the city name - defaults to GEOIP_CHARSET_ISO_8859_1. To set UTF8, pass GEOIP_CHARSET_UTF8 to set_charset. For perl &gt;= 5.008 the utf8 flag is honored.</dd> 
<dt>$charset = $gi-&gt;charset;</dt> 
<dd>Gets the currently used charset.</dd> 
<dt>( $country, $region ) = $gi-&gt;region_by_addr('24.24.24.24');</dt> 
<dd>Returns a list containing country and region. If region and/or country is unknown, undef is returned. Sure this works only for region databases.</dd> 
<dt>( $country, $region ) = $gi-&gt;region_by_name('www.xyz.com');</dt> 
<dd>Returns a list containing country and region. If region and/or country is unknown, undef is returned. Sure this works only for region databases.</dd> 
<dt>$netmask = $gi-&gt;last_netmask;</dt> 
<dd>Gets netmask of network block from last lookup.</dd> 
<dt>$gi-&gt;netmask(12);</dt> 
<dd>Sets netmask for the last lookup</dd> 
<dt>my ( $from, $to ) = $gi-&gt;range_by_ip('24.24.24.24');</dt> 
<dd>Returns the start and end of the current network block. The method tries to join several continuous netblocks.</dd> 
<dt>$api = $gi-&gt;api or $api = Geo::IP-&gt;api</dt> 
<dd>Returns the currently used API.  <pre>  # prints either CAPI or PurePerl
  print Geo::IP-&gt;api;
    </pre> </dd> 
<dt>$continent = $gi-&gt;continent_code_by_country_code('US');</dt> 
<dd>Returns the continent code by country code.</dd> 
<dt>$dbe = $gi-&gt;database_edition</dt> 
<dd>Returns the database_edition of the currently opened database.  <pre>  if ( $gi-&gt;database_edition == GEOIP_COUNTRY_EDITION ){
    ...
  }
    </pre> </dd> 
<dt>$isp = $gi-&gt;isp_by_addr('24.24.24.24');</dt> 
<dd>Returns the isp for 24.24.24.24</dd> 
<dt>$isp = $gi-&gt;isp_by_name('www.maxmind.com');</dt> 
<dd>Returns the isp for www.something.de</dd> 
<dt>my $time_zone = $gi-&gt;time_zone('US', 'AZ');</dt> 
<dd>Returns the time zone for country/region.  <pre>  # undef
  print  $gi-&gt;time_zone('US', '');
  # America/Phoenix
  print  $gi-&gt;time_zone('US', 'AZ');
  # Europe/Berlin
  print  $gi-&gt;time_zone('DE', '00');
  # Europe/Berlin
  print  $gi-&gt;time_zone('DE', '');
    </pre> </dd> 
<dt>$id = $gi-&gt;id_by_addr('24.24.24.24');</dt> 
<dd>Returns the country_id for 24.24.24.24. The country_id might be useful as array index. 0 is unknown.</dd> 
<dt>$id = $gi-&gt;id_by_name('www.maxmind.com');</dt> 
<dd>Returns the country_id for www.maxmind.com. The country_id might be useful as array index. 0 is unknown.</dd> 
<dt>$cc = $gi-&gt;country_code3_by_addr_v6('::24.24.24.24');</dt> 
 
<dt>$cc = $gi-&gt;country_code3_by_name_v6('ipv6.google.com');</dt> 
 
<dt>$cc = $gi-&gt;country_code_by_addr_v6('2a02:ea0::');</dt> 
 
<dt>$cc = $gi-&gt;country_code_by_ipnum_v6($ipnum);</dt> 
<dd> <pre>  use Socket;
  use Socket6;
  use Geo::IP;
  my $g = Geo::IP-&gt;open('/usr/local/share/GeoIP/GeoIPv6.dat') or die;
  print $g-&gt;country_code_by_ipnum_v6(inet_pton AF_INET6, '::24.24.24.24');
    </pre> </dd> 
<dt>$cc = $gi-&gt;country_code_by_name_v6('ipv6.google.com');</dt> 
 
<dt>name_by_addr</dt> 
<dd>Returns the Organization, ISP name or Domain Name for a IP address.</dd> 
<dt>name_by_addr_v6</dt> 
<dd>Returns the Organization, ISP name or Domain Name for an IPv6 address.</dd> 
<dt>name_by_ipnum_v6</dt> 
<dd>Returns the Organization, ISP name or Domain Name for an ipnum.</dd> 
<dt>name_by_name</dt> 
<dd>Returns the Organization, ISP name or Domain Name for a hostname.</dd> 
<dt>name_by_name_v6</dt> 
<dd>Returns the Organization, ISP name or Domain Name for a hostname.</dd> 
<dt>org_by_addr_v6 <b>deprecated</b> use &quot;name_by_addr_v6&quot;</dt> 
<dd>Returns the Organization, ISP name or Domain Name for an IPv6 address.</dd> 
<dt>org_by_name_v6 <b>deprecated</b> use &quot;name_by_name_v6&quot;</dt> 
<dd>Returns the Organization, ISP name or Domain Name for a hostname.</dd> 
<dt>teredo</dt> 
<dd>Returns the current setting for teredo.</dd> 
<dt>enable_teredo</dt> 
<dd>Enable / disable teredo  <pre>  $gi-&gt;enable_teredo(1); # enable
  $gi-&gt;enable_teredo(0); # disable
    </pre> </dd> 
<dt>lib_version</dt> 
<dd> <pre>  if ( $gi-&gt;api eq 'CAPI' ){
      print $gi-&gt;lib_version;
  }
    </pre> </dd>
</dl> <h2>ISSUE TRACKER AND GIT repo</h2>
<p>Is available from GitHub, see</p>
<p>https://github.com/maxmind/geoip-api-perl</p> <h2>SEE ALSO</h2>
<p>GeoIP2 - database reader for the GeoIP2 format.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/geoip-api-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>asb-cpan &lt;asb-cpan@users.noreply.github.com&gt;</li> <li>Boris Zentner &lt;bzentner@maxmind.com&gt;</li> <li>Boris Zentner &lt;bzm@2bz.de&gt;</li> <li>John SJ Anderson &lt;genehack@genehack.org&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li> <li>Philip A. Prindeville &lt;philipp@redfish-solutions.com&gt;</li> <li>shawniverson &lt;shawniverson@gmail.com&gt;</li> <li>Thomas J Mather &lt;tjmather@maxmind.com&gt;</li> <li>Tina Mueller &lt;TINITA@cpan.org&gt;</li> <li>Will Storey &lt;will@summercat.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2002 - 2017 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
