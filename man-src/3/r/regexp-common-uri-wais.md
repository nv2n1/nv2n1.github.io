---
title: "Regexp::Common::URI::wais(3)"
name: "regexp-common-uri-wais"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-uri-wais/"
description: "Regexp::Common::URI::wais – Returns a pattern for WAIS URIs."
---

<p>Regexp::Common::URI::wais -- Returns a pattern for WAIS URIs.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /URI/;
    while (&lt;&gt;) {
        /$RE{URI}{WAIS}/       and  print "Contains a WAIS URI.\n";
    }</code></pre><h2>DESCRIPTION</h2> <h3>$RE{URI}{WAIS}</h3>
<p>Returns a pattern that matches <i>WAIS</i> URIs, as defined by RFC 1738. WAIS URIs have the form:</p>

<pre>    &quot;wais:&quot; &quot;//&quot; host [ &quot;:&quot; port ] &quot;/&quot; database
                      [ ( &quot;?&quot; search ) | ( &quot;/&quot; wtype &quot;/&quot; wpath ) ]
</pre>
<p>Under &quot;{-keep}&quot;, the following are returned:</p>
<dl> 
<dt>$1</dt> 
<dd>The complete URI.</dd> 
<dt>$2</dt> 
<dd>The <i>scheme</i>.</dd> 
<dt>$3</dt> 
<dd>The <i>hostname</i>.</dd> 
<dt>$4</dt> 
<dd>The <i>port</i>, if given.</dd> 
<dt>$5</dt> 
<dd>The <i>database</i>, followed by <i>search</i> or <i>wtype/wpath</i>, if given.</dd> 
<dt>$6</dt> 
<dd>The <i>database</i>.</dd> 
<dt>$7</dt> 
<dd>The part following the <i>database</i> if given, including the question mark or slash.</dd> 
<dt>$8</dt> 
<dd>The <i>search</i> part, if given.</dd> 
<dt>$9</dt> 
<dd>The <i>wtype</i>, if given.</dd> 
<dt>$10</dt> 
<dd>The <i>wpath</i>, if given.</dd>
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
