---
title: "Mojo::Date(3)"
name: "mojo-date"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-date/"
description: "Mojo::Date – HTTP date"
---

<p>Mojo::Date – HTTP date</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Date;
  # Parse
  my $date = Mojo::Date-&gt;new('Sun, 06 Nov 1994 08:49:37 GMT');
  say $date-&gt;epoch;
  # Build
  my $date = Mojo::Date-&gt;new(time + 60);
  say "$date";</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Date implements HTTP date and time functions, based on RFC 7230 &lt;https://tools.ietf.org/html/rfc7230&gt;, RFC 7231 &lt;https://tools.ietf.org/html/rfc7231&gt; and RFC 3339 &lt;https://tools.ietf.org/html/rfc3339&gt;.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Date implements the following attributes.</p> <h3>epoch</h3>
<pre>  my $epoch = $date-&gt;epoch;
  $date     = $date-&gt;epoch(784111777);
</pre>
<p>Epoch seconds, defaults to the current time.</p> <h2>METHODS</h2>
<p>Mojo::Date inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>new</h3>
<pre>  my $date = Mojo::Date-&gt;new;
  my $date = Mojo::Date-&gt;new('Sun Nov  6 08:49:37 1994');
</pre>
<p>Construct a new Mojo::Date object and &quot;parse&quot; date if necessary.</p> <h3>parse</h3>
<pre>  $date = $date-&gt;parse('Sun Nov  6 08:49:37 1994');
</pre>
<p>Parse date.</p>

<pre>  # Epoch
  say Mojo::Date-&gt;new('784111777')-&gt;epoch;
  say Mojo::Date-&gt;new('784111777.21')-&gt;epoch;
  # RFC 822/1123
  say Mojo::Date-&gt;new('Sun, 06 Nov 1994 08:49:37 GMT')-&gt;epoch;
  # RFC 850/1036
  say Mojo::Date-&gt;new('Sunday, 06-Nov-94 08:49:37 GMT')-&gt;epoch;
  # Ansi C asctime()
  say Mojo::Date-&gt;new('Sun Nov  6 08:49:37 1994')-&gt;epoch;
  # RFC 3339
  say Mojo::Date-&gt;new('1994-11-06T08:49:37Z')-&gt;epoch;
  say Mojo::Date-&gt;new('1994-11-06T08:49:37')-&gt;epoch;
  say Mojo::Date-&gt;new('1994-11-06T08:49:37.21Z')-&gt;epoch;
  say Mojo::Date-&gt;new('1994-11-06T08:49:37+01:00')-&gt;epoch;
  say Mojo::Date-&gt;new('1994-11-06T08:49:37-01:00')-&gt;epoch;
</pre> <h3>to_datetime</h3>
<pre>  my $str = $date-&gt;to_datetime;
</pre>
<p>Render RFC 3339 &lt;https://tools.ietf.org/html/rfc3339&gt; date and time.</p>

<pre>  # &quot;1994-11-06T08:49:37Z&quot;
  Mojo::Date-&gt;new(784111777)-&gt;to_datetime;
  # &quot;1994-11-06T08:49:37.21Z&quot;
  Mojo::Date-&gt;new(784111777.21)-&gt;to_datetime;
</pre> <h3>to_string</h3>
<pre>  my $str = $date-&gt;to_string;
</pre>
<p>Render date suitable for HTTP messages.</p>

<pre>  # &quot;Sun, 06 Nov 1994 08:49:37 GMT&quot;
  Mojo::Date-&gt;new(784111777)-&gt;to_string;
</pre> <h2>OPERATORS</h2>
<p>Mojo::Date overloads the following operators.</p> <h3>bool</h3>
<pre>  my $bool = !!$date;
</pre>
<p>Always true.</p> <h3>stringify</h3>
<pre>  my $str = &quot;$date&quot;;
</pre>
<p>Alias for &quot;to_string&quot;.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
