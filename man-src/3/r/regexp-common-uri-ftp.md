---
title: "Regexp::Common::URI::ftp(3)"
name: "regexp-common-uri-ftp"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-uri-ftp/"
description: "Regexp::Common::URI::ftp – Returns a pattern for FTP URIs."
---

<p>Regexp::Common::URI::ftp -- Returns a pattern for FTP URIs.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /URI/;
    while (&lt;&gt;) {
        /$RE{URI}{FTP}/       and  print "Contains an FTP URI.\n";
    }</code></pre><h2>DESCRIPTION</h2> <h3>$RE{URI}{FTP}{-type}{-password};</h3>
<p>Returns a regex for FTP URIs. Note: FTP URIs are not formally defined. RFC 1738 defines FTP URLs, but parts of that RFC have been obsoleted by RFC 2396. However, the differences between RFC 1738 and RFC 2396 are such that they aren't applicable straightforwardly to FTP URIs.</p>
<p>There are two main problems:</p>
<dl> 
<dt>Passwords.</dt> 
<dd>RFC 1738 allowed an optional username and an optional password (separated by a colon) in the FTP URL. Hence, colons were not allowed in either the username or the password. RFC 2396 strongly recommends passwords should not be used in URIs. It does allow for <i>userinfo</i> instead. This userinfo part may contain colons, and hence contain more than one colon. The regexp returned follows the RFC 2396 specification, unless the <i>{-password}</i> option is given; then the regex allows for an optional username and password, separated by a colon.</dd> 
<dt>The ;type specifier.</dt> 
<dd>RFC 1738 does not allow semi-colons in FTP path names, because a semi-colon is a reserved character for FTP URIs. The semi-colon is used to separate the path from the option <i>type</i> specifier. However, in RFC 2396, paths consist of slash separated segments, and each segment is a semi-colon separated group of parameters. Straigthforward application of RFC 2396 would mean that a trailing <i>type</i> specifier couldn't be distinguished from the last segment of the path having a two parameters, the last one starting with <i>type=</i>. Therefore we have opted to disallow a semi-colon in the path part of an FTP URI. <p>Furthermore, RFC 1738 allows three values for the type specifier, <i>A</i>, <i>I</i> and <i>D</i> (either upper case or lower case). However, the internet draft about FTP URIs <b>[DRAFT-FTP-URL]</b> (which expired in May 1997) notes the lack of consistent implementation of the <i>D</i> parameter and drops <i>D</i> from the set of possible values. We follow this practise; however, RFC 1738 behaviour can be archieved by using the <i>-type =</i> &quot;[ADIadi]&quot;&gt; parameter.</p> </dd>
</dl>
<p>FTP URIs have the following syntax:</p>

<pre>    &quot;ftp:&quot; &quot;//&quot; [ userinfo &quot;@&quot; ] host [ &quot;:&quot; port ]
                [ &quot;/&quot; path [ &quot;;type=&quot; value ]]
</pre>
<p>When using <i>{-password}</i>, we have the syntax:</p>

<pre>    &quot;ftp:&quot; &quot;//&quot; [ user [ &quot;:&quot; password ] &quot;@&quot; ] host [ &quot;:&quot; port ]
                [ &quot;/&quot; path [ &quot;;type=&quot; value ]]
</pre>
<p>Under &quot;{-keep}&quot;, the following are returned:</p>
<dl> 
<dt>$1</dt> 
<dd>The complete URI.</dd> 
<dt>$2</dt> 
<dd>The scheme.</dd> 
<dt>$3</dt> 
<dd>The userinfo, or if <i>{-password}</i> is used, the username.</dd> 
<dt>$4</dt> 
<dd>If <i>{-password}</i> is used, the password, else &quot;undef&quot;.</dd> 
<dt>$5</dt> 
<dd>The hostname or IP address.</dd> 
<dt>$6</dt> 
<dd>The port number.</dd> 
<dt>$7</dt> 
<dd>The full path and type specification, including the leading slash.</dd> 
<dt>$8</dt> 
<dd>The full path and type specification, without the leading slash.</dd> 
<dt>$9</dt> 
<dd>The full path, without the type specification nor the leading slash.</dd> 
<dt>$10</dt> 
<dd>The value of the type specification.</dd>
</dl> <h2>REFERENCES</h2>
<dl> 
<dt><b>[DRAFT-URL-FTP]</b></dt> 
<dd>Casey, James: <i>A FTP URL Format</i>. November 1996.</dd> 
<dt><b>[RFC 1738]</b></dt> 
<dd>Berners-Lee, Tim, Masinter, L., McCahill, M.: <i>Uniform Resource</i> <i>Locators (URL)</i>. December 1994.</dd> 
<dt><b>[RFC 2396]</b></dt> 
<dd>Berners-Lee, Tim, Fielding, R., and Masinter, L.: <i>Uniform Resource</i> <i>Identifiers (URI): Generic Syntax</i>. August 1998.</dd>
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
