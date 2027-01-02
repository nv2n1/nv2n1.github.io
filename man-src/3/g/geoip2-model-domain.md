---
title: "GeoIP2::Model::Domain(3)"
name: "geoip2-model-domain"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geoip2-model-domain/"
description: "GeoIP2::Model::Domain – Model class for the GeoIP2 Domain database"
---

<p>GeoIP2::Model::Domain – Model class for the GeoIP2 Domain database</p> <h2>VERSION</h2>
<p>version 2.006002</p> <h2>SYNOPSIS</h2>
<pre><code>  use 5.008;
  use GeoIP2::Model::Domain;
  my $domain = GeoIP2::Model::Domain-&gt;new(
      raw  =&gt; { domain =&gt; 'maxmind.com', ip_address =&gt; '24.24.24.24'}
  );
  print $domain-&gt;domain(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a model for the data returned by the GeoIP2 Domain database.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>$domain-&gt;<b>domain()</b></h3>
<p>Returns the domain as a string.</p> <h3>$domain-&gt;<b>ip_address()</b></h3>
<p>Returns the IP address used in the lookup.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2019 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
