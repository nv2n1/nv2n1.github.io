---
title: "Regexp::Common::URI::gopher(3)"
name: "regexp-common-uri-gopher"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-uri-gopher/"
description: "Regexp::Common::URI::gopher – Returns a pattern for gopher URIs."
---

<p>Regexp::Common::URI::gopher -- Returns a pattern for gopher URIs.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /URI/;
    while (&lt;&gt;) {
        /$RE{URI}{gopher}/       and  print "Contains a gopher URI.\n";
    }</code></pre><h2>DESCRIPTION</h2> <h3>$RE{URI}{gopher}{-notab}</h3>
<p>Gopher URIs are poorly defined. Originally, RFC 1738 defined gopher URIs, but they were later redefined in an internet draft. One that was expired in June 1997.</p>
<p>The internet draft for gopher URIs defines them as follows:</p>

<pre>    &quot;gopher:&quot; &quot;//&quot; host [ &quot;:&quot; port ] &quot;/&quot; gopher-type selector
                        [ &quot;%09&quot; search [ &quot;%09&quot; gopherplus_string ]]
</pre>
<p>Unfortunally, a <i>selector</i> is defined in such a way that characters may be escaped using the URI escape mechanism. This includes tabs, which escaped are %09. Hence, the syntax cannot distinguish between a URI that has both a <i>selector</i> and a <i>search</i> part, and an URI where the <i>selector</i> includes an escaped tab. (The text of the draft forbids tabs to be present in the <i>selector</i> though).</p>
<p>&quot;$RE{URI}{gopher}&quot; follows the defined syntax. To disallow escaped tabs in the <i>selector</i> and <i>search</i> parts, use &quot;$RE{URI}{gopher}{-notab}&quot;.</p>
<p>There are other differences between the text and the given syntax. According to the text, selector strings cannot have tabs, linefeeds or carriage returns in them. The text also allows the entire <i>gopher-path</i>, (the part after the slash following the hostport) to be empty; if this is empty the slash may be omitted as well. However, this isn't reflected in the syntax.</p>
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
<dd>The &quot;gopher-path&quot;, the part after the / following the host and port.</dd> 
<dt>$6</dt> 
<dd>The gopher-type.</dd> 
<dt>$7</dt> 
<dd>The selector. (When no &quot;{-notab}&quot; is used, this includes the search and gopherplus_string, including the separating escaped tabs).</dd> 
<dt>$8</dt> 
<dd>The search, if given. (Only when &quot;{-notab}&quot; is given).</dd> 
<dt>$9</dt> 
<dd>The gopherplus_string, if given. (Only when &quot;{-notab}&quot; is given).</dd>
</dl>
<p>head1 REFERENCES</p>
<dl> 
<dt><b>[RFC 1738]</b></dt> 
<dd>Berners-Lee, Tim, Masinter, L., McCahill, M.: <i>Uniform Resource</i> <i>Locators (URL)</i>. December 1994.</dd> 
<dt><b>[RFC 1808]</b></dt> 
<dd>Fielding, R.: <i>Relative Uniform Resource Locators (URL)</i>. June 1995.</dd> 
<dt><b>[GOPHER URL]</b></dt> 
<dd>Krishnan, Murali R., Casey, James: &quot;A Gopher URL Format&quot;. Expired Internet draft <i>draft-murali-url-gopher</i>. December 1996.</dd>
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
