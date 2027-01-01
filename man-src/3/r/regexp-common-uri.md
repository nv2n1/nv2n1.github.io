---
title: "Regexp::Common::URI(3)"
name: "regexp-common-uri"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-uri/"
description: "Regexp::Common::URI – provide patterns for URIs."
---

<p>Regexp::Common::URI -- provide patterns for URIs.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /URI/;
    while (&lt;&gt;) {
        /$RE{URI}{HTTP}/       and  print "Contains an HTTP URI.\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Patterns for the following URIs are supported: fax, file, FTP, gopher, HTTP, news, NTTP, pop, prospero, tel, telnet, tv and WAIS. Each is documented in the <i>Regexp::Common::URI::</i><b><i>scheme</i></b>, manual page, for the appropriate scheme (in lowercase), except for <i>NNTP</i> URIs which are found in <i>Regexp::Common::URI::news</i>.</p> <h3>$RE{URI}</h3>
<p>Return a pattern that recognizes any of the supported URIs. With &quot;{-keep}&quot;, only the entire URI is returned (in $1).</p> <h2>REFERENCES</h2>
<dl> 
<dt><b>[DRAFT-URI-TV]</b></dt> 
<dd>Zigmond, D. and Vickers, M: <i>Uniform Resource Identifiers for</i> <i>Television Broadcasts</i>. December 2000.</dd> 
<dt><b>[DRAFT-URL-FTP]</b></dt> 
<dd>Casey, James: <i>A FTP URL Format</i>. November 1996.</dd> 
<dt><b>[RFC 1035]</b></dt> 
<dd>Mockapetris, P.: <i>DOMAIN NAMES - IMPLEMENTATION AND SPECIFICATION</i>. November 1987.</dd> 
<dt><b>[RFC 1738]</b></dt> 
<dd>Berners-Lee, Tim, Masinter, L., McCahill, M.: <i>Uniform Resource</i> <i>Locators (URL)</i>. December 1994.</dd> 
<dt><b>[RFC 2396]</b></dt> 
<dd>Berners-Lee, Tim, Fielding, R., and Masinter, L.: <i>Uniform Resource</i> <i>Identifiers (URI): Generic Syntax</i>. August 1998.</dd> 
<dt><b>[RFC 2616]</b></dt> 
<dd>Fielding, R., Gettys, J., Mogul, J., Frystyk, H., Masinter, L., Leach, P. and Berners-Lee, Tim: <i>Hypertext Transfer Protocol -- HTTP/1.1</i>. June 1999.</dd> 
<dt><b>[RFC 2806]</b></dt> 
<dd>Vaha-Sipila, A.: <i>URLs for Telephone Calls</i>. April 2000.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Regexp::Common for a general description of how to use this interface.</p> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>MAINTENANCE</h2>
<p>This package is maintained by Abigail (<i>regexp-common@abigail.freedom.nl</i>).</p> <h2>BUGS AND IRRITATIONS</h2>
<p>Bound to be plenty.</p>
<p>For a start, there are many common regexes missing. Send them in to <i>regexp-common@abigail.freedom.nl</i>.</p> <h2>LICENSE and COPYRIGHT</h2>
<p>This software is Copyright (c) 2001 - 2024, Damian Conway and Abigail.</p>
<p>This module is free software, and maybe used under any of the following licenses:</p>

<pre> 1) The Perl Artistic License.     See the file COPYRIGHT.AL.
 2) The Perl Artistic License 2.0. See the file COPYRIGHT.AL2.
 3) The BSD License.               See the file COPYRIGHT.BSD.
 4) The MIT License.               See the file COPYRIGHT.MIT.
</pre>
