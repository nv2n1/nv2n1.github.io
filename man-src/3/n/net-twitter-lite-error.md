---
title: "Net::Twitter::Lite::Error(3)"
name: "net-twitter-lite-error"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-twitter-lite-error/"
description: "Net::Twitter::Lite::Error – Encapsulates errors thrown by Net::Twitter::Lite"
---

<p>Net::Twitter::Lite::Error – Encapsulates errors thrown by Net::Twitter::Lite</p> <h2>VERSION</h2>
<p>version 0.12008</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Twitter::Lite;
  my $nt = Net::Twitter::Lite-&gt;new;
  my $r = eval { $nt-&gt;friends_timeline };
  warn "$@\n" if $@;</code></pre><h2>DESCRIPTION</h2>
<p><b>Net::Twitter::Lite::Error</b> encapsulates errors thrown by &quot;Net::Twitter::Lite&quot;. A &quot;Net::Twitter::Lite::Error&quot; object will contain an &quot;HTTP::Response&quot;, and a HASHREF containing Twitter API error information if one was returned by Twitter.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Constructs an &quot;Net::Twitter::Lite::Error&quot; object with an HTTP::Response and optionally a Twitter error HASH ref. It takes HASH of arguments. Examples:  <pre>  my $e = Net::Twitter::Lite::Error-&gt;new(http_response =&gt; $res, twitter_error =&gt; $te);
  my $e = Net::Twitter::Lite::Error-&gt;new(http_response =&gt; $res);
    </pre> </dd> 
<dt>twitter_error</dt> 
<dd>Get or set the encapsulated Twitter API error HASH ref.</dd> 
<dt>http_response</dt> 
<dd>Get or set the encapsulated HTTP::Response instance.</dd> 
<dt>code</dt> 
<dd>Returns the HTTP Status Code from the encapsulated HTTP::Response</dd> 
<dt>message</dt> 
<dd>Returns the HTTP Status Message from the encapsulated HTTP::Response</dd> 
<dt>error</dt> 
<dd>Returns an error message as a string. The message be the &quot;error&quot; element of the encapsulated Twitter API HASH ref, if there is one. Otherwise it will return a string containing the HTTP Status Code and Message. If the &quot;Net::Twitter::Lite::Error&quot; instance does not contain either an HTTP::Response or a Twitter Error HASH ref, or the HTTP::Response has no status code or message, &quot;error&quot; returns the string '[unknown]'. <p>A Net::Twitter::Lite::Error stringifies to the &quot;error&quot; message.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Twitter::Lite</p> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
