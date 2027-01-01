---
title: "Perl::Critic::Policy::BuiltinFunctions::ProhibitStringyEval(3)"
name: "perl-critic-policy-builtinfunctions-prohibitstringyeval"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-builtinfunctions-prohibitstringyeval/"
description: "Perl::Critic::Policy::BuiltinFunctions::ProhibitStringyEval – Write \"eval { my $foo; bar($foo) }\" instead of \"eval \"my $foo; bar($foo);\"\"."
---

<p>Perl::Critic::Policy::BuiltinFunctions::ProhibitStringyEval – Write &quot;eval { my $foo; bar($foo) }&quot; instead of &quot;eval &quot;my $foo; bar($foo);&quot;&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>The string form of &quot;eval&quot; is recompiled every time it is executed, whereas the block form is only compiled once. Also, the string form doesn't give compile-time warnings.</p>

<pre>    eval &quot;print $foo&quot;;        # not ok
    eval {print $foo};        # ok
</pre> <h2>CONFIGURATION</h2>
<p>There is an &quot;allow_includes&quot; boolean option for this Policy. If set, then strings that look like they only include an optional &quot;package&quot; statement followed by a single &quot;use&quot; or &quot;require&quot; statement (with the possible following statement that consists of a single number) are allowed. With this option set, the following are flagged as indicated:</p>

<pre>    eval 'use Foo';                           # ok
    eval 'require Foo';                       # ok
    eval &quot;use $thingy;&quot;;                      # ok
    eval &quot;require $thingy;&quot;;                  # ok
    eval 'package Pkg; use Foo';              # ok
    eval 'package Pkg; require Foo';          # ok
    eval &quot;package $pkg; use $thingy;&quot;;        # ok
    eval &quot;package $pkg; require $thingy;&quot;;    # ok
    eval &quot;use $thingy; 1;&quot;;                   # ok
    eval &quot;require $thingy; 1;&quot;;               # ok
    eval &quot;package $pkg; use $thingy; 1;&quot;;     # ok
    eval &quot;package $pkg; require $thingy; 1;&quot;; # ok
    eval 'use Foo; blah;';                    # still not ok
    eval 'require Foo; 2; 1;';                # still not ok
    eval 'use $thingy;';                      # still not ok
    eval 'no Foo';                            # still not ok
</pre>
<p>If you don't understand why the number is allowed, see Perl::Critic::Policy::ErrorHandling::RequireCheckingReturnValueOfEval.</p>
<p>This option inspired by Ricardo SIGNES' Perl::Critic::Policy::Lax::ProhibitStringyEval::ExceptForRequire.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::BuiltinFunctions::RequireBlockGrep</p>
<p>Perl::Critic::Policy::BuiltinFunctions::RequireBlockMap</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
