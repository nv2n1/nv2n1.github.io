---
title: "GeoIP2::WebService::Client(3)"
name: "geoip2-webservice-client"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geoip2-webservice-client/"
description: "GeoIP2::WebService::Client – Perl API for the GeoIP2 Precision web services"
---

<p>GeoIP2::WebService::Client – Perl API for the GeoIP2 Precision web services</p> <h2>VERSION</h2>
<p>version 2.006002</p> <h2>SYNOPSIS</h2>
<pre><code>  use 5.008;
  use GeoIP2::WebService::Client;
  # This creates a Client object that can be reused across requests.
  # Replace "42" with your account id and "abcdef123456" with your license
  # key.
  my $client = GeoIP2::WebService::Client-&gt;new(
      account_id  =&gt; 42,
      license_key =&gt; 'abcdef123456',
  );
  # Replace "insights" with the method corresponding to the web service
  # that you are using, e.g., "country", "city".
  my $insights = $client-&gt;insights( ip =&gt; '24.24.24.24' );
  my $country = $insights-&gt;country();
  print $country-&gt;iso_code(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a client API for all the GeoIP2 Precision web service end points. The end points are Country, City, and Insights. Each end point returns a different set of data about an IP address, with Country returning the least data and Insights the most.</p>
<p>Each web service end point is represented by a different model class, and these model classes in turn contain multiple Record classes. The record classes have attributes which contain data about the IP address.</p>
<p>If the web service does not return a particular piece of data for an IP address, the associated attribute is not populated.</p>
<p>The web service may not return any information for an entire record, in which case all of the attributes for that record class will be empty.</p> <h2>SSL</h2>
<p>Requests to the GeoIP2 web service are always made with SSL.</p> <h2>USAGE</h2>
<p>The basic API for this class is the same for all of the web service end points. First you create a web service object with your MaxMind &quot;account_id&quot; and &quot;license_key&quot;, then you call the method corresponding to a specific end point, passing it the IP address you want to look up.</p>
<p>If the request succeeds, the method call will return a model class for the end point you called. This model in turn contains multiple record classes, each of which represents part of the data returned by the web service.</p>
<p>If the request fails, the client class throws an exception.</p> <h2>IP GEOLOCATION USAGE</h2>
<p>IP geolocation is inherently imprecise. Locations are often near the center of the population. Any location provided by a GeoIP2 web service should not be used to identify a particular address or household.</p> <h2>CONSTRUCTOR</h2>
<p>This class has a single constructor method:</p> <h3>GeoIP2::WebService::Client-&gt;<b>new()</b></h3>
<p>This method creates a new client object. It accepts the following arguments:</p>
<ul> <li>account_id <p>Your MaxMind Account ID. Go to &lt;https://www.maxmind.com/en/my_license_key&gt; to see your MaxMind Account ID and license key.</p> <p><b>Note</b>: This replaces a previous &quot;user_id&quot; parameter, which is still supported for backwards-compatibility, but should no longer be used for new code.</p> <p>This argument is required.</p> </li> <li>license_key <p>Your MaxMind license key. Go to &lt;https://www.maxmind.com/en/my_license_key&gt; to see your MaxMind Account ID and license key.</p> <p>This argument is required.</p> </li> <li>locales <p>This is an array reference where each value is a string indicating a locale. This argument will be passed onto record classes to use when their &quot;name()&quot; methods are called.</p> <p>The order of the locales is significant. When a record class has multiple names (country, city, etc.), its &quot;name()&quot; method will look at each element of this array ref and return the first locale for which it has a name.</p> <p>Note that the only locale which is always present in the GeoIP2 data in &quot;en&quot;. If you do not include this locale, the &quot;name()&quot; method may end up returning &quot;undef&quot; even when the record in question has an English name.</p> <p>Currently, the valid list of locale codes is:</p> </li>
</ul> <ul> <li>de - German</li> <li>en - English <p>English names may still include accented characters if that is the accepted spelling in English. In other words, English does not mean ASCII.</p> </li> <li>es - Spanish</li> <li>fr - French</li> <li>ja - Japanese</li> <li>pt-BR - Brazilian Portuguese</li> <li>ru - Russian</li> <li>zh-CN - simplified Chinese</li>
</ul> <p>Passing any other locale code will result in an error.</p>
<p>The default value for this argument is &quot;['en']&quot;.</p> <ul> <li>host <p>The hostname to make a request against. This defaults to &quot;geoip.maxmind.com&quot;. In most cases, you should not need to set this explicitly.</p> </li> <li>ua <p>This argument allows you to your own LWP::UserAgent object. This is useful if you cannot use a vanilla LWP object, for example if you need to set proxy parameters.</p> <p>This can actually be any object which supports &quot;agent()&quot; and &quot;request()&quot; methods. This method will be called with an HTTP::Request object as its only argument. This method must return an HTTP::Response object.</p> </li>
</ul> <h2>REQUEST METHODS</h2>
<p>All of the request methods accept a single argument:</p>
<dl> 
<dt>•</dt> 
<dd>ip <p>This must be a valid IPv4 or IPv6 address, or the string &quot;me&quot;. This is the address that you want to look up using the GeoIP2 web service.</p> <p>If you pass the string &quot;me&quot; then the web service returns data on the client system's IP address. Note that this is the IP address that the web service sees. If you are using a proxy, the web service will not see the client system's actual IP address.</p> </dd>
</dl> <h3>$client-&gt;<b>country()</b></h3>
<p>This method calls the GeoIP2 Precision: Country end point. It returns a GeoIP2::Model::Country object.</p> <h3>$client-&gt;<b>city()</b></h3>
<p>This method calls the GeoIP2 Precision: City end point. It returns a GeoIP2::Model::City object.</p> <h3>$client-&gt;<b>insights()</b></h3>
<p>This method calls the GeoIP2 Precision: Insights end point. It returns a GeoIP2::Model::Insights object.</p> <h2>User-Agent HEADER</h2>
<p>This module will set the User-Agent header to include the package name and version of this module (or a subclass if you use one), the package name and version of the user agent object, and the version of Perl.</p>
<p>This is set in order to help us support individual users, as well to determine support policies for dependencies and Perl itself.</p> <h2>EXCEPTIONS</h2>
<p>For details on the possible errors returned by the web service itself, see &lt;http://dev.maxmind.com/geoip/geoip2/web-services&gt; for the GeoIP2 web service docs.</p>
<p>If the web service returns an explicit error document, this is thrown as a GeoIP2::Error::WebService exception object. If some other sort of error occurs, this is thrown as a GeoIP2::Error::HTTP object. The difference is that the web service error includes an error message and error code delivered by the web service. The latter is thrown when some sort of unanticipated error occurs, such as the web service returning a 500 or an invalid error document.</p>
<p>If the web service returns any status code besides 200, 4xx, or 5xx, this also becomes a GeoIP2::Error::HTTP object.</p>
<p>Finally, if the web service returns a 200 but the body is invalid, the client throws a GeoIP2::Error::Generic object.</p>
<p>All of these error classes have an &quot;$error-&gt;message()&quot; method and overload stringification to show that message. This means that if you don't explicitly catch errors they will ultimately be sent to &quot;STDERR&quot; with some sort of (hopefully) useful error message.</p> <h2>WHAT DATA IS RETURNED?</h2>
<p>While many of the end points return the same basic records, the attributes which can be populated vary between end points. In addition, while an end point may offer a particular piece of data, MaxMind does not always have every piece of data for any given IP address.</p>
<p>Because of these factors, it is possible for any end point to return a record where some or all of the attributes are unpopulated.</p>
<p>See &lt;http://dev.maxmind.com/geoip/geoip2/web-services&gt; for details on what data each end point <i>may</i> return.</p>
<p>The only piece of data which is always returned is the &quot;ip_address&quot; key in the &quot;GeoIP2::Record::Traits&quot; record.</p>
<p>Every record class attribute has a corresponding predicate method so you can check to see if the attribute is set.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2019 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
