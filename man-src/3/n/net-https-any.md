---
title: "Net::HTTPS::Any(3)"
name: "net-https-any"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-https-any/"
description: "Net::HTTPS::Any – Simple HTTPS client"
---

<p>Net::HTTPS::Any – Simple HTTPS client</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::HTTPS::Any qw(https_get https_post);
  
  ( $page, $response, %reply_headers )
      = https_get(
                   { 'host' =&gt; 'www.fortify.net',
                     'port' =&gt; 443,
                     'path' =&gt; '/sslcheck.html',
                     'args' =&gt; { 'field' =&gt; 'value' },
                     #'args' =&gt; [ 'field'=&gt;'value' ], #order preserved
                   },
                 );
  ( $page, $response, %reply_headers )
      = https_post(
                    'host' =&gt; 'www.google.com',
                    'port' =&gt; 443,
                    'path' =&gt; '/accounts/ServiceLoginAuth',
                    'args' =&gt; { 'field' =&gt; 'value' },
                    #'args' =&gt; [ 'field'=&gt;'value' ], #order preserved
                  );
  
  #...</code></pre><h2>DESCRIPTION</h2>
<p>This is a wrapper around Net::SSLeay providing a simple interface for the use of Business::OnlinePayment.</p>
<p>It used to allow switching between Net::SSLeay and Crypt::SSLeay implementations, but that was obsoleted. If you need to do that, use LWP instead. You can set $Net::HTTPS::SSL_SOCKET_CLASS = &quot;Net::SSL&quot; for Crypt::SSLeay instead of the default Net::SSLeay (since 6.02).</p> <h2>FUNCTIONS</h2> <h3>https_get HASHREF | FIELD =&gt; VALUE, ...</h3>
<p>Accepts parameters as either a hashref or a list of fields and values.</p>
<p>Parameters are:</p>
<dl> 
<dt>host</dt> 
 
<dt>port</dt> 
 
<dt>path</dt> 
 
<dt>headers (hashref)</dt> 
<dd>For example: { 'X-Header1' =&gt; 'value', ... }</dd> 
<dt>args</dt> 
<dd>CGI arguments, either as a hashref or a listref. In the latter case, ordering is preserved (see Tie::IxHash to do so when passing a hashref).</dd> 
<dt>debug</dt> 
<dd>Set true to enable debugging.</dd>
</dl>
<p>Returns a list consisting of the page content as a string, the HTTP response code and message (i.e. &quot;200 OK&quot; or &quot;404 Not Found&quot;), and a list of key/value pairs representing the HTTP response headers.</p> <h3>https_post HASHREF | FIELD =&gt; VALUE, ...</h3>
<p>Accepts parameters as either a hashref or a list of fields and values.</p>
<p>Parameters are:</p>
<dl> 
<dt>host</dt> 
 
<dt>port</dt> 
 
<dt>path</dt> 
 
<dt>headers (hashref)</dt> 
<dd>For example: { 'X-Header1' =&gt; 'value', ... }</dd> 
<dt>Content-Type</dt> 
<dd>Defaults to &quot;application/x-www-form-urlencoded&quot; if not specified.</dd> 
<dt>args</dt> 
<dd>CGI arguments, either as a hashref or a listref. In the latter case, ordering is preserved (see Tie::IxHash to do so when passing a hashref).</dd> 
<dt>content</dt> 
<dd>Raw content (overrides args). A simple scalar containing the raw content.</dd> 
<dt>debug</dt> 
<dd>Set true to enable debugging in the underlying SSL module.</dd>
</dl>
<p>Returns a list consisting of the page content as a string, the HTTP response code and message (i.e. &quot;200 OK&quot; or &quot;404 Not Found&quot;), and a list of key/value pairs representing the HTTP response headers.</p> <h2>AUTHOR</h2>
<p>Ivan Kohler, &quot;&lt;ivan-net-https-any at freeside.biz&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-net-https-any at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Net-HTTPS-Any&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Net::HTTPS::Any
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Net-HTTPS-Any&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Net-HTTPS-Any&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Net-HTTPS-Any&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Net-HTTPS-Any&gt;</p> </li>
</ul> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2016 Freeside Internet Services, Inc. (http://freeside.biz/) All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
