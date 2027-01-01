---
title: "Cookie::Baker(3)"
name: "cookie-baker"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cookie-baker/"
description: "Cookie::Baker – Cookie string generator / parser"
---

<p>Cookie::Baker – Cookie string generator / parser</p> <h2>SYNOPSIS</h2>
<pre><code>    use Cookie::Baker;
    $headers-&gt;push_header('Set-Cookie', bake_cookie($key,$val));
    my $cookies_hashref = crush_cookie($headers-&gt;header('Cookie'));</code></pre><h2>DESCRIPTION</h2>
<p>Cookie::Baker provides simple cookie string generator and parser.</p> <h2>XS IMPLEMENTATION</h2>
<p>This module tries to use Cookie::Baker::XS's crush_cookie by default. If this fails, it will use Cookie::Baker's pure Perl crush_cookie.</p>
<p>There is no XS implementation of bake_cookie yet.</p> <h2>FUNCTION</h2>
<dl> 
<dt>bake_cookie</dt> 
<dd> <pre>  my $cookie = bake_cookie('foo','val');
  my $cookie = bake_cookie('foo', {
      value =&gt; 'val',
      path =&gt; &quot;test&quot;,
      domain =&gt; '.example.com',
      expires =&gt; '+24h'
  } );
    </pre> <p>Generates a cookie string for an HTTP response header. The first argument is the cookie's name and the second argument is a plain string or hash reference that can contain keys such as &quot;value&quot;, &quot;domain&quot;, &quot;expires&quot;, &quot;path&quot;, &quot;httponly&quot;, &quot;secure&quot;, &quot;max-age&quot;, &quot;samesite&quot;.</p> </dd>
</dl> <dl> 
<dt>value</dt> 
<dd>Cookie's value.</dd> 
<dt>domain</dt> 
<dd>Cookie's domain.</dd> 
<dt>partitioned</dt> 
<dd>If true, sets Partitioned flag, and also enforces secure, SameSite=None. false by default. Cookies Having Independent Partitioned State specification &lt;https://www.ietf.org/archive/id/draft-cutler-httpbis-partitioned-cookies-00.html&gt;</dd> 
<dt>expires</dt> 
<dd>Cookie's expires date time. Several formats are supported:  <pre>  expires =&gt; time + 24 * 60 * 60 # epoch time
  expires =&gt; 'Wed, 03-Nov-2010 20:54:16 GMT'
  expires =&gt; '+30s' # 30 seconds from now
  expires =&gt; '+10m' # ten minutes from now
  expires =&gt; '+1h'  # one hour from now
  expires =&gt; '-1d'  # yesterday (i.e. &quot;ASAP!&quot;)
  expires =&gt; '+3M'  # in three months
  expires =&gt; '+10y' # in ten years time (60*60*24*365*10 seconds)
  expires =&gt; 'now'  #immediately
    </pre> </dd> 
<dt>max-age</dt> 
<dd>If defined, sets the max-age for the cookie.</dd> 
<dt>path</dt> 
<dd>Cookie's path.</dd> 
<dt>httponly</dt> 
<dd>If true, sets HttpOnly flag. false by default.</dd> 
<dt>secure</dt> 
<dd>If true, sets secure flag. false by default.</dd> 
<dt>samesite</dt> 
<dd>If defined as 'lax' or 'strict' or 'none' (case-insensitive), sets the SameSite restriction for the cookie as described in the draft proposal &lt;https://tools.ietf.org/html/draft-west-first-party-cookies-07&gt;, which is already implemented in Chrome (v51), Safari (v12), Edge (v16), Opera (v38) and Firefox (v60).</dd>
</dl> 
<dl> 
<dt>crush_cookie</dt> 
<dd>Parses cookie string and returns a hashref.  <pre>    my $cookies_hashref = crush_cookie($headers-&gt;header('Cookie'));
    my $cookie_value = $cookies_hashref-&gt;{cookie_name}
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>CPAN already has many cookie related modules. But there is no simple cookie string generator and parser module.</p>
<p>CGI, CGI::Simple, Plack, Dancer::Cookie</p> <h2>LICENSE</h2>
<p>Copyright (C) Masahiro Nagano.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Masahiro Nagano &lt;kazeburo@gmail.com&gt;</p>
