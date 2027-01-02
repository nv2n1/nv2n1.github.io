---
title: "GeoIP2(3)"
name: "geoip2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geoip2/"
description: "GeoIP2 – Perl API for MaxMind's GeoIP2 web services and databases"
---

<p>GeoIP2 – Perl API for MaxMind's GeoIP2 web services and databases</p> <h2>VERSION</h2>
<p>version 2.006002</p> <h2>DESCRIPTION</h2>
<p>This distribution provides an API for the GeoIP2 web services &lt;http://dev.maxmind.com/geoip/geoip2/web-services&gt; and databases &lt;http://dev.maxmind.com/geoip/geoip2/downloadable&gt;. The API also works with the free GeoLite2 databases &lt;http://dev.maxmind.com/geoip/geoip2/geolite2/&gt;.</p>
<p>See GeoIP2::WebService::Client for details on the web service client API and GeoIP2::Database::Reader for the database API.</p> <h2>SPEEDING UP DATABASE READING</h2>
<p>This module only depends on the pure Perl implementation of the MaxMind database reader (MaxMind::DB::Reader). If you install the libmaxminddb library (&lt;http://maxmind.github.io/libmaxminddb/&gt;) and MaxMind::DB::Reader::XS, then the XS implementation will be loaded automatically. The XS implementation is approximately 100x faster than the pure Perl implementation.</p> <h2>VALUES TO USE FOR DATABASE OR HASH KEYS</h2>
<p><b>We strongly discourage you from using a value from any </b><b>&quot;names&quot;</b><b> accessor as</b> <b>a key in a database or hash.</b></p>
<p>These names may change between releases. Instead we recommend using one of the following:</p>
<ul> <li>GeoIP2::Record::City - &quot;$city-&gt;geoname_id&quot;</li> <li>GeoIP2::Record::Continent - &quot;$continent-&gt;code&quot; or &quot;$continent-&gt;geoname_id&quot;</li> <li>GeoIP2::Record::Country and GeoIP2::Record::RepresentedCountry - &quot;$country-&gt;iso_code&quot; or &quot;$country-&gt;geoname_id&quot;</li> <li>GeoIP2::Record::Subdivision - &quot;$subdivision-&gt;iso_code&quot; or &quot;$subdivision-&gt;geoname_id&quot;</li>
</ul> <h2>INTEGRATION WITH GEONAMES</h2>
<p>GeoNames (&lt;http://www.geonames.org/&gt;) offers web services and downloadable databases with data on geographical features around the world, including populated places. They offer both free and paid premium data. Each feature is uniquely identified by a &quot;geoname_id&quot;, which is an integer.</p>
<p>Many of the records returned by the GeoIP web services and databases include a &quot;geoname_id&quot; field. This is the ID of a geographical feature (city, region, country, etc.) in the GeoNames database.</p>
<p>Some of the data that MaxMind provides is also sourced from GeoNames. We source data such as place names, ISO codes, and other similar data from the GeoNames premium data set.</p> <h2>REPORTING DATA PROBLEMS</h2>
<p>If the problem you find is that an IP address is incorrectly mapped, please submit your correction to MaxMind at &lt;http://www.maxmind.com/en/correction&gt;.</p>
<p>If you find some other sort of mistake, like an incorrect spelling, please check the GeoNames site (&lt;http://www.geonames.org/&gt;) first. Once you've searched for a place and found it on the GeoNames map view, there are a number of links you can use to correct data (&quot;move&quot;, &quot;edit&quot;, &quot;alternate names&quot;, etc.). Once the correction is part of the GeoNames data set, it will be automatically incorporated into future MaxMind releases.</p>
<p>If you are a paying MaxMind customer and you're not sure where to submit a correction, please contact MaxMind support at for help. See &lt;http://www.maxmind.com/en/support&gt; for support details.</p> <h2>VERSIONING POLICY</h2>
<p>This module uses semantic versioning as described by &lt;http://semver.org/&gt;. Version numbers can be read as X.YYYZZZ, where X is the major number, YYY is the minor number, and ZZZ is the patch number.</p> <h2>PERL VERSION SUPPORT</h2>
<p>This API supports Perl 5.10 and above.</p>
<p>The data returned from the GeoIP2 web services includes Unicode characters in several locales. This may expose bugs in earlier versions of Perl. If Unicode support is important to you, we recommend that you use the most recent version of Perl available.</p> <h2>SUPPORT</h2>
<p>This module is deprecated and will only receive fixes for major bugs and security vulnerabilities. New features and functionality will not be added.</p>
<p>Please report all issues with this code using the GitHub issue tracker at &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p>
<p>If you are having an issue with a MaxMind service that is not specific to the client API please see &lt;http://www.maxmind.com/en/support&gt; for details.</p>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Adam Lapczynski &lt;alapczynski@maxmind.com&gt;</li> <li>Andy Jack &lt;github@veracity.ca&gt;</li> <li>E. Choroba &lt;choroba@matfyz.cz&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Mateu X Hunter &lt;mhunter@maxmind.com&gt;</li> <li>Michael F. Canzoneri &lt;mikecanzoneri@gmail.com&gt;</li> <li>Narsimham Chelluri &lt;nchelluri@maxmind.com&gt;</li> <li>Narsimham Chelluri &lt;nchelluri@users.noreply.github.com&gt;</li> <li>Patrick Cronin &lt;PatrickCronin@users.noreply.github.com&gt;</li> <li>William Storey &lt;wstorey@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2019 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
