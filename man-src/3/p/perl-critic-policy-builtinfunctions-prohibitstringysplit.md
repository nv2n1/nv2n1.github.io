---
title: "Perl::Critic::Policy::BuiltinFunctions::ProhibitStringySplit(3)"
name: "perl-critic-policy-builtinfunctions-prohibitstringysplit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-builtinfunctions-prohibitstringysplit/"
description: "Perl::Critic::Policy::BuiltinFunctions::ProhibitStringySplit – Write \"split /-/, $string\" instead of \"split '-', $string\"."
---

<p>Perl::Critic::Policy::BuiltinFunctions::ProhibitStringySplit – Write &quot;split /-/, $string&quot; instead of &quot;split '-', $string&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>The &quot;split&quot; function always interprets the PATTERN argument as a regular expression, even if you specify it as a string. This causes much confusion if the string contains regex metacharacters. So for clarity, always express the PATTERN argument as a regex.</p>

<pre>    $string = 'Fred|Barney';
    @names = split '|', $string; #not ok, is ('F', 'r', 'e', 'd', '|', 'B', 'a' ...)
    @names = split m/[|]/, $string; #ok, is ('Fred', Barney')
</pre>
<p>When the PATTERN is a single space the &quot;split&quot; function has special behavior, so Perl::Critic forgives that usage. See &quot;perldoc -f split&quot; for more information.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::BuiltinFunctions::RequireBlockGrep</p>
<p>Perl::Critic::Policy::BuiltinFunctions::RequireBlockMap</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
