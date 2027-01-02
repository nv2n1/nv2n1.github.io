---
title: "Mango::BSON::Timestamp(3)"
name: "mango-bson-timestamp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-bson-timestamp/"
description: "Mango::BSON::Timestamp – Timestamp type"
---

<p>Mango::BSON::Timestamp – Timestamp type</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::BSON::Timestamp;
  my $ts = Mango::BSON::Timestamp-&gt;new(seconds =&gt; 23, increment =&gt; 5);</code></pre><h2>DESCRIPTION</h2>
<p>Mango::BSON::Timestamp is a container for the BSON timestamp type used by Mango::BSON.</p> <h2>ATTRIBUTES</h2>
<p>Mango::BSON::Timestamp implements the following attributes.</p> <h3>seconds</h3>
<pre>  my $seconds = $ts-&gt;seconds;
  $ts         = $ts-&gt;seconds(23);
</pre>
<p>Seconds.</p> <h3>increment</h3>
<pre>  my $inc = $ts-&gt;increment;
  $tz     = $ts-&gt;increment(5);
</pre>
<p>Increment.</p> <h2>METHODS</h2>
<p>Mango::BSON::Timestamp inherits all methods from Mojo::Base.</p> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
