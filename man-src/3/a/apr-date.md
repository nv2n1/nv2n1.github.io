---
title: "APR::Date(3)"
name: "apr-date"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-date/"
description: "APR::Date – Perl API for APR date manipulating functions"
---

<p>APR::Date – Perl API for APR date manipulating functions</p> <h2>Synopsis</h2>
<pre><code>  use APR::Date ();
  
  # parse HTTP-complient date string
  $date_string = 'Sun, 06 Nov 1994 08:49:37 GMT';
  $date_parsed = APR::Date::parse_http($date_string);
  
  # parse RFC822-complient date string
  $date_string = 'Sun, 6 Nov 94 8:49:37 GMT';
  $date_parsed = APR::Date::parse_rfc($date_string);</code></pre><h2>Description</h2>
<p>&quot;APR::Socket&quot; provides the Perl interface to APR date manipulating functions.</p> <h2>API</h2>
<p>&quot;APR::Date&quot; provides the following functions and/or methods:</p> <h3>&quot;parse_http&quot;</h3>
<p>Parse HTTP date strings</p>

<pre>  $date_parsed = parse_http($date_string);
</pre>
<dl> 
<dt>arg1: $date_string ( string )</dt> 
<dd>The date string can be in one of the following formats:  <pre>  Sun, 06 Nov 1994 08:49:37 GMT  ; RFC 822, updated by RFC 1123
  Sunday, 06-Nov-94 08:49:37 GMT ; RFC 850, obsoleted by RFC 1036
  Sun Nov  6 08:49:37 1994       ; ANSI C's asctime() format
    </pre> <p>refer to RFC2616 for the details (GMT is assumed, regardless of the used timezone).</p> </dd> 
<dt>ret: $date_parsed ( number )</dt> 
<dd>the number of microseconds since 1 Jan 1970 GMT, or 0 if out of range or if the date is invalid.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Remember to divide the return value by 1_000_000 if you need it in seconds.</p> <h3>&quot;parse_rfc&quot;</h3>
<p>Parse a string resembling an RFC 822 date. It's meant to be lenient in its parsing of dates. Hence, this will parse a wider range of dates than parse_http().</p>

<pre>  $date_parsed = parse_rfc($date_string);
</pre>
<dl> 
<dt>arg1: $date_string ( string )</dt> 
<dd>The date string can be in one of the following formats:  <pre>  Sun, 06 Nov 1994 08:49:37 GMT  ; RFC 822, updated by RFC 1123
  Sunday, 06-Nov-94 08:49:37 GMT ; RFC 850, obsoleted by RFC 1036
  Sun Nov  6 08:49:37 1994       ; ANSI C's asctime() format
  Sun, 6 Nov 1994 08:49:37 GMT   ; RFC 822, updated by RFC 1123
  Sun, 06 Nov 94 08:49:37 GMT    ; RFC 822
  Sun, 6 Nov 94 08:49:37 GMT     ; RFC 822
  Sun, 06 Nov 94 08:49 GMT       ; Unknown [drtr\@ast.cam.ac.uk]
  Sun, 6 Nov 94 08:49 GMT        ; Unknown [drtr\@ast.cam.ac.uk]
  Sun, 06 Nov 94 8:49:37 GMT     ; Unknown [Elm 70.85]
  Sun, 6 Nov 94 8:49:37 GMT      ; Unknown [Elm 70.85]
    </pre> </dd> 
<dt>ret: $date_parsed ( number )</dt> 
<dd>the number of microseconds since 1 Jan 1970 GMT, or 0 if out of range or if the date is invalid.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Remember to divide the return value by 1_000_000 if you need it in seconds.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
