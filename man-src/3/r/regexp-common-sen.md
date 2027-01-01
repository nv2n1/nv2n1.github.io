---
title: "Regexp::Common::SEN(3)"
name: "regexp-common-sen"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-sen/"
description: "Regexp::Common::SEN – provide regexes for Social-Economical Numbers."
---

<p>Regexp::Common::SEN -- provide regexes for Social-Economical Numbers.</p> <h2>SYNOPSIS</h2>
<pre><code> use Regexp::Common qw /SEN/;
 while (&lt;&gt;) {
     /^$RE{SEN}{USA}{SSN}$/    and  print "Social Security Number\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>Please consult the manual of Regexp::Common for a general description of the works of this interface.</p>
<p>Do not use this module directly, but load it via <i>Regexp::Common</i>.</p> <h3>&quot;$RE{SEN}{USA}{SSN}{-sep}&quot;</h3>
<p>Returns a pattern that matches an American Social Security Number (SSN). SSNs consist of three groups of numbers, separated by a hyphen (&quot;-&quot;). This pattern only checks for a valid structure, that is, it validates whether a number is valid SSN, was a valid SSN, or maybe a valid SSN in the future. There are almost a billion possible SSNs, and about 400 million are in use, or have been in use.</p>
<p>If &quot;-sep=<i>P</i>&quot; is specified, the pattern <i>P</i> is used as the separator between the groups of numbers.</p>
<p>Under &quot;-keep&quot; (see Regexp::Common):</p>
<dl> 
<dt>$1</dt> 
<dd>captures the entire SSN.</dd> 
<dt>$2</dt> 
<dd>captures the first group of digits (the area number).</dd> 
<dt>$3</dt> 
<dd>captures the second group of digits (the group number).</dd> 
<dt>$4</dt> 
<dd>captures the third group of digits (the serial number).</dd>
</dl> <h2>SEE ALSO</h2>
<p>Regexp::Common for a general description of how to use this interface.</p> <h2>AUTHORS</h2>
<p>Damian Conway and Abigail.</p> <h2>MAINTENANCE</h2>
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
