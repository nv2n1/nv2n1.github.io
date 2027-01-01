---
title: "CPAN::Meta::Check(3)"
name: "cpan-meta-check"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-meta-check/"
description: "CPAN::Meta::Check – Verify requirements in a CPAN::Meta object"
---

<p>CPAN::Meta::Check – Verify requirements in a CPAN::Meta object</p> <h2>VERSION</h2>
<p>version 0.018</p> <h2>SYNOPSIS</h2>
<pre><code> warn "$_\n" for verify_dependencies($meta, [qw/runtime build test/], 'requires');</code></pre><h2>DESCRIPTION</h2>
<p>This module verifies if requirements described in a CPAN::Meta object are present.</p> <h2>FUNCTIONS</h2> <h3>check_requirements($reqs, $type, $incdirs)</h3>
<p>This function checks if all dependencies in $reqs (a CPAN::Meta::Requirements object) are met, taking into account that 'conflicts' dependencies have to be checked in reverse. It returns a hash with the modules as keys and any problems as values; the value for a successfully found module will be undef. Modules are searched for in @$incdirs, defaulting to @INC.</p> <h3>verify_dependencies($meta, $phases, $types, $incdirs)</h3>
<p>Check all requirements in $meta for phases $phases and type $type. Modules are searched for in @$incdirs, defaulting to @INC. $meta should be a CPAN::Meta::Prereqs or CPAN::Meta object.</p> <h3>requirements_for($meta, $phases, $types)</h3>
<p><b>This function is deprecated and may be removed at some point in the future, please use CPAN::Meta::Prereqs-&gt;merged_requirements instead.</b></p>
<p>This function returns a unified CPAN::Meta::Requirements object for all $type requirements for $phases. $phases may be either one (scalar) value or an arrayref of valid values as defined by the CPAN::Meta spec. $type must be a relationship as defined by the same spec. $meta should be a CPAN::Meta::Prereqs or CPAN::Meta object.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::CheckDeps</li> <li>CPAN::Meta</li>
</ul> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;leont@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
