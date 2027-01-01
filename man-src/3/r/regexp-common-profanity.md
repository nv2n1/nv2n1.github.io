---
title: "Regexp::Common::profanity(3)"
name: "regexp-common-profanity"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-profanity/"
description: "Regexp::Common::profanity – provide regexes for profanity"
---

<p>Regexp::Common::profanity -- provide regexes for profanity</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /profanity/;
    while (&lt;&gt;) {
        /$RE{profanity}/               and  print "Contains profanity\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Please consult the manual of Regexp::Common for a general description of the works of this interface.</p>
<p>Do not use this module directly, but load it via <i>Regexp::Common</i>.</p> <h3>$RE{profanity}</h3>
<p>Returns a pattern matching words -- such as Carlin's &quot;big seven&quot; -- that are most likely to give offense. Note that correct anatomical terms are deliberately <i>not</i> included in the list.</p>
<p>Under &quot;-keep&quot; (see Regexp::Common):</p>
<dl> 
<dt>$1</dt> 
<dd>captures the entire word</dd>
</dl> <h3>&quot;$RE{profanity}{contextual}&quot;</h3>
<p>Returns a pattern matching words that are likely to give offense when used in specific contexts, but which also have genuinely non-offensive meanings.</p>
<p>Under &quot;-keep&quot; (see Regexp::Common):</p>
<dl> 
<dt>$1</dt> 
<dd>captures the entire word</dd>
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
