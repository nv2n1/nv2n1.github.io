---
title: "HTTP::Tinyish(3)"
name: "http-tinyish"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-tinyish/"
description: "HTTP::Tinyish – HTTP::Tiny compatible HTTP client wrappers"
---

<p>HTTP::Tinyish – HTTP::Tiny compatible HTTP client wrappers</p> <h2>SYNOPSIS</h2>
<pre><code>  my $http = HTTP::Tinyish-&gt;new(agent =&gt; "Mozilla/4.0");
  my $res = $http-&gt;get("http://www.cpan.org/");
  warn $res-&gt;{status};
  $http-&gt;post("http://example.com/post", {
      headers =&gt; { "Content-Type" =&gt; "application/x-www-form-urlencoded" },
      content =&gt; "foo=bar&amp;baz=quux",
  });
  $http-&gt;mirror("http://www.cpan.org/modules/02packages.details.txt.gz", "./02packages.details.txt.gz");</code></pre><h2>DESCRIPTION</h2>
<p>HTTP::Tinyish is a wrapper module for HTTP client modules LWP, HTTP::Tiny and HTTP client software &quot;curl&quot; and &quot;wget&quot;.</p>
<p>It provides an API compatible to HTTP::Tiny, and the implementation has been extracted out of App::cpanminus. This module can be useful in a restrictive environment where you need to be able to download CPAN modules without an HTTPS support in built-in HTTP library.</p> <h2>BACKEND SELECTION</h2>
<p>Backends are searched in the order of: LWP, HTTP::Tiny, &quot;curl&quot; and &quot;wget&quot;. HTTP::Tinyish will auto-detect if the backend also supports HTTPS, and use the appropriate backend based on the given URL to the request methods.</p>
<p>For example, if you only have HTTP::Tiny but without SSL related modules, it is possible that:</p>

<pre>  my $http = HTTP::Tinyish-&gt;new;
  $http-&gt;get(&quot;http://example.com&quot;);  # uses HTTP::Tiny
  $http-&gt;get(&quot;https://example.com&quot;); # uses curl
</pre> <h2>COMPATIBILITIES</h2>
<p>All request related methods such as &quot;get&quot;, &quot;post&quot;, &quot;put&quot;, &quot;delete&quot;, &quot;request&quot;, &quot;patch&quot; and &quot;mirror&quot; are supported.</p> <h3>LWP</h3>
<ul> <li>LWP backend requires LWP 5.802 or over to be functional, and LWP::Protocol::https to send HTTPS requests.</li> <li>&quot;mirror&quot; method doesn't consider third options hash into account (i.e. you can't override the HTTP headers).</li> <li>proxy is automatically detected from environment variables.</li> <li>&quot;timeout&quot;, &quot;max_redirect&quot;, &quot;agent&quot;, &quot;default_headers&quot; and &quot;verify_SSL&quot; are translated.</li>
</ul> <h3>HTTP::Tiny</h3>
<p>Because the actual HTTP::Tiny backend is used, all APIs are supported.</p> <h3>Curl</h3>
<ul> <li>This module has been tested with curl 7.22 and later.</li> <li>HTTPS support is automatically detected by running &quot;curl --version&quot; and see its protocol output.</li> <li>&quot;timeout&quot;, &quot;max_redirect&quot;, &quot;agent&quot;, &quot;default_headers&quot; and &quot;verify_SSL&quot; are supported.</li>
</ul> <h3>Wget</h3>
<ul> <li>This module requires Wget 1.12 and later.</li> <li>Wget prior to 1.15 doesn't support sending custom HTTP methods, so if you use &quot;$http-&gt;put&quot; for example, you'll get an internal error response (599).</li> <li>HTTPS support is automatically detected.</li> <li>mirror() method doesn't send &quot;If-Modified-Since&quot; header to the server, which will result in full-download every time because &quot;wget&quot; doesn't support &quot;--timestamping&quot; combined with &quot;-O&quot; option.</li> <li>&quot;timeout&quot;, &quot;max_redirect&quot;, &quot;agent&quot;, &quot;default_headers&quot; and &quot;verify_SSL&quot; are supported.</li>
</ul> <h2>SIMILAR MODULES</h2>
<ul> <li>File::Fetch - is core since 5.10. Has support for non-HTTP protocols such as ftp and git. Does not support HTTPS or basic authentication as of this writing.</li> <li>Plient - provides more complete runtime API, but seems only compatible on Unix environments. Does not support <b>mirror()</b> method.</li>
</ul> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>COPYRIGHT</h2>
<p>Tatsuhiko Miyagawa, 2015-</p> <h2>LICENSE</h2>
<p>This module is licensed under the same terms as Perl itself.</p>
