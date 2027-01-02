---
title: "Perl::Critic::Policy::TooMuchCode::ProhibitLargeBlock(3)"
name: "perl-critic-policy-toomuchcode-prohibitlargeblock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-toomuchcode-prohibitlargeblock/"
description: "TooMuchCode::ProhibitLargeBlock – Find oversized blocks"
---

<p>TooMuchCode::ProhibitLargeBlock -- Find oversized blocks</p> <h2>DESCRIPTION</h2>
<p>This policy scan for large code blocks of the following type.</p>

<pre>    map { ... };
    grep { ... };
    do { ... };
</pre>
<p>By default a large block is one with more than 10 statements. If you need another limit, you can set the parameter &quot;block_statement_count_limit&quot;.</p>
<p>For example in the <i>.perlcriticrc</i> file</p>

<pre>  [TooMuchCode::ProhibitLargeBlock]
  block_statement_count_limit = 20
</pre>
