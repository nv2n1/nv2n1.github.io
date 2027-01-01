---
title: "Perl::Critic::Policy::Modules::ProhibitConditionalUseStatements(3)"
name: "perl-critic-policy-modules-prohibitconditionalusestatements"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-modules-prohibitconditionalusestatements/"
description: "Perl::Critic::Policy::Modules::ProhibitConditionalUseStatements – Avoid putting conditional logic around compile-time includes."
---

<p>Perl::Critic::Policy::Modules::ProhibitConditionalUseStatements – Avoid putting conditional logic around compile-time includes.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Modules included via &quot;use&quot; are loaded at compile-time. Placing conditional logic around the &quot;use&quot; statement has no effect on whether the module will be loaded. Doing so can also serve to confuse the reader as to the author's original intent.</p>
<p>If you need to conditionally load a module you should be using &quot;require&quot; instead.</p>
<p>This policy will catch the following forms of conditional &quot;use&quot; statements:</p>

<pre>    # if-elsif-else
    if ($a == 1) { use Module; }
    if ($a == 1) { } elsif ($a == 2) { use Module; }
    if ($a == 1) { } else { use Module; }
    # for/foreach
    for (1..$a) { use Module; }
    foreach (@a) { use Module; }
    # while
    while ($a == 1) { use Module; }
    # unless
    unless ($a == 1) { use Module; }
    # until
    until ($a == 1) { use Module; }
    # do-condition
    do { use Module; } if $a == 1;
    do { use Module; } while $a == 1;
    do { use Module; } unless $a == 1;
    do { use Module; } until $a == 1;
    # operator-do
    $a == 1 || do { use Module; };
    $a == 1 &amp;&amp; do { use Module; };
    $a == 1 or do { use Module; };
    $a == 1 and do { use Module; };
    # non-string eval
    eval { use Module; };
</pre>
<p>Including a module via &quot;use&quot; in bare blocks, standalone do blocks, or string evals is allowed.</p>

<pre>    # bare block
    { use Module; }
    # do
    do { use Module; }
    # string eval
    eval &quot;use Module&quot;;
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Peter Guzis &lt;pguzis@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010-2011 Peter Guzis. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
