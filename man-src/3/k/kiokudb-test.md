---
title: "KiokuDB::Test(3)"
name: "kiokudb-test"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-test/"
description: "KiokuDB::Test – Reusable tests for KiokuDB backend authors."
---

<p>KiokuDB::Test – Reusable tests for KiokuDB backend authors.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::More;
    use KiokuDB::Test;
    use KiokuDB::Backend::MySpecialBackend;
    my $b = KiokuDB::Backend::MySpecialBackend-&gt;new( ... );
    run_all_fixtures( KiokuDB-&gt;new( backend =&gt; $b ) );
    done_testing();</code></pre><h2>DESCRIPTION</h2>
<p>This module loads and runs KiokuDB::Test::Fixtures against a KiokuDB directory instance.</p> <h2>EXPORTS</h2>
<dl> 
<dt>run_all_fixtures $dir</dt> 
 
<dt>run_all_fixtures sub { return $dir }</dt> 
<dd>Runs all the KiokuDB::Test::Fixture objects against your dir. <p>If you need a new instance of KiokuDB for every fixture, pass in a code reference.</p> <p>This will load all the modules in the KiokuDB::Test::Fixture namespace, and run them against your directory.</p> <p>Fixtures generally check for backend roles and skip unless the backend supports that set of features.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
