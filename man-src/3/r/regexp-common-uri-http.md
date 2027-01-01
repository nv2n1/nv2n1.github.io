---
title: "Regexp::Common::URI::http(3)"
name: "regexp-common-uri-http"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-uri-http/"
description: "Regexp::Common::URI::http – Returns a pattern for HTTP URIs."
---

<p>Regexp::Common::URI::http -- Returns a pattern for HTTP URIs.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /URI/;
    while (&lt;&gt;) {
        /$RE{URI}{HTTP}/       and  print "Contains an HTTP URI.\n";
    }</code></pre><h2>DESCRIPTION</h2> <h3>$RE{URI}{HTTP}{-scheme}</h3>
<p>Provides a regex for an HTTP URI as defined by RFC 2396 (generic syntax) and RFC 2616 (HTTP).</p>
<p>If &quot;-scheme =&gt; <i>P</i>&quot; is specified the pattern <i>P</i> is used as the scheme. By default <i>P</i> is &quot;qr/http/&quot;. &quot;https&quot; and &quot;https?&quot; are reasonable alternatives.</p>
<p>The syntax for an HTTP URI is:</p>

<pre>    &quot;http:&quot; &quot;//&quot; host [ &quot;:&quot; port ] [ &quot;/&quot; path [ &quot;?&quot; query ]]
</pre>
<p>Under &quot;{-keep}&quot;, the following are returned:</p>
<dl> 
<dt>$1</dt> 
<dd>The entire URI.</dd> 
<dt>$2</dt> 
<dd>The scheme.</dd> 
<dt>$3</dt> 
<dd>The host (name or address).</dd> 
<dt>$4</dt> 
<dd>The port (if any).</dd> 
<dt>$5</dt> 
<dd>The absolute path, including the query and leading slash.</dd> 
<dt>$6</dt> 
<dd>The absolute path, including the query, without the leading slash.</dd> 
<dt>$7</dt> 
<dd>The absolute path, without the query or leading slash.</dd> 
<dt>$8</dt> 
<dd>The query, without the question mark.</dd>
</dl> <h2>REFERENCES</h2>
<dl> 
<dt><b>[RFC 2396]</b></dt> 
<dd>Berners-Lee, Tim, Fielding, R., and Masinter, L.: <i>Uniform Resource</i> <i>Identifiers (URI): Generic Syntax</i>. August 1998.</dd> 
<dt><b>[RFC 2616]</b></dt> 
<dd>Fielding, R., Gettys, J., Mogul, J., Frystyk, H., Masinter, L., Leach, P. and Berners-Lee, Tim: <i>Hypertext Transfer Protocol -- HTTP/1.1</i>. June 1999.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Regexp::Common::URI for other supported URIs.</p> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>MAINTENANCE</h2>
<p>This package is maintained by Abigail (<i>regexp-common@abigail.freedom.nl</i>).</p> <h2>BUGS AND IRRITATIONS</h2>
<p>Bound to be plenty.</p> <h2>LICENSE and COPYRIGHT</h2>
<p>This software is Copyright (c) 2001 - 2024, Damian Conway and Abigail.</p>
<p>This module is free software, and maybe used under any of the following licenses:</p>

<pre> 1) The Perl Artistic License.     See the file COPYRIGHT.AL.
 2) The Perl Artistic License 2.0. See the file COPYRIGHT.AL2.
 3) The BSD License.               See the file COPYRIGHT.BSD.
 4) The MIT License.               See the file COPYRIGHT.MIT.
</pre>
