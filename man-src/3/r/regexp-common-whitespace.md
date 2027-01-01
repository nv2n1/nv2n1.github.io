---
title: "Regexp::Common::whitespace(3)"
name: "regexp-common-whitespace"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-whitespace/"
description: "Regexp::Common::whitespace – provides a regex for leading or trailing whitescape"
---

<p>Regexp::Common::whitespace -- provides a regex for leading or trailing whitescape</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /whitespace/;
    while (&lt;&gt;) {
        s/$RE{ws}{crop}//g;           # Delete surrounding whitespace
    }</code></pre><h2>DESCRIPTION</h2>
<p>Please consult the manual of Regexp::Common for a general description of the works of this interface.</p>
<p>Do not use this module directly, but load it via <i>Regexp::Common</i>.</p> <h3>&quot;$RE{ws}{crop}&quot;</h3>
<p>Returns a pattern that identifies leading or trailing whitespace.</p>
<p>For example:</p>

<pre>        $str =~ s/$RE{ws}{crop}//g;     # Delete surrounding whitespace
</pre>
<p>The call:</p>

<pre>        $RE{ws}{crop}-&gt;subs($str);
</pre>
<p>is optimized (but probably still slower than doing the s///g explicitly).</p>
<p>This pattern does not capture under &quot;-keep&quot;.</p> <h2>SEE ALSO</h2>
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
