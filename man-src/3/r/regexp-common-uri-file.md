---
title: "Regexp::Common::URI::file(3)"
name: "regexp-common-uri-file"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-uri-file/"
description: "Regexp::Common::URI::file – Returns a pattern for file URIs."
---

<p>Regexp::Common::URI::file -- Returns a pattern for file URIs.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /URI/;
    while (&lt;&gt;) {
        /$RE{URI}{file}/       and  print "Contains a file URI.\n";
    }</code></pre><h2>DESCRIPTION</h2> <h3>$RE{URI}{file}</h3>
<p>Returns a pattern that matches <i>file</i> URIs, as defined by RFC 1738. File URIs have the form:</p>

<pre>    &quot;file:&quot; &quot;//&quot; [ host | &quot;localhost&quot; ] &quot;/&quot; fpath
</pre>
<p>Under &quot;{-keep}&quot;, the following are returned:</p>
<dl> 
<dt>$1</dt> 
<dd>The complete URI.</dd> 
<dt>$2</dt> 
<dd>The scheme.</dd> 
<dt>$3</dt> 
<dd>The part of the URI following &quot;file://&quot;.</dd> 
<dt>$4</dt> 
<dd>The hostname.</dd> 
<dt>$5</dt> 
<dd>The path name, including the leading slash.</dd> 
<dt>$6</dt> 
<dd>The path name, without the leading slash.</dd>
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
