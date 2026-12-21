---
title: "URI::Heuristic(3)"
name: "uri-heuristic"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-heuristic/"
description: "URI::Heuristic – Expand URI using heuristics"
---

<p>URI::Heuristic – Expand URI using heuristics</p> <h2>SYNOPSIS</h2>
<pre><code> use URI::Heuristic qw(uf_uristr);
 $u = uf_uristr("example");          # http://www.example.com
 $u = uf_uristr("www.sol.no/sol");   # http://www.sol.no/sol
 $u = uf_uristr("aas");              # http://www.aas.no
 $u = uf_uristr("ftp.funet.fi");     # ftp://ftp.funet.fi
 $u = uf_uristr("/etc/passwd");      # file:/etc/passwd</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions that expand strings into real absolute URIs using some built-in heuristics. Strings that already represent absolute URIs (i.e. that start with a &quot;scheme:&quot; part) are never modified and are returned unchanged. The main use of these functions is to allow abbreviated URIs similar to what many web browsers allow for URIs typed in by the user.</p>
<p>The following functions are provided:</p>
<dl> 
<dt>uf_uristr($str)</dt> 
<dd>Tries to make the argument string into a proper absolute URI string. The &quot;uf_&quot; prefix stands for &quot;User Friendly&quot;. Under MacOS, it assumes that any string with a common URL scheme (http, ftp, etc.) is a URL rather than a local path. So don't name your volumes after common URL schemes and expect <b>uf_uristr()</b> to construct valid file: URL's on those volumes for you, because it won't.</dd> 
<dt>uf_uri($str)</dt> 
<dd>Works the same way as <b>uf_uristr()</b> but returns a &quot;URI&quot; object.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>If the hostname portion of a URI does not contain any dots, then certain qualified guesses are made. These guesses are governed by the following environment variables:</p>
<dl> 
<dt>COUNTRY</dt> 
<dd>The two-letter country code (ISO 3166) for your location. If the domain name of your host ends with two letters, then it is taken to be the default country. See also Locale::Country.</dd> 
<dt>HTTP_ACCEPT_LANGUAGE, LC_ALL, LANG</dt> 
<dd>If COUNTRY is not set, these standard environment variables are examined and country (not language) information possibly found in them is used as the default country.</dd> 
<dt>URL_GUESS_PATTERN</dt> 
<dd>Contains a space-separated list of URL patterns to try. The string &quot;ACME&quot; is for some reason used as a placeholder for the host name in the URL provided. Example:  <pre> URL_GUESS_PATTERN=&quot;www.ACME.no www.ACME.se www.ACME.com&quot;
 export URL_GUESS_PATTERN
    </pre> <p>Specifying URL_GUESS_PATTERN disables any guessing rules based on country. An empty URL_GUESS_PATTERN disables any guessing that involves host name lookups.</p> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 1997-1998, Gisle Aas</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
