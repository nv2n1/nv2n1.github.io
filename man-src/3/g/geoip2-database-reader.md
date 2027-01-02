---
title: "GeoIP2::Database::Reader(3)"
name: "geoip2-database-reader"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geoip2-database-reader/"
description: "GeoIP2::Database::Reader – Perl API for GeoIP2 databases"
---

<p>GeoIP2::Database::Reader – Perl API for GeoIP2 databases</p> <h2>VERSION</h2>
<p>version 2.006002</p> <h2>SYNOPSIS</h2>
<pre><code>  use 5.008;
  use GeoIP2::Database::Reader;
  my $reader = GeoIP2::Database::Reader-&gt;new(
      file    =&gt; '/path/to/database',  # e.g. /home/maxmind/db/GeoIP2-Country.mmdb
      locales =&gt; [ 'en', 'de', ]
  );
  my $city = $reader-&gt;city( ip =&gt; '24.24.24.24' );
  my $country = $city-&gt;country();
  print $country-&gt;iso_code(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a reader API for all GeoIP2 databases. Each method returns a different model class.</p>
<p>If the database does not return a particular piece of data for an IP address, the associated attribute is not populated.</p> <h2>USAGE</h2>
<p>The basic API for this class is the same for all database types. First you create a database reader object with your &quot;file&quot; and &quot;locale&quot; params. Then you call the method corresponding to your database type, passing it the IP address you want to look up.</p>
<p>If the request succeeds, the method call will return a model class for the method point you called.</p>
<p>If the database cannot be read, the reader class throws an exception.</p> <h2>IP GEOLOCATION USAGE</h2>
<p>IP geolocation is inherently imprecise. Locations are often near the center of the population. Any location provided by a GeoIP2 database should not be used to identify a particular address or household.</p> <h2>CONSTRUCTOR</h2>
<p>This class has a single constructor method:</p> <h3>GeoIP2::Database::Reader-&gt;<b>new()</b></h3>
<p>This method creates a new object. It accepts the following arguments:</p>
<ul> <li>file <p>This is the path to the GeoIP2 database which you'd like to query. The path should include the filename.</p> </li> <li>locales <p>This is an array reference where each value is a string indicating a locale. This argument will be passed on to record classes to use when their &quot;name()&quot; methods are called.</p> <p>The order of the locales is significant. When a record class has multiple names (country, city, etc.), its &quot;name()&quot; method will look at each element of this array ref and return the first locale for which it has a name.</p> <p>Note that the only locale which is always present in the GeoIP2 data in &quot;en&quot;. If you do not include this locale, the &quot;name()&quot; method may end up returning &quot;undef&quot; even when the record in question has an English name.</p> <p>Currently, the valid list of locale codes is:</p> </li>
</ul> <ul> <li>de - German</li> <li>en - English <p>English names may still include accented characters if that is the accepted spelling in English. In other words, English does not mean ASCII.</p> </li> <li>es - Spanish</li> <li>fr - French</li> <li>ja - Japanese</li> <li>pt-BR - Brazilian Portuguese</li> <li>ru - Russian</li> <li>zh-CN - simplified Chinese</li>
</ul> <p>Passing any other locale code will result in an error.</p>
<p>The default value for this argument is &quot;['en']&quot;.</p> <h2>REQUEST METHODS</h2>
<p>All of the request methods accept a single argument:</p>
<dl> 
<dt>•</dt> 
<dd>ip <p>This must be a valid IPv4 or IPv6 address. This is the address that you want to look up using the GeoIP2 web service.</p> <p>Unlike the web service client class, you cannot pass the string &quot;me&quot; as your ip address.</p> </dd>
</dl> <h3>$reader-&gt;<b>asn()</b></h3>
<p>This method returns a GeoIP2::Model::ASN object.</p> <h3>$reader-&gt;<b>connection_type()</b></h3>
<p>This method returns a GeoIP2::Model::ConnectionType object.</p> <h3>$reader-&gt;<b>country()</b></h3>
<p>This method returns a GeoIP2::Model::Country object.</p> <h3>$reader-&gt;<b>city()</b></h3>
<p>This method returns a GeoIP2::Model::City object.</p> <h3>$reader-&gt;<b>domain()</b></h3>
<p>This method returns a GeoIP2::Model::Domain object.</p> <h3>$reader-&gt;<b>isp()</b></h3>
<p>This method returns a GeoIP2::Model::ISP object.</p> <h3>$reader-&gt;<b>enterprise()</b></h3>
<p>This method returns a GeoIP2::Model::Enterprise object.</p> <h3>$reader-&gt;<b>anonymous_ip()</b></h3>
<p>This method returns a GeoIP2::Model::AnonymousIP object.</p> <h2>OTHER METHODS</h2> <h3>$reader-&gt;<b>metadata()</b></h3>
<p>This method returns a MaxMind::DB::Metadata object containing information about the database.</p> <h2>EXCEPTIONS</h2>
<p>In the case of a fatal error, the reader will throw a GeoIP2::Error::Generic or GeoIP2::Error::IPAddressNotFound exception object.</p>
<p>This error class has an &quot;$error-&gt;message()&quot; method and overload stringification to show that message. This means that if you don't explicitly catch errors they will ultimately be sent to &quot;STDERR&quot; with some sort of (hopefully) useful error message.</p> <h2>WHAT DATA IS RETURNED?</h2>
<p>While many of the databases return the same basic records, the attributes which can be populated vary between model classes. In addition, while a database may offer a particular piece of data, MaxMind does not always have every piece of data for any given IP address.</p>
<p>Because of these factors, it is possible for any model class to return a record where some or all of the attributes are unpopulated.</p>
<p>See &lt;http://dev.maxmind.com/geoip/geoip2/web-services&gt; for details on what data each end point <i>may</i> return.</p>
<p>Every record class attribute has a corresponding predicate method so you can check to see if the attribute is set.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2019 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
