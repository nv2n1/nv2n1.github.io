---
title: "Regexp::Common::URI::telnet(3)"
name: "regexp-common-uri-telnet"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-uri-telnet/"
description: "Regexp::Common::URI::telnet – Returns a pattern for telnet URIs."
---

<p>Regexp::Common::URI::telnet -- Returns a pattern for telnet URIs.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /URI/;
    while (&lt;&gt;) {
        /$RE{URI}{telnet}/       and  print "Contains a telnet URI.\n";
    }</code></pre><h2>DESCRIPTION</h2> <h3>$RE{URI}{telnet}</h3>
<p>Returns a pattern that matches <i>telnet</i> URIs, as defined by RFC 1738. Telnet URIs have the form:</p>

<pre>    &quot;telnet:&quot; &quot;//&quot; [ user [ &quot;:&quot; password ] &quot;@&quot; ] host [ &quot;:&quot; port ] [ &quot;/&quot; ]
</pre>
<p>Under &quot;{-keep}&quot;, the following are returned:</p>
<dl> 
<dt>$1</dt> 
<dd>The complete URI.</dd> 
<dt>$2</dt> 
<dd>The scheme.</dd> 
<dt>$3</dt> 
<dd>The username:password combo, or just the username if there is no password.</dd> 
<dt>$4</dt> 
<dd>The username, if given.</dd> 
<dt>$5</dt> 
<dd>The password, if given.</dd> 
<dt>$6</dt> 
<dd>The host:port combo, or just the host if there's no port.</dd> 
<dt>$7</dt> 
<dd>The host.</dd> 
<dt>$8</dt> 
<dd>The port, if given.</dd> 
<dt>$9</dt> 
<dd>The trailing slash, if any.</dd>
</dl> <h2>REFERENCES</h2>
<dl> 
<dt><b>[RFC 1738]</b></dt> 
<dd>Berners-Lee, Tim, Masinter, L., McCahill, M.: <i>Uniform Resource</i> <i>Locators (URL)</i>. December 1994.</dd>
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
