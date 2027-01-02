---
title: "Mango::BSON::Time(3)"
name: "mango-bson-time"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-bson-time/"
description: "Mango::BSON::Time – Datetime type"
---

<p>Mango::BSON::Time – Datetime type</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::BSON::Time;
  my $time = Mango::BSON::Time-&gt;new(time * 1000);
  say $time-&gt;to_epoch;</code></pre><h2>DESCRIPTION</h2>
<p>Mango::BSON::Time is a container for the BSON datetime type used by Mango::BSON.</p> <h2>METHODS</h2>
<p>Mango::BSON::Time inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>new</h3>
<pre>  my $time = Mango::BSON::Time-&gt;new;
  my $time = Mango::BSON::Time-&gt;new(time * 1000);
</pre>
<p>Construct a new Mango::BSON::Time object.</p> <h3>TO_JSON</h3>
<pre>  my $num = $time-&gt;TO_JSON;
</pre>
<p>Numeric representation of time.</p> <h3>to_datetime</h3>
<pre>  my $str = $time-&gt;to_datetime;
</pre>
<p>Convert time to RFC 3339 &lt;http://tools.ietf.org/html/rfc3339&gt; date and time.</p> <h3>to_epoch</h3>
<pre>  my $epoch = $time-&gt;to_epoch;
</pre>
<p>Convert time to floating seconds since the epoch.</p> <h3>to_string</h3>
<pre>  my $str = $time-&gt;to_string;
</pre>
<p>Stringify time.</p> <h2>OPERATORS</h2>
<p>Mango::BSON::Time overloads the following operators.</p> <h3>bool</h3>
<pre>  my $bool = !!$time;
</pre>
<p>Always true.</p> <h3>stringify</h3>
<pre>  my $str = &quot;$time&quot;;
</pre>
<p>Alias for &quot;to_string&quot;.</p> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
