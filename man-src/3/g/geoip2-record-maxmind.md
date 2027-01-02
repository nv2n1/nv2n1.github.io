---
title: "GeoIP2::Record::MaxMind(3)"
name: "geoip2-record-maxmind"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geoip2-record-maxmind/"
description: "GeoIP2::Record::MaxMind – Contains data for the maxmind record returned from a web service query"
---

<p>GeoIP2::Record::MaxMind – Contains data for the maxmind record returned from a web service query</p> <h2>VERSION</h2>
<p>version 2.006002</p> <h2>SYNOPSIS</h2>
<pre><code>  use 5.008;
  use GeoIP2::WebService::Client;
  my $client = GeoIP2::WebService::Client-&gt;new(
      account_id  =&gt; 42,
      license_key =&gt; 'abcdef123456',
  );
  my $insights = $client-&gt;insights( ip =&gt; '24.24.24.24' );
  my $maxmind_rec = $insights-&gt;maxmind();
  print $maxmind_rec-&gt;queries_remaining(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class contains the maxmind record data returned from a web service query.</p>
<p>Unlike other record classes, the data in this record is associated with your MaxMind account, not with an IP address.</p>
<p>This record is returned by all the end points.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>$maxmind_rec-&gt;<b>queries_remaining()</b></h3>
<p>The number of queries remaining for the end point you just queried. Note that this is an approximation as query counts are only periodically synced across all of MaxMind's servers.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2019 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
