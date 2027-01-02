---
title: "HTTP::Parser::XS(3)"
name: "http-parser-xs"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-parser-xs/"
description: "HTTP::Parser::XS – a fast, primitive HTTP request parser"
---

<p>HTTP::Parser::XS – a fast, primitive HTTP request parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Parser::XS qw(parse_http_request);
  # for HTTP servers
  my $ret = parse_http_request(
      "GET / HTTP/1.0\r\nHost: ...\r\n\r\n",
      \%env,
  );
  if ($ret == -2) {
      # request is incomplete
      ...
  } elsif ($ret == -1) {
      # request is broken
      ...
  } else {
      # $ret includes the size of the request, %env now contains a PSGI
      # request, if it is a POST / PUT request, read request content by
      # yourself
      ...
  }
  # for HTTP clients
  use HTTP::Parser::XS qw(parse_http_response HEADERS_AS_ARRAYREF);
  my %special_headers = (
    'content-length' =&gt; undef,
  );
  my($ret, $minor_version, $status, $message, $headers)
    = parse_http_response($response, HEADERS_AS_ARRAYREF, \%special_headers);
  if($ret == -1) }
    # response is incomplete
  }
  elsif($ret == -2) {
    # response is broken
  }
  else {
    # $ret is the length of the headers, starting the content body
    # the other values are the response messages. For example:
    # $status  = 200
    # $message = "OK"
    # $headers = [ 'content-type' =&gt; 'text/html', ... ]
    # and $special_headers{'content-length'} will be filled in
  }</code></pre><h2>DESCRIPTION</h2>
<p>HTTP::Parser::XS is a fast, primitive HTTP request/response parser.</p>
<p>The request parser can be used either for writing a synchronous HTTP server or a event-driven server.</p>
<p>The response parser can be used for writing HTTP clients.</p>
<p>Note that even if this distribution name ends &quot;::XS&quot;, <b>pure Perl</b> implementation is supported, so you can use this module on compiler-less environments.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>parse_http_request($request_string, \%env)</dt> 
<dd>Tries to parse given request string, and if successful, inserts variables into %env. For the name of the variables inserted, please refer to the PSGI specification. The return values are:</dd>
</dl> <dl> 
<dt>&gt;=0</dt> 
<dd>length of the request (request line and the request headers), in bytes</dd> 
<dt>-1</dt> 
<dd>given request is corrupt</dd> 
<dt>-2</dt> 
<dd>given request is incomplete</dd>
</dl> <p>Note that the semantics of PATH_INFO is somewhat different from Apache. First, HTTP::Parser::XS does not validate the variable; it does not raise an error even if PATH_INFO does not start with &quot;/&quot;. Second, the variable is conformant to RFC 3875 (and PSGI / Plack) in the fact that &quot;//&quot; and &quot;..&quot; appearing in PATH_INFO are preserved whereas Apache transcodes them.</p> <dl> 
<dt>parse_http_response($response_string, $header_format, \%special_headers)</dt> 
<dd>Tries to parse given response string. <i>$header_format</i><i></i> must be &quot;HEADERS_AS_ARRAYREF&quot;, &quot;HEADERS_AS_HASHREF&quot;, or &quot;HEADERS_NONE&quot;, which are exportable constants. <p>The optional <i>%special_headers</i><i></i> is for headers you specifically require. You can set any HTTP response header names, which must be lower-cased, and their default values, and then the values are filled in by parse_http_response(). For example, if you want the &quot;Cointent-Length&quot; field, set its name with default values like &quot;%h = ('content-length' =&gt; undef)&quot; and pass it as <i></i><i>%special_headers</i><i></i>. After parsing, $h{'content-length'} is set if the response has the &quot;Content-Length&quot; field, otherwise it's not touched.</p> <p>The return values are:</p> </dd>
</dl> <dl> 
<dt>$ret</dt> 
<dd>The parsering status, which is the same as parse_http_response(). i.e. the length of the response headers in bytes, -1 for incomplete headers, or -2 for errors. <p>If the given response string is broken or imcomplete, parse_http_response() returns only this value.</p> </dd> 
<dt>$minor_version</dt> 
<dd>The minor version of the given response. i.e. 1 for HTTP/1.1, 0 for HTTP/1.0.</dd> 
<dt>$status</dt> 
<dd>The HTTP status of the given response. e.g. 200 for success.</dd> 
<dt>$message</dt> 
<dd>The HTTP status message. e.g. &quot;OK&quot; for success.</dd> 
<dt>$headers</dt> 
<dd>The HTTP headers for the given response. It is an ARRAY reference if <i>$header_format</i><i></i> is &quot;HEADERS_AS_ARRAYREF&quot;, a HASH reference on &quot;HEADERS_AS_HASHREF&quot;, an &quot;undef&quot; on &quot;HEADERS_NONE&quot;. <p>The names of the headers are normalized to lower-cased.</p> </dd>
</dl>  <h2>LIMITATIONS</h2>
<p>Both parse_http_request() and parse_http_response() in XS implementation have some size limitations.</p> <h3>The number of headers</h3>
<p>The number of headers is limited to 128. If it exceeds, both parsing routines report parsing errors, i.e. return -1 for $ret.</p> <h3>The size of header names</h3>
<p>The size of header names is limited to 1024, but the parsers do not the same action.</p>
<p>parse_http_request() returns -1 if too-long header names exist.</p>
<p>parse_http_request() simply ignores too-long header names.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009- Kazuho Oku</p> <h2>AUTHORS</h2>
<ul> <li>Kazuho Oku &lt;https://metacpan.org/author/KAZUHO&gt;</li> <li>gfx &lt;https://metacpan.org/author/GFUJI&gt;</li> <li>mala &lt;https://metacpan.org/author/MALA&gt;</li> <li>tokuhirom &lt;https://metacpan.org/author/TOKUHIROM&gt;</li>
</ul> <h2>THANKS TO</h2>
<ul> <li>nothingmuch &lt;https://metacpan.org/author/NUFFIN&gt;</li> <li>charsbar &lt;https://metacpan.org/author/CHARSBAR&gt;</li> <li>DOLMEN &lt;https://metacpan.org/author/DOLMEN&gt;</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>&lt;http://github.com/kazuho/picohttpparser&gt;</li> <li>HTTP::Parser</li> <li>HTTP::HeaderParser::XS</li> <li>Plack</li> <li>PSGI</li>
</ul> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
