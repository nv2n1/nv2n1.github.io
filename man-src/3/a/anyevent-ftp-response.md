---
title: "AnyEvent::FTP::Response(3)"
name: "anyevent-ftp-response"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-response/"
description: "AnyEvent::FTP::Response – Response class for asynchronous ftp client"
---

<p>AnyEvent::FTP::Response – Response class for asynchronous ftp client</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>DESCRIPTION</h2>
<p>Instances of this class represent a FTP server response.</p> <h2>ATTRIBUTES</h2> <h3>code</h3>
<pre> my $code = $client-&gt;code;
</pre>
<p>Integer code for the message. These can be categorized thus:</p>
<dl> 
<dt>1xx</dt> 
<dd>Positive preliminary reply</dd> 
<dt>2xx</dt> 
<dd>Positive completion reply</dd> 
<dt>3xx</dt> 
<dd>Positive intermediate reply</dd> 
<dt>4xx</dt> 
<dd>Transient negative reply</dd> 
<dt>5xx</dt> 
<dd>Permanent negative reply</dd>
</dl>
<p>Generally &quot;4xx&quot; and &quot;5xx&quot; messages are errors, where as &quot;1xx&quot;, &quot;3xx&quot; are various states of (at least so far) successful operations. &quot;2xx&quot; indicates a completely successful operation.</p> <h3>message</h3>
<pre> my $message = $res-&gt;message;
</pre>
<p>The human readable message returned from the server. This is always a list reference, even if the server only returned one line.</p> <h2>METHODS</h2> <h3>is_success</h3>
<pre> my $bool = $res-&gt;is_success;
</pre>
<p>True if the response does not represent an error condition (codes &quot;1xx&quot;, &quot;2xx&quot; or &quot;3xx&quot;).</p> <h3>is_preliminary</h3>
<pre> my $bool = $res-&gt;is_preliminary;
</pre>
<p>True if the response is a preliminary positive reply (code &quot;1xx&quot;).</p> <h3>as_string</h3>
<pre> my $str = $res-&gt;as_string;
 my $str = &quot;$res&quot;;
</pre>
<p>Returns a string representation of the response. This may not be exactly what was returned by the server, but will include the code and at least part of the message in a human readable format.</p>
<p>You can also get this string by treating objects of this class as a string (using it in a double quoted string, or by using string operators):</p>

<pre> print &quot;$res&quot;;
</pre>
<p>is the same as</p>

<pre> print $res-&gt;as_string;
</pre> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
