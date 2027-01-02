---
title: "GeoIP2::Error::Type(3)"
name: "geoip2-error-type"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geoip2-error-type/"
description: "GeoIP2::Error::Type – A type validation error."
---

<p>GeoIP2::Error::Type – A type validation error.</p> <h2>VERSION</h2>
<p>version 2.006002</p> <h2>SYNOPSIS</h2>
<pre><code>  use 5.008;
  use GeoIP2::WebService::Client;
  use Scalar::Util qw( blessed );
  use Try::Tiny;
  my $client = GeoIP2::WebService::Client-&gt;new(
      account_id  =&gt; 42,
      license_key =&gt; 'abcdef123456',
  );
  try {
      $client-&gt;insights( ip =&gt; '24.24.24.24' );
  }
  catch {
      die $_ unless blessed $_;
      if ( $_-&gt;isa('GeoIP2::Error::Type') ) {
          log_validation_error(
              type   =&gt; $_-&gt;name(),
              value  =&gt; $_-&gt;value(),
          );
      }
      # handle other exceptions
  };</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a Moo type validation error. It extends Throwable::Error and adds attributes of its own.</p> <h2>METHODS</h2>
<p>The &quot;$error-&gt;message()&quot;, and &quot;$error-&gt;stack_trace()&quot; methods are inherited from Throwable::Error. It also provide two methods of its own:</p> <h3>$error-&gt;<b>name()</b></h3>
<p>Returns the name of the type which failed validation.</p> <h3>$error-&gt;<b>value()</b></h3>
<p>Returns the value which triggered the validation failure.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/GeoIP2-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mfowler@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2019 by MaxMind, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
