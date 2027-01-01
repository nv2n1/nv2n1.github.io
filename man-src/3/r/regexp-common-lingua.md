---
title: "Regexp::Common::lingua(3)"
name: "regexp-common-lingua"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-lingua/"
description: "Regexp::Common::lingua – provide regexes for language related stuff."
---

<p>Regexp::Common::lingua -- provide regexes for language related stuff.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /lingua/;
    while (&lt;&gt;) {
        /^$RE{lingua}{palindrome}$/    and  print "is a palindrome\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Please consult the manual of Regexp::Common for a general description of the works of this interface.</p>
<p>Do not use this module directly, but load it via <i>Regexp::Common</i>.</p> <h3>&quot;$RE{lingua}{palindrome}&quot;</h3>
<p>Returns a pattern that recognizes a palindrome, a string that is the same if you reverse it. By default, it only matches strings consisting of letters, but this can be changed using the &quot;{-chars}&quot; option. This option takes a character class (default is &quot;[A-Za-z]&quot;) as argument.</p>
<p>If &quot;{-keep}&quot; is used, only $1 will be set, and set to the entire match.</p>
<p>This pattern requires at least perl 5.6.0.</p> <h2>SEE ALSO</h2>
<p>Regexp::Common for a general description of how to use this interface.</p> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>MAINTENANCE</h2>
<p>This package is maintained by Abigail (<i>regexp-common@abigail.freedom.nl</i>).</p> <h2>BUGS AND IRRITATIONS</h2>
<p>Many regexes are missing. Send them in to <i>regexp-common@abigail.freedom.nl</i>.</p> <h2>LICENSE and COPYRIGHT</h2>
<p>This software is Copyright (c) 2001 - 2024, Damian Conway and Abigail.</p>
<p>This module is free software, and maybe used under any of the following licenses:</p>

<pre> 1) The Perl Artistic License.     See the file COPYRIGHT.AL.
 2) The Perl Artistic License 2.0. See the file COPYRIGHT.AL2.
 3) The BSD License.               See the file COPYRIGHT.BSD.
 4) The MIT License.               See the file COPYRIGHT.MIT.
</pre>
