---
title: "KiokuDB::Role::Scan(3)"
name: "kiokudb-role-scan"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-role-scan/"
description: "KiokuDB::Role::Scan – A role for entry scanning."
---

<p>KiokuDB::Role::Scan – A role for entry scanning.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Entry::Processor;
    use Moose;
    with 'KiokuDB::Role::Scan' =&gt; { result_class =&gt; "My::Entry::Processor::Results" };
    sub process_block {
        my ( $self, %args ) = @_;
        $args{results}; # intermediate results
        foreach my $entry ( @{ $args{block} } ) {
        }
    }
    my $scan = My::Entry::Processor-&gt;new(
        backend =&gt; $some_backend,
    );
    my $res = $scan-&gt;results;
    $res-&gt;foo;
    $scan-&gt;foo; # delegates to result</code></pre><h2>DESCRIPTION</h2>
<p>This role is used by classes like KiokuDB::LinkChecker to scan the whole database and computing summary results.</p> <h2>ROLE PARAMETERS</h2>
<dl> 
<dt>result_class</dt> 
<dd>The class of the results. <p>Will be used when creating the results initially by calling &quot;new&quot; and also sets up an attribute with delegations.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
