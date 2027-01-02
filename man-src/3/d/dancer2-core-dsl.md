---
title: "Dancer2::Core::DSL(3)"
name: "dancer2-core-dsl"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-dsl/"
description: "Dancer2::Core::DSL – Dancer2's Domain Specific Language (DSL)"
---

<p>Dancer2::Core::DSL – Dancer2's Domain Specific Language (DSL)</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>FUNCTIONS</h2> <h3>setting</h3>
<p>Lets you define settings and access them:</p>

<pre>    setting('foo' =&gt; 42);
    setting('foo' =&gt; 42, 'bar' =&gt; 43);
    my $foo=setting('foo');
</pre>
<p>If settings were defined returns number of settings.</p> <h3>set ()</h3>
<p>alias for setting:</p>

<pre>    set('foo' =&gt; '42');
    my $port=set('port');
</pre> <h2>SEE ALSO</h2>
<p>&lt;http://advent.perldancer.org/2010/18&gt;</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
