---
title: "Perl::Critic::Policy::BuiltinFunctions::ProhibitLvalueSubstr(3)"
name: "perl-critic-policy-builtinfunctions-prohibitlvaluesubstr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-builtinfunctions-prohibitlvaluesubstr/"
description: "Perl::Critic::Policy::BuiltinFunctions::ProhibitLvalueSubstr – Use 4-argument \"substr\" instead of writing \"substr($foo, 2, 6) = $bar\"."
---

<p>Perl::Critic::Policy::BuiltinFunctions::ProhibitLvalueSubstr – Use 4-argument &quot;substr&quot; instead of writing &quot;substr($foo, 2, 6) = $bar&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway discourages the use of substr() as an lvalue, instead recommending that the 4-argument version of substr() be used instead.</p>

<pre>    substr($something, 1, 2) = $newvalue;     # not ok
    substr($something, 1, 2, $newvalue);      # ok
</pre>
<p>The four-argument form of substr() was introduced in Perl 5.005. This policy does not report violations on code which explicitly specifies an earlier version of Perl (e.g. &quot;use 5.004;&quot;).</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>&quot;substr&quot; in perlfunc (or &quot;perldoc -f substr&quot;).</p>
<p>&quot;4th argument to substr&quot; in perl5005delta</p> <h2>AUTHOR</h2>
<p>Graham TerMarsch &lt;graham@howlingfrog.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Graham TerMarsch. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
