---
title: "Regexp::Common::URI::news(3)"
name: "regexp-common-uri-news"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-uri-news/"
description: "Regexp::Common::URI::news – Returns a pattern for file URIs."
---

<p>Regexp::Common::URI::news -- Returns a pattern for file URIs.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /URI/;
    while (&lt;&gt;) {
        /$RE{URI}{news}/       and  print "Contains a news URI.\n";
    }</code></pre><h2>DESCRIPTION</h2> <h3>$RE{URI}{news}</h3>
<p>Returns a pattern that matches <i>news</i> URIs, as defined by RFC 1738. News URIs have the form:</p>

<pre>    &quot;news:&quot; ( &quot;*&quot; | group | article &quot;@&quot; host )
</pre>
<p>Under &quot;{-keep}&quot;, the following are returned:</p>
<dl> 
<dt>$1</dt> 
<dd>The complete URI.</dd> 
<dt>$2</dt> 
<dd>The scheme.</dd> 
<dt>$3</dt> 
<dd>The part of the URI following &quot;news://&quot;.</dd>
</dl> <h3>$RE{URI}{NNTP}</h3>
<p>Returns a pattern that matches <i>NNTP</i> URIs, as defined by RFC 1738. NNTP URIs have the form:</p>

<pre>    &quot;nntp://&quot; host [ &quot;:&quot; port ] &quot;/&quot; group [ &quot;/&quot; digits ]
</pre>
<p>Under &quot;{-keep}&quot;, the following are returned:</p>
<dl> 
<dt>$1</dt> 
<dd>The complete URI.</dd> 
<dt>$2</dt> 
<dd>The scheme.</dd> 
<dt>$3</dt> 
<dd>The part of the URI following &quot;nntp://&quot;.</dd> 
<dt>$4</dt> 
<dd>The host and port, separated by a colon. If no port was given, just the host.</dd> 
<dt>$5</dt> 
<dd>The host.</dd> 
<dt>$6</dt> 
<dd>The port, if given.</dd> 
<dt>$7</dt> 
<dd>The group.</dd> 
<dt>$8</dt> 
<dd>The digits, if given.</dd>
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
