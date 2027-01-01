---
title: "Regexp::Common::URI::tel(3)"
name: "regexp-common-uri-tel"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-uri-tel/"
description: "Regexp::Common::URI::tel – Returns a pattern for telephone URIs."
---

<p>Regexp::Common::URI::tel -- Returns a pattern for telephone URIs.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /URI/;
    while (&lt;&gt;) {
        /$RE{URI}{tel}/       and  print "Contains a telephone URI.\n";
    }</code></pre><h2>DESCRIPTION</h2> <h3>$RE{URI}{tel}</h3>
<p>Returns a pattern that matches <i>tel</i> URIs, as defined by RFC 2806. Under &quot;{-keep}&quot;, the following are returned:</p>
<dl> 
<dt>$1</dt> 
<dd>The complete URI.</dd> 
<dt>$2</dt> 
<dd>The scheme.</dd> 
<dt>$3</dt> 
<dd>The phone number, including any possible add-ons like ISDN subaddress, a post dial part, area specifier, service provider, etc.</dd>
</dl> <h3>&quot;$RE{URI}{tel}{nofuture}&quot;</h3>
<p>As above (including what's returned by &quot;{-keep}&quot;), with the exception that <i>future extensions</i> are not allowed. Without allowing those <i>future extensions</i>, it becomes much easier to check a URI if the correct syntax for post dial, service provider, phone context, etc has been used - otherwise the regex could always classify them as a <i>future extension</i>.</p> <h2>REFERENCES</h2>
<dl> 
<dt><b>[RFC 1035]</b></dt> 
<dd>Mockapetris, P.: <i>DOMAIN NAMES - IMPLEMENTATION AND SPECIFICATION</i>. November 1987.</dd> 
<dt><b>[RFC 2396]</b></dt> 
<dd>Berners-Lee, Tim, Fielding, R., and Masinter, L.: <i>Uniform Resource</i> <i>Identifiers (URI): Generic Syntax</i>. August 1998.</dd> 
<dt><b>[RFC 2806]</b></dt> 
<dd>Vaha-Sipila, A.: <i>URLs for Telephone Calls</i>. April 2000.</dd>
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
